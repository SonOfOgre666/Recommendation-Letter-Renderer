import pathlib

from renderletter.schema.models.renderletter_model import RenderLetterModel

from .path_resolver import resolve_renderletter_file_path
from .templater.templater import render_full_template


def generate_markdown(renderletter_model: RenderLetterModel) -> pathlib.Path | None:
    """Generate Markdown file from letter model via Jinja2 templates.

    Why:
        Markdown provides human-readable letter format for version control and
        web platforms. Acts as intermediate format for HTML generation.

    Args:
        renderletter_model: Validated letter model with content.

    Returns:
        Path to generated Markdown file, or None if generation disabled.
    """
    if renderletter_model.settings.render_command.dont_generate_markdown:
        return None
    markdown_path = resolve_renderletter_file_path(
        renderletter_model, renderletter_model.settings.render_command.markdown_path
    )
    markdown_contents = render_full_template(renderletter_model, "markdown")
    markdown_path.write_text(markdown_contents, encoding="utf-8")
    return markdown_path
