"""Load the CIC-IDS2017 CSVs into a single DataFrame."""

from pathlib import Path

import pandas as pd

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
PARQUET_PATH = PROCESSED_DIR / "flows.parquet"

# The 8 daily files
DAILY_FILES = [
    "Monday-WorkingHours.pcap_ISCX.csv",
    "Tuesday-WorkingHours.pcap_ISCX.csv",
    "Wednesday-workingHours.pcap_ISCX.csv",
    "Thursday-WorkingHours-Morning-WebAttacks.pcap_ISCX.csv",
    "Thursday-WorkingHours-Afternoon-Infilteration.pcap_ISCX.csv",
    "Friday-WorkingHours-Morning.pcap_ISCX.csv",
    "Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv",
    "Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv",
]


def _snake_case_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize headers: strip spaces, lowercase, replace spaces with underscores."""
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
        .str.replace("/", "_", regex=False)
    )
    return df


def load_daily_csv(path: Path) -> pd.DataFrame:
    """Load one daily CSV, clean column names, and tag its source day."""
    df = pd.read_csv(path, low_memory=False)
    df = _snake_case_columns(df)
    df["source_day"] = path.name.split("-")[0].lower()  # "monday", "tuesday", ...
    return df


def load_all() -> pd.DataFrame:
    """Load all 8 daily CSVs and concatenate them."""
    frames = []
    for name in DAILY_FILES:
        path = RAW_DIR / name
        if not path.exists():
            raise FileNotFoundError(f"Missing file: {path}")
        frames.append(load_daily_csv(path))
    return pd.concat(frames, ignore_index=True)


def convert_to_parquet() -> Path:
    """Load all CSVs and write a single Parquet file."""
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    df = load_all()
    df.to_parquet(PARQUET_PATH, index=False)
    return PARQUET_PATH


def load_parquet(path: Path = PARQUET_PATH) -> pd.DataFrame:
    """Load the combined Parquet file."""
    return pd.read_parquet(path)


if __name__ == "__main__":
    print("Converting CSVs to Parquet ...")
    out = convert_to_parquet()
    print(f"Wrote {out}")
