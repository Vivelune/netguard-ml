"""Verify that the CIC-IDS2017 dataset is present and readable."""

from pathlib import Path

RAW_DIR = Path("data/raw")

EXPECTED_FILES = [
    "Monday-WorkingHours.pcap_ISCX.csv",
    "Tuesday-WorkingHours.pcap_ISCX.csv",
    "Wednesday-workingHours.pcap_ISCX.csv",
    "Thursday-WorkingHours-Morning-WebAttacks.pcap_ISCX.csv",
    "Thursday-WorkingHours-Afternoon-Infilteration.pcap_ISCX.csv",
    "Friday-WorkingHours-Morning.pcap_ISCX.csv",
    "Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv",
    "Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv",
]


def main() -> None:
    if not RAW_DIR.exists():
        print(f"ERROR: {RAW_DIR} does not exist.")
        print("See data/README.md for download instructions.")
        return

    print(f"Checking {RAW_DIR} ...\n")
    missing = []
    total_size_mb = 0.0
    for name in EXPECTED_FILES:
        path = RAW_DIR / name
        if path.exists():
            size_mb = path.stat().st_size / (1024 * 1024)
            total_size_mb += size_mb
            print(f"  OK   {name:<55} {size_mb:>7.1f} MB")
        else:
            print(f"  MISS {name}")
            missing.append(name)

    print()
    if missing:
        print(f"{len(missing)} file(s) missing.")
        print("Download the MachineLearningCSV package from:")
        print("  https://www.unb.ca/cic/datasets/ids-2017.html")
        print(f"and place the CSVs in {RAW_DIR}/")
    else:
        print(f"All 8 files present. Total size: {total_size_mb:.1f} MB")


if __name__ == "__main__":
    main()
