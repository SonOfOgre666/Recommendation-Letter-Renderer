import pathlib

import pydantic

from .base import BaseModelWithoutExtraKeys
from .design.classic_theme import ClassicTheme
from .design.design import Design
from .letter.letter import Letter
from .locale.locale import EnglishLocale, Locale
from .settings.settings import Settings
from .validation_context import get_input_file_path


class RenderLetterModel(BaseModelWithoutExtraKeys):
    # Technically, `letter` is a required field, but we don't pass it to the JSON Schema
    # so that the same schema can be used for standalone design, locale, and settings
    # files.
    model_config = pydantic.ConfigDict(json_schema_extra={"required": []})
    letter: Letter | None = pydantic.Field(
        default=None,
        title="Letter",
        description="The content of the recommendation letter.",
    )
    design: Design = pydantic.Field(
        default_factory=ClassicTheme,
        title="Design",
        description=(
            "The design information of the letter. The default is the `classic` theme."
        ),
    )
    locale: Locale = pydantic.Field(
        default_factory=EnglishLocale,
        title="Locale Catalog",
        description=(
            "The locale catalog of the letter to allow the support of multiple"
            " languages."
        ),
    )
    settings: Settings = pydantic.Field(
        default_factory=Settings,
        title="RenderCV Settings",
        description="The settings of the RenderCV.",
    )

    _input_file_path: pathlib.Path | None = pydantic.PrivateAttr(default=None)

    @pydantic.model_validator(mode="after")
    def set_input_file_path(self, info: pydantic.ValidationInfo) -> "RenderLetterModel":
        """Store input file path in private attribute for path resolution.

        Why:
            Photo paths and other relative references need input file location
            for resolution. Private attribute stores this after validation for
            downstream processing.

        Args:
            info: Validation context containing input file path.

        Returns:
            Model instance with _input_file_path set.
        """
        self._input_file_path = get_input_file_path(info)
        return self
