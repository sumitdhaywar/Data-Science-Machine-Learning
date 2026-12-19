import pandas as pd
from datamind.data_loader import load_csv
from unittest.mock import patch


def test_load_csv():
    df = load_csv(
        "data/datamind_business_sales_day10.csv"
    )

    assert isinstance(df["data"], pd.DataFrame)
    assert df["success"]==True
def test_load_csv_file_not_found():
    result = load_csv(
            "data/datamind_business_salesday10.csv"
        )
    assert result["success"]==False
    assert result["data"] is None
    assert result["error"] == "File not found"   
def test_empty_csv_file():
    result =load_csv("data/empty_test.csv")
    assert result["success"]==False
    assert result["data"] is None
    assert result["error"]=="CSV file is empty"
def test_invalid_csv_file():
    result =load_csv("data/invalid_test.csv")
    assert result["success"]==False
    assert result["data"] is None
    assert result["error"]=="Invalid CSV Format"
def test_permission_error():
    with patch(
        "datamind.data_loader.pd.read_csv"
    ) as mock_read:

        mock_read.side_effect = PermissionError

        result = load_csv(
            "data/datamind_business_sales_day10.csv"
        )

    assert result["success"] is False
    assert result["data"] is None
    assert result["error"] == "Permission error"
