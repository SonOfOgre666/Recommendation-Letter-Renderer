import contextlib
import functools
import pathlib
from typing import Literal

import jinja2

from renderletter.schema.models.renderletter_model import RenderLetterModel

from .markdown_parser import markdown_to_html
from .model_processor import process_model
from .string_processor import clean_url

templates_directory = pathlib.Path(__file__).parent / "templates"


@functools.lru_cache(maxsize=1)
def get_jinja2_environment(
    input_file_path: pathlib.Path | None = None,
) -> jinja2.Environment:
    """Create cached Jinja2 environment with custom filters and template loaders.

    Why:
        Template rendering is called multiple times per render. Caching environment
        prevents repeated filesystem scans. Loader hierarchy enables user template
        overrides by checking input file directory before built-in templates.

    Args:
        input_file_path: Path to input file for user template override resolution.

    Returns:
        Configured Jinja2 environment with filters and loaders.
    """
    env = jinja2.Environment(
        loader=jinja2.FileSystemLoader(
            [
                (  # To allow users to override the templates:
                    input_file_path.parent if input_file_path else pathlib.Path.cwd()
                ),
                templates_directory,
            ]
        ),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    env.filters["clean_url"] = clean_url
    env.filters["strip"] = lambda string: string.strip()
    env.filters["remove_tel_prefix"] = lambda phone: str(phone).replace("tel:", "") if phone else ""
    return env


def render_full_template(
    renderletter_model: RenderLetterModel, file_type: Literal["typst", "markdown"]
) -> str:
    """Render complete letter document by assembling preamble, letterhead, and body.

    Why:
        Letter generation requires consistent structure across formats. This orchestrates
        model processing, template rendering for letterhead and body, and assembly into
        final document following proper order.

    Example:
        ```py
        typst_document = render_full_template(renderletter_model, "typst")
        # Returns complete .typ file with preamble, letterhead, and letter body

        markdown_document = render_full_template(renderletter_model, "markdown")
        # Returns complete .md file with letterhead and letter body
        ```

    Args:
        renderletter_model: Model with letter to render.
        file_type: Output format for template selection and processing.

    Returns:
        Complete rendered document as string.
    """
    extension = {
        "typst": "typ",
        "markdown": "md",
    }[file_type]

    renderletter_model = process_model(renderletter_model, file_type)

    letterhead = render_single_template(
        file_type,
        f"Letterhead.j2.{extension}",
        renderletter_model,
    )
    letter_body = render_single_template(
        file_type,
        f"LetterBody.j2.{extension}",
        renderletter_model,
    )

    if file_type == "typst":
        preamble = render_single_template(
            file_type,
            f"Preamble.j2.{extension}",
            renderletter_model,
        )
        code = f"{preamble}\n\n{letterhead}\n\n{letter_body}"
    else:
        code = f"{letterhead}\n\n{letter_body}"

    return code


def render_html(renderletter_model: RenderLetterModel, markdown: str) -> str:
    """Convert Markdown to HTML and wrap with full HTML template.

    Why:
        HTML output requires both content conversion (Markdown to HTML body) and
        document structure (head, CSS, metadata). Separate function handles HTML-
        specific workflow distinct from Typst/Markdown direct generation.

    Example:
        ```py
        markdown_content = render_full_template(renderletter_model, "markdown")
        html_document = render_html(renderletter_model, markdown_content)
        # Returns complete HTML with <head>, CSS, and converted Markdown body
        ```

    Args:
        renderletter_model: Model for template context.
        markdown: Markdown content to convert.

    Returns:
        Complete HTML document.
    """
    html_body = markdown_to_html(markdown)

    # Generate title from letter information
    if renderletter_model.letter:
        title = f"Recommendation Letter - {renderletter_model.letter.candidate_name}"
    else:
        title = "Recommendation Letter"

    return render_single_template(
        "html", "Full.html", renderletter_model, html_body=html_body, title=title
    )


def render_single_template(
    file_type: Literal["markdown", "typst", "html"],
    relative_template_path: str,
    renderletter_model: RenderLetterModel,
    **kwargs,
) -> str:
    """Render single Jinja2 template with user override support. Arbitrary keyword
    arguments may be passed to the template as additional template variables.

    Why:
        Users can override built-in templates by placing custom templates in
        theme folder alongside input file. Typst templates check theme-specific
        location first, falling back to built-in templates if not found.

    Example:
        ```py
        header = render_single_template("typst", "Header.j2.typ", renderletter_model)
        # First checks for classic/Header.j2.typ in input file directory
        # Falls back to built-in typst/Header.j2.typ if not found

        section = render_single_template(
            "typst",
            "SectionBeginning.j2.typ",
            renderletter_model,
            section_title="Experience",
        )
        ```

    Args:
        file_type: Format for template directory selection.
        relative_template_path: Template file path relative to format directory.
        renderletter_model: Letter model providing template context.

    Returns:
        Rendered template as string.
    """
    jinja2_environment = get_jinja2_environment(renderletter_model._input_file_path)
    template = None
    if file_type == "typst":
        # Try user's own Typst templates first:
        with contextlib.suppress(jinja2.TemplateNotFound):
            template = jinja2_environment.get_template(
                f"{renderletter_model.design.theme}/{relative_template_path}"
            )

    if template is None:
        template = jinja2_environment.get_template(
            f"{file_type}/{relative_template_path}"
        )

    return template.render(
        letter=renderletter_model.letter,
        design=renderletter_model.design,
        locale=renderletter_model.locale,
        settings=renderletter_model.settings,
        **kwargs,
    )
