import pathlib
import time
from collections.abc import Callable
from typing import Unpack

import jinja2
import ruamel.yaml

from renderletter.exception import RenderLetterUserError, RenderLetterUserValidationError
from renderletter.renderer.html import generate_html
from renderletter.renderer.markdown import generate_markdown
from renderletter.renderer.pdf_png import generate_pdf, generate_png
from renderletter.renderer.typst import generate_typst
from renderletter.schema.renderletter_model_builder import (
    BuildRenderletterModelArguments,
    build_renderletter_dictionary_and_model,
)

from .progress_panel import ProgressPanel


def timed_step[T, **P](
    message: str,
    progress_panel: ProgressPanel,
    func: Callable[P, T],
    *args: P.args,
    **kwargs: P.kwargs,
) -> T:
    """Execute function, measure timing, and update progress panel with result.

    Why:
        Each generation step (Typst, PDF, PNG) returns file paths. This wrapper
        times execution and automatically displays results in progress panel.

    Example:
        ```py
        pdf_path = timed_step(
            "Generated PDF", progress, generate_pdf, renderletter_model, typst_path
        )
        # Progress shows: ✓ 150 ms  Generated PDF: ./letter.pdf
        ```

    Args:
        message: Step description for progress display.
        progress_panel: Progress panel to update.
        func: Function to execute and time.
        args: Positional arguments for func.
        kwargs: Keyword arguments for func.

    Returns:
        Function result.
    """
    start = time.perf_counter()
    result = func(*args, **kwargs)
    end = time.perf_counter()
    timing_ms = f"{(end - start) * 1000:.0f}"

    paths: list[pathlib.Path] = []
    if isinstance(result, pathlib.Path):
        paths = [result]
    elif isinstance(result, list) and result:
        if len(result) > 1:
            message = f"{message}s"
        paths = result  # ty: ignore[invalid-assignment]

    if paths:
        progress_panel.update_progress(
            time_took=timing_ms, message=message, paths=paths
        )

    return result


def run_renderletter(
    main_input_file_path_or_contents: pathlib.Path | str,
    progress: ProgressPanel,
    **kwargs: Unpack[BuildRenderletterModelArguments],
):
    """Execute complete letter generation pipeline with progress tracking and error handling.

    Why:
        Orchestrates the full flow: YAML → Pydantic validation → Typst generation →
        PDF/PNG/HTML/Markdown outputs. Catches all error types and displays them
        through progress panel for clean CLI experience.

    Example:
        ```py
        with ProgressPanel() as progress:
            run_renderletter(
                Path("letter.yaml"), progress, pdf_path="output.pdf", dont_generate_png=True
            )
        # Generates PDF, skips PNG, shows progress for each step
        ```

    Args:
        main_input_file_path_or_contents: YAML file path or raw content string.
        progress: Progress panel for output display.
        kwargs: Optional overrides for design/locale files, output paths, and generation flags.
    """
    try:
        _, renderletter_model = timed_step(
            "Validated the input file",
            progress,
            build_renderletter_dictionary_and_model,
            main_input_file_path_or_contents,
            **kwargs,
        )
        typst_path = timed_step(
            "Generated Typst",
            progress,
            generate_typst,
            renderletter_model,
        )
        timed_step(
            "Generated PDF",
            progress,
            generate_pdf,
            renderletter_model,
            typst_path,
        )
        timed_step(
            "Generated PNG",
            progress,
            generate_png,
            renderletter_model,
            typst_path,
        )
        md_path = timed_step(
            "Generated Markdown",
            progress,
            generate_markdown,
            renderletter_model,
        )
        timed_step(
            "Generated HTML",
            progress,
            generate_html,
            renderletter_model,
            md_path,
        )
        progress.finish_progress()
    except RenderLetterUserError as e:
        progress.print_user_error(e)
    except ruamel.yaml.YAMLError as e:
        progress.print_user_error(
            RenderLetterUserError(message=f"This is not a valid YAML file!\n\n{e}")
        )
    except jinja2.exceptions.TemplateSyntaxError as e:
        progress.print_user_error(
            RenderLetterUserError(
                message=(
                    f"There is a problem with the template ({e.filename}) at line"
                    f" {e.lineno}!\n\n{e}"
                )
            )
        )
    except OSError as e:
        progress.print_user_error(RenderLetterUserError(message=f"OS Error: {e}"))
    except RenderLetterUserValidationError as e:
        progress.print_validation_errors(e.validation_errors)
