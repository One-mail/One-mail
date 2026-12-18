"""Smoke tests verifying the Python AI service runtime environment."""

import sys

from pydantic import BaseModel


class SyntheticPayload(BaseModel):
    """Minimal synthetic model used to verify Pydantic validation."""

    name: str
    count: int


def test_python_version_is_3_14() -> None:
    """Verify the interpreter is Python 3.14."""
    assert (sys.version_info.major, sys.version_info.minor) == (3, 14)


def test_google_genai_imports() -> None:
    """Verify the Google GenAI SDK can be imported offline."""
    from google import genai

    assert hasattr(genai, "Client")


def test_pydantic_validates_synthetic_object() -> None:
    """Verify Pydantic imports and validates a simple synthetic model."""
    payload = SyntheticPayload(name="smoke-check", count="3")

    assert payload.name == "smoke-check"
    assert payload.count == 3


def test_python_dotenv_imports() -> None:
    """Verify python-dotenv imports successfully."""
    from dotenv import load_dotenv

    assert callable(load_dotenv)


def test_app_package_imports() -> None:
    """Verify the local app package is importable."""
    import app

    assert app.__name__ == "app"
