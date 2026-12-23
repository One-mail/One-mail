import os
from pathlib import Path
from datetime import datetime

from dotenv import load_dotenv
from google import genai
from google.genai import errors
from pydantic import ValidationError

from app.schemas.email_analysis import EmailAnalysis

from app.prompts.email_analysis import (
    PROMPT_VERSION,
    build_system_instruction,
    build_email_input,
)
ENV_PATH = Path(__file__).resolve().parent.parent / ".env"

load_dotenv(ENV_PATH)


def main() -> None:
    api_key = os.getenv("GEMINI_API_KEY")
    model = os.getenv("GEMINI_MODEL")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is missing")

    if not model:
        raise ValueError("GEMINI_MODEL is missing")

    client = genai.Client(api_key=api_key)

    system_instruction = build_system_instruction()

    email_input = build_email_input(
        sender="recruitment@example.com",
        subject="Technical Interview Invitation",
        body=(
            "Dear Aditya,\n\n"
            "You have been shortlisted for the "
            "Software Engineering Internship.\n\n"
            "Your technical interview is scheduled "
            "for December 28, 2026, at 11:00 AM IST.\n\n"
            "Please confirm your availability before "
            "December 25, 2026.\n\n"
            "Regards,\n"
            "Recruitment Team"
        ),
        received_at=datetime.fromisoformat(
            "2026-12-23T10:00:00+05:30"
        ),
        reference_time=datetime.fromisoformat(
            "2026-12-23T12:00:00+05:30"
        ),
    )

    response = client.models.generate_content(
        model=model,
        contents=email_input,
        config={
            "system_instruction": system_instruction,
            "response_mime_type": "application/json",
            "response_json_schema": (
                EmailAnalysis.model_json_schema()
            ),
        },
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response")

    analysis = EmailAnalysis.model_validate_json(
        response.text
    )
    print("\nMODEL:", model)
    print("PROMPT VERSION:", PROMPT_VERSION)

    print("\nVALIDATED EMAIL ANALYSIS:\n")
    print(analysis.model_dump_json(indent=2))

    usage = response.usage_metadata

    if usage:
        print("\nTOKEN USAGE:")
        print("Input:", usage.prompt_token_count)
        print("Output:", usage.candidates_token_count)
        print("Total:", usage.total_token_count)

if __name__ == "__main__":
    try:
        main()

    except ValidationError as exc:
        print("Email analysis validation failed:")

        for error in exc.errors():
            print(
                error["loc"],
                error["msg"],
            )

        raise SystemExit(1)

    except errors.APIError as exc:
        print("Gemini API error:", exc.code)
        raise SystemExit(1)

    except ValueError as exc:
        print("Error:", str(exc))
        raise SystemExit(1)