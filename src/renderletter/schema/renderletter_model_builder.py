import pathlib
from typing import Any, TypedDict, Unpack

import pydantic
from ruamel.yaml.comments import CommentedMap

from renderletter.exception import RenderLetterUserValidationError

from .models.renderletter_model import RenderLetterModel
from .models.validation_context import ValidationContext
from .override_dictionary import apply_overrides_to_dictionary
from .pydantic_error_handling import parse_validation_errors
from .yaml_reader import read_yaml


class BuildRenderletterModelArguments(TypedDict, total=False):
    design_file_path_or_contents: pathlib.Path | str | None
    locale_file_path_or_contents: pathlib.Path | str | None
    settings_file_path_or_contents: pathlib.Path | str | None
    typst_path: pathlib.Path | str | None
    pdf_path: pathlib.Path | str | None
    markdown_path: pathlib.Path | str | None
    html_path: pathlib.Path | str | None
    png_path: pathlib.Path | str | None
    dont_generate_typst: bool | None
    dont_generate_html: bool | None
    dont_generate_markdown: bool | None
    dont_generate_pdf: bool | None
    dont_generate_png: bool | None
    overrides: dict[str, str] | None


def build_renderletter_dictionary(
    main_input_file_path_or_contents: pathlib.Path | str,
    **kwargs: Unpack[BuildRenderletterModelArguments],
) -> CommentedMap:
    """Merge main YAML with overlays and CLI overrides into final dictionary.

    Why:
        Users need modular configuration (separate design/locale files) and
        quick testing (CLI overrides). This pipeline applies all modifications
        before validation, ensuring users see complete configuration errors.

    Example:
        ```py
        data = build_renderletter_dictionary(
            pathlib.Path("letter.yaml"),
            design_file_path_or_contents=pathlib.Path("classic.yaml"),
            overrides={"letter.date": "2024-01-30"},
        )
        # data contains merged letter + design + overrides
        ```

    Args:
        main_input_file_path_or_contents: Primary letter YAML file or string.
        kwargs: Optional YAML overlay paths, output paths, generation flags, and CLI overrides.

    Returns:
        Merged dictionary ready for validation.
    """
    input_dict = read_yaml(main_input_file_path_or_contents)
    input_dict.setdefault("settings", {}).setdefault("render_command", {})

    # Optional YAML overlays
    yaml_overlays: dict[str, pathlib.Path | str | None] = {
        "design": kwargs.get("design_file_path_or_contents"),
        "locale": kwargs.get("locale_file_path_or_contents"),
        "settings": kwargs.get("settings_file_path_or_contents"),
    }

    for key, path_or_contents in yaml_overlays.items():
        if path_or_contents:
            if isinstance(path_or_contents, str) or key == "settings":
                input_dict[key] = read_yaml(path_or_contents)[key]
            elif isinstance(path_or_contents, pathlib.Path):
                input_dict["settings"]["render_command"][key] = path_or_contents

    # Optional render-command overrides
    render_overrides: dict[str, pathlib.Path | str | bool | None] = {
        "typst_path": kwargs.get("typst_path"),
        "pdf_path": kwargs.get("pdf_path"),
        "markdown_path": kwargs.get("markdown_path"),
        "html_path": kwargs.get("html_path"),
        "png_path": kwargs.get("png_path"),
        "dont_generate_typst": kwargs.get("dont_generate_typst"),
        "dont_generate_html": kwargs.get("dont_generate_html"),
        "dont_generate_markdown": kwargs.get("dont_generate_markdown"),
        "dont_generate_pdf": kwargs.get("dont_generate_pdf"),
        "dont_generate_png": kwargs.get("dont_generate_png"),
    }

    for key, value in render_overrides.items():
        if value:
            input_dict["settings"]["render_command"][key] = value

    overrides = kwargs.get("overrides")
    if overrides:
        input_dict = apply_overrides_to_dictionary(input_dict, overrides)

    return input_dict


def build_renderletter_model_from_commented_map(
    commented_map: CommentedMap | dict[str, Any],
    input_file_path: pathlib.Path | None = None,
) -> RenderLetterModel:
    """Validate merged dictionary and build Pydantic model with error mapping.

    Why:
        Validation transforms raw YAML into type-safe objects. When validation
        fails, CommentedMap metadata enables precise error location reporting
        instead of generic Pydantic messages.

    Args:
        commented_map: Merged dictionary with line/column metadata.
        input_file_path: Source file path for context and photo resolution.

    Returns:
        Validated RenderLetterModel instance.
    """
    try:
        validation_context = {
            "context": ValidationContext(
                input_file_path=input_file_path,
                current_date=commented_map.get("settings", {}).get("current_date"),
            )
        }
        model = RenderLetterModel.model_validate(commented_map, context=validation_context)
        if model.settings.render_command.design:
            design = read_yaml(model.settings.render_command.design)
            model.design = RenderLetterModel.model_validate(
                design,
                context=validation_context,
            ).design
        if model.settings.render_command.locale:
            locale = read_yaml(model.settings.render_command.locale)
            model.locale = RenderLetterModel.model_validate(
                locale,
                context=validation_context,
            ).locale
    except pydantic.ValidationError as e:
        validation_errors = parse_validation_errors(e, commented_map)
        raise RenderLetterUserValidationError(validation_errors) from e

    return model


def build_renderletter_dictionary_and_model(
    main_input_file_path_or_contents: pathlib.Path | str,
    **kwargs: Unpack[BuildRenderletterModelArguments],
) -> tuple[CommentedMap, RenderLetterModel]:
    """Complete pipeline from raw input to validated model.

    Why:
        Main entry point for render command combines merging and validation
        in one call. Returns both dictionary and model because error handlers
        need dictionary metadata for location mapping.

    Example:
        ```py
        data, model = build_renderletter_dictionary_and_model(
            pathlib.Path("letter.yaml"), pdf_path="output.pdf"
        )
        # model.letter.recommender_name is validated, data preserves YAML line numbers
        ```

    Args:
        main_input_file_path_or_contents: Primary letter YAML file or string.
        kwargs: Optional YAML overlay paths, output paths, generation flags, and CLI overrides.

    Returns:
        Tuple of merged dictionary and validated model.
    """
    d = build_renderletter_dictionary(main_input_file_path_or_contents, **kwargs)
    input_file_path = (
        main_input_file_path_or_contents
        if isinstance(main_input_file_path_or_contents, pathlib.Path)
        else None
    )
    m = build_renderletter_model_from_commented_map(d, input_file_path)
    return d, m
