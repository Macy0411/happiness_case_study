import pandas as pd
from pathlib import Path

def ensure_dirs(path: Path):
    (path / "raw").mkdir(parents=True, exist_ok=True)
    (path / "clean").mkdir(parents=True, exist_ok=True)

def ingest_data(input_path: str = "data/HappinessIndexData.csv", output_path: str = "data/raw/HappinessIndexData_raw.csv"):
    data_dir = Path("data")
    ensure_dirs(data_dir)
    df = pd.read_csv(input_path)
    print(f"✅ Raw data loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    df.to_csv(output_path, index=False)
    print(f"💾 Raw data saved to {output_path}")

if __name__ == "__main__":
    ingest_data()