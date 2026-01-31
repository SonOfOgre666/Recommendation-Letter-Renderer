from dataclasses import dataclass, field


@dataclass
class RenderLetterValidationError:
    location: tuple[str, ...]
    yaml_location: tuple[tuple[int, int], tuple[int, int]] | None
    message: str
    input: str


@dataclass
class RenderLetterUserError(ValueError):
    message: str | None = field(default=None)


@dataclass
class RenderLetterUserValidationError(ValueError):
    validation_errors: list[RenderLetterValidationError]


@dataclass
class RenderLetterInternalError(RuntimeError):
    message: str
