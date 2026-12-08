from pathlib import Path

import pandas as pd

from src.main import load_and_process_data

DATASET = Path(__file__).resolve().parents[1] / "data" / "dataset.csv"


def test_no_duplicates(tmp_path):
    original = pd.read_csv(DATASET)
    output = tmp_path / "processed_dataset.csv"

    cleaned = load_and_process_data(DATASET, output)
    assert not cleaned.duplicated().any()
    pd.testing.assert_frame_equal(
        cleaned.reset_index(drop=True),
        original.drop_duplicates().reset_index(drop=True),
    )
    pd.testing.assert_frame_equal(pd.read_csv(output), cleaned.reset_index(drop=True))
