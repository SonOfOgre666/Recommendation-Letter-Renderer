"""Letter paragraph model for flexible recommendation letter content."""

from typing import Self

import pydantic

from ..base import BaseModelWithExtraKeys


class LetterParagraph(BaseModelWithExtraKeys):
    """A paragraph in a recommendation letter body.

    Supports three content types to accommodate different recommendation styles:
    1. Simple text paragraph
    2. Titled section with content (e.g., "Research Excellence")
    3. Bulleted list of accomplishments

    At least one content type must be provided.

    Example:
        Simple paragraph:
            text: "John has demonstrated exceptional research capabilities..."

        Titled paragraph:
            title: "Research Excellence"
            content: "John has published 3 papers in top-tier conferences..."

        Bulleted list:
            bullets:
                - "Published 3 papers in top-tier conferences"
                - "Awarded Best Student Paper at NeurIPS 2023"
    """

    text: str | None = pydantic.Field(
        default=None,
        description="Simple paragraph text without a title.",
        examples=[
            (
                "In addition to his research skills, John is an excellent communicator"
                " and collaborator."
            )
        ],
    )
    title: str | None = pydantic.Field(
        default=None,
        description=(
            "Title for a themed paragraph section (e.g., 'Research Excellence',"
            " 'Leadership Skills')."
        ),
        examples=["Research Excellence", "Leadership Skills", "Academic Performance"],
    )
    content: str | None = pydantic.Field(
        default=None,
        description="Content for a titled paragraph section.",
        examples=[
            (
                "John has demonstrated exceptional research capabilities during his"
                " time in my laboratory..."
            )
        ],
    )
    bullets: list[str] | None = pydantic.Field(
        default=None,
        description="Bulleted list of accomplishments or details.",
        examples=[
            [
                "Published 3 papers in top-tier conferences",
                "Awarded Best Student Paper at NeurIPS 2023",
                "Maintained 4.0 GPA in graduate coursework",
            ]
        ],
    )

    @pydantic.model_validator(mode="after")
    def validate_content_exists(self) -> Self:
        """Ensure at least one content type is provided.

        Why:
            A paragraph must have some content - either simple text, titled content,
            titled bullets, or bullets. Empty paragraphs would break template rendering.

        Returns:
            Self if validation passes.

        Raises:
            ValueError: If no content type is provided.
        """
        has_text = self.text is not None and self.text.strip() != ""
        has_title = self.title is not None and self.title.strip() != ""
        has_content = self.content is not None and self.content.strip() != ""
        has_bullets = self.bullets is not None and len(self.bullets) > 0

        # Valid combinations:
        # 1. Just text
        # 2. Title + content
        # 3. Title + bullets
        # 4. Just bullets
        # 5. Content without title (for backwards compatibility)

        # Check if at least something exists
        if not (has_text or has_title or has_content or has_bullets):
            raise ValueError(
                "Paragraph must have at least one content type: 'text', 'title', "
                "'content', or 'bullets'"
            )

        # If title is provided, it must have either content or bullets
        if has_title and not (has_content or has_bullets):
            raise ValueError(
                "If 'title' is provided, either 'content' or 'bullets' must also be provided"
            )

        # Don't allow text to be mixed with other fields
        if has_text and (has_title or has_content or has_bullets):
            raise ValueError(
                "'text' cannot be combined with 'title', 'content', or 'bullets'"
            )

        return self
