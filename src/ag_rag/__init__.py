"""Public package interface for ag-rag."""

from typing import Final

__all__ = ["__version__", "get_version"]

__version__: Final[str] = "0.0.1"


def get_version() -> str:
    """Return the installed package version."""
    return __version__
