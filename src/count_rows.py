from pathlib import Path

# Locate the RetailPulse project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Define our dataset folders
DATASETS = {
    "Clean": BASE_DIR / "data" / "raw" / "retail_clean_dataset",
    "Contaminated": BASE_DIR / "data" / "raw" / "retail_contaminated_dataset",
}

# Function to count CSV records
def count_csv_rows(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        total_rows = sum(1 for line in file)

    return total_rows - 1

# Process both datasets
for dataset_name, folder in DATASETS.items():
    print(f"\n{'=' * 55}")
    print(f"DATASET: {dataset_name}")
    print(f"{'=' * 55}")

    for csv_file in sorted(folder.glob("*.csv")):
        total_rows = count_csv_rows(csv_file)
        print(f"{csv_file.name}: {total_rows:,} records")
