import pathlib

from renderletter.schema.models.renderletter_model import RenderLetterModel

from .path_resolver import resolve_renderletter_file_path
from .templater.templater import render_full_template


def generate_typst(renderletter_model: RenderLetterModel) -> pathlib.Path | None:
    """Generate Typst source file from letter model via Jinja2 templates.

    Why:
        Typst is the intermediate format before PDF/PNG compilation. Templates
        convert validated model data to Typst markup with proper formatting,
        fonts, and styling from design options.

    Args:
        renderletter_model: Validated letter model with content and design.

    Returns:
        Path to generated Typst file, or None if generation disabled.
    """
    if renderletter_model.settings.render_command.dont_generate_typst:
        return None
    typst_path = resolve_renderletter_file_path(
        renderletter_model, renderletter_model.settings.render_command.typst_path
    )
    typst_contents = render_full_template(renderletter_model, "typst")
    typst_path.write_text(typst_contents, encoding="utf-8")
    return typst_path
