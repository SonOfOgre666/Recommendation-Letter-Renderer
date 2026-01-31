from enum import Enum


class CustomPydanticErrorTypes(str, Enum):
    entry_validation = "renderletter_entry_validation_error"
    other = "renderletter_other_error"
