import json

import pytest

from evaluation.loader import (
    DatasetLoadError,
    load_dataset,
    load_screening_dataset,
)

from app.schemas.enums import EmailCategory, EmailType


@pytest.fixture
def valid_dataset():
    return load_screening_dataset().model_dump(mode="json")


def write_dataset(tmp_path, payload):
    path = tmp_path / "dataset.json"

    path.write_text(
        json.dumps(payload),
        encoding="utf-8",
    )

    return path


# 1. Successful loading

def test_screening_dataset_loads():
    dataset = load_screening_dataset()

    assert dataset.split == "screening"
    assert dataset.datasetVersion == "1.1.0"
    assert len(dataset.cases) == 11


# 2. Unique case identifiers

def test_case_ids_are_unique():
    dataset = load_screening_dataset()

    ids = [case.id for case in dataset.cases]

    assert len(ids) == len(set(ids))


# 3. Duplicate identifiers rejected

def test_duplicate_case_ids(tmp_path, valid_dataset):
    valid_dataset["cases"].append(
        valid_dataset["cases"][0]
    )

    path = write_dataset(tmp_path, valid_dataset)

    with pytest.raises(DatasetLoadError):
        load_dataset(path)


# 4. Empty datasets rejected

def test_empty_dataset(tmp_path, valid_dataset):
    valid_dataset["cases"] = []

    path = write_dataset(tmp_path, valid_dataset)

    with pytest.raises(
        DatasetLoadError,
        match="contains no evaluation cases",
    ):
        load_dataset(path)


# 5. Missing files rejected

def test_missing_dataset(tmp_path):
    with pytest.raises(DatasetLoadError):
        load_dataset(tmp_path / "missing.json")


# 6. Malformed JSON rejected

def test_invalid_json(tmp_path):
    path = tmp_path / "invalid.json"

    path.write_text(
        "{invalid json",
        encoding="utf-8",
    )

    with pytest.raises(DatasetLoadError):
        load_dataset(path)


# 7. Missing required fields rejected

def test_missing_required_field(tmp_path, valid_dataset):
    del valid_dataset["cases"][0]["expected"]["category"]

    path = write_dataset(tmp_path, valid_dataset)

    with pytest.raises(DatasetLoadError):
        load_dataset(path)


# 8. Invalid classifications rejected

def test_invalid_category(tmp_path, valid_dataset):
    valid_dataset["cases"][0]["expected"]["category"] = (
        "UNKNOWN"
    )

    path = write_dataset(tmp_path, valid_dataset)

    with pytest.raises(DatasetLoadError):
        load_dataset(path)


# 9. All email categories covered

def test_category_coverage():
    dataset = load_screening_dataset()

    categories = {
        case.expected.category
        for case in dataset.cases
    }

    assert categories == set(EmailCategory)


# 10. All email types covered

def test_email_type_coverage():
    dataset = load_screening_dataset()

    types = {
        case.expected.type
        for case in dataset.cases
    }

    assert types == set(EmailType)


# 11. Invalid temporal context rejected

def test_invalid_temporal_context(
    tmp_path,
    valid_dataset,
):
    valid_dataset["cases"][0]["email"]["referenceTime"] = (
        "2020-01-01T00:00:00+00:00"
    )

    path = write_dataset(tmp_path, valid_dataset)

    with pytest.raises(DatasetLoadError):
        load_dataset(path)


# 12. Dataset loading is repeatable

def test_dataset_loading_is_repeatable():
    first = load_screening_dataset()
    second = load_screening_dataset()

    assert first.model_dump(mode="json") == (
        second.model_dump(mode="json")
    )