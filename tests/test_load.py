from pathlib import Path

import pandas as pd

from netguard.data.load import _snake_case_columns, load_daily_csv


def test_snake_case_columns():
    df = pd.DataFrame({" Destination Port": [1], " Flow Bytes/s": [2]})
    out = _snake_case_columns(df)
    assert "destination_port" in out.columns
    assert "flow_bytes_s" in out.columns


def test_load_daily_csv_adds_source_day(tmp_path: Path):
    fixture = Path("tests/fixtures/sample.csv")
    # simulate the filename pattern the loader expects
    dest = tmp_path / "Monday-WorkingHours.pcap_ISCX.csv"
    dest.write_bytes(fixture.read_bytes())

    df = load_daily_csv(dest)
    assert "source_day" in df.columns
    assert df["source_day"].iloc[0] == "monday"
    assert "destination_port" in df.columns
    assert "label" in df.columns
