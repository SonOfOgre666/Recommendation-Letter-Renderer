"""Entry point for the RenderLetter CLI.

Why:
    Users might install RenderLetter with `pip install renderletter` instead of
    `pip install renderletter[full]`. This module catches that case and shows a helpful
    error message instead of a confusing `ImportError`.
"""

import sys


def entry_point() -> None:
    """Entry point for the RenderLetter CLI."""
    try:
        from .app import app as cli_app  # NOQA: PLC0415
    except ImportError:
        error_message = """
It looks like you installed RenderLetter with:

    pip install renderletter

But RenderLetter needs to be installed with:

    pip install "renderletter[full]"

Please reinstall with the correct command above.
"""
        sys.stderr.write(error_message)
        raise SystemExit(1) from None

    cli_app()
