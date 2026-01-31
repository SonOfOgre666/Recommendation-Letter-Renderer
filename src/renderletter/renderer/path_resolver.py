import pathlib

from renderletter.schema.models.renderletter_model import RenderLetterModel

from .templater.string_processor import substitute_placeholders


def resolve_renderletter_file_path(
    renderletter_model: RenderLetterModel, file_path: pathlib.Path
) -> pathlib.Path:
    """Resolve output file path with placeholder substitution and directory creation.

    Why:
        Users specify output paths like `NAME_LETTER_YEAR.pdf` with placeholders
        for dynamic naming. Substitution uses current date and letter author name to
        generate actual file names, creating parent directories if needed.

    Example:
        ```py
        # Given model with name="John Doe" and year=2025
        path = resolve_renderletter_file_path(
            model, pathlib.Path("output/NAME_IN_LOWER_SNAKE_CASE_LETTER_YEAR.pdf")
        )
        # Returns: pathlib.Path("output/john_doe_LETTER_2025.pdf")
        ```

    Args:
        renderletter_model: Letter model containing name and date for substitution.
        file_path: Template path with placeholders.

    Returns:
        Resolved absolute path with substituted filename.
    """
    current_date = renderletter_model.settings.current_date
    current_date_month_index = current_date.month - 1

    # For letters, use recommender and candidate names for file naming
    if renderletter_model.letter:
        name = renderletter_model.letter.recommender_name
        candidate_name = renderletter_model.letter.candidate_name
    else:
        name = "Letter"
        candidate_name = "Candidate"

    file_path_placeholders = {
        "MONTH_NAME": renderletter_model.locale.month_names[current_date_month_index],
        "MONTH_ABBREVIATION": renderletter_model.locale.month_abbreviations[
            current_date_month_index
        ],
        "MONTH": str(current_date.month),
        "MONTH_IN_TWO_DIGITS": f"{current_date.month:02d}",
        "YEAR": str(current_date.year),
        "YEAR_IN_TWO_DIGITS": str(current_date.year)[-2:],
        "NAME": name,
        "NAME_IN_SNAKE_CASE": name.replace(" ", "_") if name else None,
        "NAME_IN_LOWER_SNAKE_CASE": (
            name.replace(" ", "_").lower() if name else None
        ),
        "NAME_IN_UPPER_SNAKE_CASE": (
            name.replace(" ", "_").upper() if name else None
        ),
        "NAME_IN_KEBAB_CASE": name.replace(" ", "-") if name else None,
        "NAME_IN_LOWER_KEBAB_CASE": (
            name.replace(" ", "-").lower() if name else None
        ),
        "NAME_IN_UPPER_KEBAB_CASE": (
            name.replace(" ", "-").upper() if name else None
        ),
        "CANDIDATE_NAME": candidate_name,
        "CANDIDATE_NAME_IN_SNAKE_CASE": candidate_name.replace(" ", "_") if candidate_name else None,
        "CANDIDATE_NAME_IN_LOWER_SNAKE_CASE": (
            candidate_name.replace(" ", "_").lower() if candidate_name else None
        ),
    }
    file_path_placeholders = {
        k: v for k, v in file_path_placeholders.items() if v is not None
    }
    file_name = substitute_placeholders(file_path.name, file_path_placeholders)
    resolved_file_path = file_path.parent / file_name
    resolved_file_path.parent.mkdir(parents=True, exist_ok=True)
    return resolved_file_path
