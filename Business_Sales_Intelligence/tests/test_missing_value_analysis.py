import pandas as pd
import pytest

from datamind.data_analyzer.missing_value_analysis import analyze_missing_values


def test_missing_values_detected():
    df = pd.DataFrame({
        "Product": ["Laptop", None, "Mouse"],
        "Sales": [1000, 2000, None],
        "Quantity": [2, 3, 4]
    })

    result = analyze_missing_values(df)

    assert result["success"] is True
    assert result["data"]["missing_count"]["Product"] == 1
    assert result["data"]["missing_count"]["Sales"] == 1
    assert result["data"]["missing_count"]["Quantity"] == 0


def test_no_missing_values():
    df = pd.DataFrame({
        "Product": ["Laptop", "Mouse"],
        "Sales": [1000, 500]
    })

    result = analyze_missing_values(df)

    assert result["success"] is True
    assert result["data"]["missing_count"].sum() == 0
    assert result["data"]["missing_percentage"].sum() == 0


def test_invalid_input():
    result = analyze_missing_values([1, 2, 3])

    assert result["success"] is False
    assert result["data"] is None
    assert result["error"] == "Input must be a pandas DataFrame."


def test_empty_dataframe():
    df = pd.DataFrame(columns=["Product", "Sales", "Quantity"])

    result = analyze_missing_values(df)

    assert result["success"] is True
    assert result["data"]["missing_count"].sum() == 0
    assert result["data"]["missing_percentage"].sum() == 0


def test_missing_percentage_calculation():
    df = pd.DataFrame({
        "Product": ["Laptop", None, "Mouse", "Keyboard"],
        "Sales": [1000, 2000, None, 4000]
    })

    result = analyze_missing_values(df)

    assert result["data"]["missing_percentage"]["Product"] == 25.0
    assert result["data"]["missing_percentage"]["Sales"] == 25.0