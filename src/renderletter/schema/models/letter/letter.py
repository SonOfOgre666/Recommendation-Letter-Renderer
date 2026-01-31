"""Letter model for recommendation letter generation."""

import functools
from datetime import date as Date
from typing import Any, Self

import pydantic
import pydantic_extra_types.phone_numbers as pydantic_phone_numbers

from renderletter.exception import RenderLetterInternalError

from ..base import BaseModelWithExtraKeys
from ..path import ExistingPathRelativeToInput
from .paragraph import LetterParagraph

email_validator = pydantic.TypeAdapter(pydantic.EmailStr)
phone_validator = pydantic.TypeAdapter(pydantic_phone_numbers.PhoneNumber)


class Letter(BaseModelWithExtraKeys):
    """Recommendation letter data model.

    This model represents all the information needed to generate a professional
    recommendation letter, including recommender details, candidate information,
    recipient address, and the letter body content.

    Example:
        letter:
          recommender_name: "Prof. Jane Smith"
          recommender_title: "Professor of Computer Science"
          recommender_organization: "MIT"
          recommender_email: "jsmith@mit.edu"
          candidate_name: "John Doe"
          candidate_position: "PhD Program in Machine Learning"
          date: 2024-01-30
          opening_paragraph: |
            I am writing to enthusiastically recommend John Doe...
          body_paragraphs:
            - title: "Research Excellence"
              content: |
                John has demonstrated exceptional research capabilities...
          closing_paragraph: |
            In summary, I give John my highest recommendation...
    """

    # Recommender information
    recommender_name: str = pydantic.Field(
        description="Full name of the person writing the recommendation.",
        examples=["Prof. Jane Smith", "Dr. Robert Johnson"],
    )
    recommender_title: str | None = pydantic.Field(
        default=None,
        description="Professional title of the recommender.",
        examples=[
            "Professor of Computer Science",
            "Senior Software Engineer",
            "Department Chair",
        ],
    )
    recommender_organization: str | None = pydantic.Field(
        default=None,
        description="Organization or institution of the recommender.",
        examples=["MIT", "Google Inc.", "Stanford University"],
    )
    recommender_email: pydantic.EmailStr | None = pydantic.Field(
        default=None,
        description="Email address of the recommender.",
        examples=["jsmith@mit.edu", "robert.johnson@company.com"],
    )
    recommender_phone: pydantic_phone_numbers.PhoneNumber | None = pydantic.Field(
        default=None,
        description=(
            "Phone number with country code in international format (e.g., +1 for USA,"
            " +44 for UK). The display format is controlled by"
            " `design.letterhead_phone_format`."
        ),
        examples=["+1-617-555-0100", "+44 20 1234 5678"],
    )
    recommender_address: str | None = pydantic.Field(
        default=None,
        description="Physical address of the recommender (can be multi-line).",
        examples=[
            "32 Vassar Street\nCambridge, MA 02139",
            "1600 Amphitheatre Parkway\nMountain View, CA 94043",
        ],
    )

    # Candidate information
    candidate_name: str = pydantic.Field(
        description="Full name of the person being recommended.",
        examples=["John Doe", "Jane Smith"],
    )
    candidate_position: str | None = pydantic.Field(
        default=None,
        description="Position or program the candidate is being recommended for.",
        examples=[
            "PhD Program in Machine Learning",
            "Software Engineering Position",
            "Research Fellowship",
        ],
    )

    # Recipient information (optional for generic letters)
    recipient_name: str | None = pydantic.Field(
        default=None,
        description=(
            "Name of the person or committee receiving the letter. Leave empty for"
            " generic letters ('To Whom It May Concern')."
        ),
        examples=["Dr. Sarah Johnson", "Admissions Committee"],
    )
    recipient_title: str | None = pydantic.Field(
        default=None,
        description="Title of the recipient.",
        examples=["Director of Graduate Admissions", "Hiring Manager"],
    )
    recipient_organization: str | None = pydantic.Field(
        default=None,
        description="Organization of the recipient.",
        examples=["Stanford University", "Google Inc."],
    )
    recipient_address: str | None = pydantic.Field(
        default=None,
        description="Address of the recipient (can be multi-line).",
        examples=[
            "Office of Graduate Admissions\nStanford University\nStanford, CA 94305"
        ],
    )

    # Letter metadata
    date: Date | None = pydantic.Field(
        default=None,
        description=(
            "Date of the letter. If not provided, defaults to"
            " `settings.current_date` or today's date."
        ),
        examples=["2024-01-30"],
    )
    subject: str | None = pydantic.Field(
        default=None,
        description="Subject line for the letter (optional).",
        examples=[
            "Recommendation for John Doe",
            "Letter of Recommendation",
        ],
    )
    salutation: str | None = pydantic.Field(
        default=None,
        description=(
            "Letter salutation. If not provided, defaults to locale-based salutation"
            " (e.g., 'Dear Dr. Johnson' or 'To Whom It May Concern')."
        ),
        examples=["Dear Dr. Johnson", "Dear Members of the Committee"],
    )
    closing: str | None = pydantic.Field(
        default=None,
        description=(
            "Letter closing phrase. If not provided, defaults to locale-based closing"
            " (e.g., 'Sincerely')."
        ),
        examples=["Sincerely", "Best regards", "Respectfully"],
    )

    # Letter body
    opening_paragraph: str = pydantic.Field(
        description=(
            "Opening paragraph introducing the candidate and your relationship with"
            " them."
        ),
        examples=[
            (
                "I am writing to enthusiastically recommend John Doe for admission to"
                " your PhD program in Machine Learning. I have known John for three"
                " years as his research advisor..."
            )
        ],
    )
    body_paragraphs: list[LetterParagraph] = pydantic.Field(
        description=(
            "Main content paragraphs of the letter. Can include simple text,"
            " titled sections, or bulleted lists."
        ),
        examples=[
            [
                {
                    "title": "Research Excellence",
                    "content": (
                        "John has demonstrated exceptional research capabilities..."
                    ),
                }
            ]
        ],
    )
    closing_paragraph: str = pydantic.Field(
        description=(
            "Closing paragraph summarizing your recommendation and offering further"
            " contact."
        ),
        examples=[
            (
                "In summary, I give John my highest recommendation without"
                " reservation. Please feel free to contact me if you have any"
                " questions."
            )
        ],
    )

    # Optional images
    signature_image: ExistingPathRelativeToInput | None = pydantic.Field(
        default=None,
        description="Path to signature image file, relative to the YAML file.",
        examples=["signature.png", "images/signature.jpg"],
    )
    letterhead_image: ExistingPathRelativeToInput | None = pydantic.Field(
        default=None,
        description=(
            "Path to letterhead image file, relative to the YAML file. Displayed at"
            " the top of the letter."
        ),
        examples=["letterhead.png", "images/university-logo.jpg"],
    )

    # Store the order of the keys for custom field ordering
    _key_order: list[str] = pydantic.PrivateAttr(default_factory=list)

    @pydantic.model_validator(mode="wrap")
    @classmethod
    def capture_input_order(
        cls, data: Any, handler: pydantic.ModelWrapValidatorHandler[Self]
    ) -> "Letter":
        """Preserve YAML field order for custom rendering order.

        Why:
            Allows users to define field order in YAML which may affect
            template rendering. Wrap validator captures dict key order before
            Pydantic reorders fields.

        Args:
            data: Raw input data before validation.
            handler: Pydantic's validation handler.

        Returns:
            Validated Letter instance with _key_order preserved.
        """
        # If data is already a Letter instance, preserve its _key_order
        if isinstance(data, cls):
            return data

        # Capture the input order before validation
        key_order = list(data.keys()) if isinstance(data, dict) else []

        # Let Pydantic do its validation
        instance = handler(data)

        # Set the private attribute on the instance:
        # If the values of those keys are None, remove the key from the key_order
        instance._key_order = [key for key in key_order if data.get(key) is not None]

        return instance

    @pydantic.field_validator("recommender_email", mode="plain")
    @classmethod
    def validate_email_field(cls, value: Any) -> pydantic.EmailStr | None:
        """Validate email field with type-specific error messages.

        Args:
            value: Email value to validate.

        Returns:
            Validated email or None.
        """
        if value is None:
            return None

        return email_validator.validate_python(value)

    @pydantic.field_validator("recommender_phone", mode="plain")
    @classmethod
    def validate_phone_field(
        cls, value: Any
    ) -> pydantic_phone_numbers.PhoneNumber | None:
        """Validate phone field with type-specific error messages.

        Args:
            value: Phone number to validate.

        Returns:
            Validated phone number or None.
        """
        if value is None:
            return None

        return phone_validator.validate_python(value)

    @pydantic.field_serializer("recommender_phone")
    def serialize_phone(
        self, phone: pydantic_phone_numbers.PhoneNumber | None
    ) -> str | None:
        """Remove tel: prefix from phone number for clean serialization.

        Why:
            Phone number library adds "tel:" URI scheme for validation.
            Serialization strips prefix so templates render plain numbers.

        Args:
            phone: Validated phone number with tel: prefix.

        Returns:
            Phone string without tel: prefix, or None.
        """
        if phone is not None:
            return str(phone).replace("tel:", "")

        return None
