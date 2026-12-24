from pathlib import Path

from pydantic import ValidationError

from evaluation.schemas import EvaluationDataset


DATASETS_DIRECTORY = (
    Path(__file__).resolve().parent / "datasets"
)


class DatasetLoadError(Exception):
    """Raised when an evaluation dataset cannot be loaded."""


def load_dataset(
    file_path: str | Path,
) -> EvaluationDataset:

    path = Path(file_path)

    try:
        content = path.read_text(encoding="utf-8")

    except (OSError, UnicodeError) as exc:
        raise DatasetLoadError(
            f"Unable to read dataset: {path.name}"
        ) from exc

    try:
        dataset = EvaluationDataset.model_validate_json(
            content
        )

    except ValidationError as exc:
        raise DatasetLoadError(
            f"Invalid evaluation dataset: {path.name}"
        ) from exc

    if not dataset.cases:
        raise DatasetLoadError(
            f"Dataset contains no evaluation cases: {path.name}"
        )

    return dataset


def load_screening_dataset() -> EvaluationDataset:

    return load_dataset(
        DATASETS_DIRECTORY / "screening.json"
    )