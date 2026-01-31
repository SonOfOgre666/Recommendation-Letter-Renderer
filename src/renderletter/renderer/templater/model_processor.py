from collections.abc import Callable
from typing import Literal

from renderletter.schema.models.renderletter_model import RenderLetterModel

from .footer_and_top_note import render_footer_template, render_top_note_template
from .markdown_parser import markdown_to_typst
from .string_processor import apply_string_processors, make_keywords_bold


def process_model(
    renderletter_model: RenderLetterModel, file_type: Literal["typst", "markdown"]
) -> RenderLetterModel:
    """Pre-process letter model for template rendering with format-specific transformations.

    Why:
        Templates need processed data, not raw model. This applies markdown
        parsing and keyword bolding to letter content before templates execute.

    Args:
        renderletter_model: Validated model with letter.
        file_type: Target format for format-specific processors.

    Returns:
        Processed model ready for templates.
    """
    if renderletter_model.letter is None:
        return renderletter_model

    renderletter_model = renderletter_model.model_copy(deep=True)

    string_processors: list[Callable[[str], str]] = [
        lambda string: make_keywords_bold(string, renderletter_model.settings.bold_keywords)
    ]
    if file_type == "typst":
        string_processors.extend([markdown_to_typst])

    # Process recommender information
    if renderletter_model.letter.recommender_name:
        renderletter_model.letter.recommender_name = apply_string_processors(
            renderletter_model.letter.recommender_name, string_processors
        )
    if renderletter_model.letter.recommender_title:
        renderletter_model.letter.recommender_title = apply_string_processors(
            renderletter_model.letter.recommender_title, string_processors
        )
    if renderletter_model.letter.recommender_organization:
        renderletter_model.letter.recommender_organization = apply_string_processors(
            renderletter_model.letter.recommender_organization, string_processors
        )

    # Process candidate information
    if renderletter_model.letter.candidate_name:
        renderletter_model.letter.candidate_name = apply_string_processors(
            renderletter_model.letter.candidate_name, string_processors
        )
    if renderletter_model.letter.candidate_position:
        renderletter_model.letter.candidate_position = apply_string_processors(
            renderletter_model.letter.candidate_position, string_processors
        )

    # Process recipient information
    if renderletter_model.letter.recipient_name:
        renderletter_model.letter.recipient_name = apply_string_processors(
            renderletter_model.letter.recipient_name, string_processors
        )
    if renderletter_model.letter.recipient_title:
        renderletter_model.letter.recipient_title = apply_string_processors(
            renderletter_model.letter.recipient_title, string_processors
        )
    if renderletter_model.letter.recipient_organization:
        renderletter_model.letter.recipient_organization = apply_string_processors(
            renderletter_model.letter.recipient_organization, string_processors
        )

    # Process letter body
    renderletter_model.letter.opening_paragraph = apply_string_processors(
        renderletter_model.letter.opening_paragraph, string_processors
    )
    renderletter_model.letter.closing_paragraph = apply_string_processors(
        renderletter_model.letter.closing_paragraph, string_processors
    )

    # Process body paragraphs
    for paragraph in renderletter_model.letter.body_paragraphs:
        if paragraph.text:
            paragraph.text = apply_string_processors(paragraph.text, string_processors)
        if paragraph.title:
            paragraph.title = apply_string_processors(
                paragraph.title, string_processors
            )
        if paragraph.content:
            paragraph.content = apply_string_processors(
                paragraph.content, string_processors
            )
        if paragraph.bullets:
            paragraph.bullets = [
                apply_string_processors(bullet, string_processors)
                for bullet in paragraph.bullets
            ]

    # Process subject line if present
    if renderletter_model.letter.subject:
        renderletter_model.letter.subject = apply_string_processors(
            renderletter_model.letter.subject, string_processors
        )

    return renderletter_model
