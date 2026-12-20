
import pandas as pd

from datamind.data_loader import load_file
from datamind.data_analyzer.dataset_overview import (
    get_dataset_overview,
)

def test_dataset_overview_normal_dataframe():
    df = pd.DataFrame({
        "Product": ["Laptop", "Mouse", "Keyboard"],
        "Sales": [50000, 2000, 1500],
        "Region": ["West", "North", "South"],
    })

    result = get_dataset_overview(df)

    assert result["success"] is True
    assert result["data"]["total_rows"] == 3
    assert result["data"]["total_columns"] == 3
    assert result["data"]["column_names"] == [
        "Product", "Sales", "Region"
    ]
    assert result["data"]["missing_cells"] == 0
    assert len(result["data"]["columns_info"]) == 3
    assert result["data"]["memory_usage_bytes"] > 0
    assert result["error"] is None


def test_dataset_overview_empty_dataframe():
    df = pd.DataFrame()

    result = get_dataset_overview(df)

    assert result["success"] is True
    assert result["data"]["total_rows"] == 0
    assert result["data"]["total_columns"] == 0
    assert result["data"]["missing_cells"] == 0


def test_dataset_overview_missing_values():
    df = pd.DataFrame({
        "Product": ["Laptop", None, "Mouse"],
        "Sales": [50000, 2000, None],
    })

    result = get_dataset_overview(df)

    assert result["success"] is True
    assert result["data"]["missing_cells"] == 2


def test_dataset_overview_different_data_types():
    df = pd.DataFrame({
        "Product": ["Laptop", "Mouse"],
        "Sales": [50000, 2000],
        "Price": [50000.50, 2000.75],
    })

    result = get_dataset_overview(df)

    assert result["success"] is True

    columns_info = result["data"]["columns_info"]

    assert columns_info[0]["data_type"] in ("object", "str")
    assert columns_info[1]["data_type"] == "int64"
    assert columns_info[2]["data_type"] == "float64"


def test_dataset_overview_invalid_input():
    result = get_dataset_overview("not a dataframe")

    assert result["success"] is False
    assert result["data"] is None
    assert result["error"] is not None


def test_dataset_overview_duplicate_column_names():
    df = pd.DataFrame(
        [[100, 200.5]],
        columns=["Sales", "Sales"],
    )

    result = get_dataset_overview(df)

    assert result["success"] is True
    assert result["data"]["column_names"] == [
        "Sales", "Sales"
    ]
    assert len(result["data"]["columns_info"]) == 2
    assert result["data"]["columns_info"][0]["data_type"] == "int64"
    assert result["data"]["columns_info"][1]["data_type"] == "float64"


def test_dataset_overview_large_dataframe():
    df = pd.DataFrame({
        "Sales": range(10000),
        "Quantity": range(10000),
    })

    result = get_dataset_overview(df)

    assert result["success"] is True
    assert result["data"]["total_rows"] == 10000
    assert result["data"]["total_columns"] == 2
    assert result["data"]["memory_usage_bytes"] > 0
from datamind.data_loader import load_file


def test_dataset_overview_with_data_loader():
    file_path = "data/datamind_business_sales_day10.csv"

    load_result = load_file(file_path)

    assert load_result["success"] is True

    df = load_result["data"]

    overview_result = get_dataset_overview(df)

    assert overview_result["success"] is True
    assert overview_result["data"]["total_rows"] == 15
    assert overview_result["data"]["total_columns"] == 9