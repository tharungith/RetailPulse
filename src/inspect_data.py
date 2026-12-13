from pathlib import Path
import pandas as pd

# Find the main RetailPulse project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Define the two dataset folders
DATASETS = {
    "Clean": BASE_DIR / "data" / "raw" / "retail_clean_dataset",
    "Contaminated": BASE_DIR / "data" / "raw" / "retail_contaminated_dataset",
}

# Inspect each CSV file
for dataset_name, folder in DATASETS.items():
    print(f"\n{'=' * 60}")
    print(f"DATASET: {dataset_name}")
    print(f"{'=' * 60}")

    for csv_file in sorted(folder.glob("*.csv")):
        print(f"\nFile: {csv_file.name}")

        # Read only the first 5 rows
        sample = pd.read_csv(csv_file, nrows=5)

        print(f"Columns: {list(sample.columns)}")
        print(f"Sample rows: {len(sample)}")
        print(f"File size: {csv_file.stat().st_size / (1024 * 1024):.2f} MB")
