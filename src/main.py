from pathlib import Path

import pandas as pd


def load_and_process_data(
    filepath="data/dataset.csv", output_path="data/processed_dataset.csv"
):
    """Remove duplicate rows and write the cleaned dataset as a CSV."""
    data = pd.read_csv(filepath)
    cleaned = data.drop_duplicates()

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(output, index=False)

    print(f"Original dataset shape: {data.shape}")
    print(f"Dataset shape after removing duplicates: {cleaned.shape}")
    print(f"Removed {len(data) - len(cleaned)} duplicate rows.")
    print(f"Processed dataset saved to {output}")
    return cleaned


if __name__ == "__main__":
    load_and_process_data()
