# Practical Activity 3.2 — Duplicate Removal

This project removes exact duplicate rows from the supplied course dataset. It writes the cleaned CSV to `data/processed_dataset.csv`.

## Reproduce the results

From the repository root, run:

```sh
python -m pip install -r requirements.txt
python src/main.py
python -m pytest tests/ -v
```

The original CSV contains 1,190 rows and 12 columns. The cleaned CSV contains 918 rows and 12 columns, with 272 duplicate rows removed.

GitHub Actions installs the dependencies and runs the tests when changes are pushed to `main` or a pull request targets `main`.
