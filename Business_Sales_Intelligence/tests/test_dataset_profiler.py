
import pandas as pd

from datamind.data_analyzer.dataset_profiler import profile_dataset
def test_profile_normal_dataframe():
    df = pd.DataFrame({
        "Product": ["Laptop", "Mouse", "Keyboard"],
        "Quantity": [10, 20, 15],
        "Price": [50000, None, 1500]
    })

    result = profile_dataset(df)

    assert result["success"] is True
    assert result["error"] is None
    assert result["data"]["column_data_types"]["Product"] == "str"
    assert result["data"]["missing_count"]["Price"] == 1
    assert round(result["data"]["missing_percentage"]["Price"], 2) == 33.33
    assert result["data"]["unique_count"]["Product"] == 3
    assert result["data"]["sample_values"]["Product"] == [
        "Laptop", "Mouse", "Keyboard"
    ]


def test_profile_empty_dataframe():
    df = pd.DataFrame({
        "Product": pd.Series(dtype="str"),
        "Quantity": pd.Series(dtype="int64")
    })

    result = profile_dataset(df)

    assert result["success"] is True
    assert result["error"] is None
    assert result["data"]["missing_count"]["Product"] == 0
    assert result["data"]["missing_percentage"]["Product"] == 0.0
    assert result["data"]["unique_count"]["Product"] == 0
    assert result["data"]["sample_values"]["Product"] == []


def test_profile_invalid_input():
    result = profile_dataset([1, 2, 3])

    assert result["success"] is False
    assert result["data"] is None
    assert result["error"] == "Given data is not a DataFrame"


def test_profile_no_missing_values():
    df = pd.DataFrame({
        "Product": ["Laptop", "Mouse"],
        "Quantity": [10, 20]
    })

    result = profile_dataset(df)

    assert result["success"] is True
    assert result["data"]["missing_count"]["Product"] == 0
    assert result["data"]["missing_percentage"]["Product"] == 0.0


def test_profile_sample_values_limit():
    df = pd.DataFrame({
        "Product": ["Laptop", "Mouse", "Keyboard", "Monitor", "Webcam"]
    })

    result = profile_dataset(df)

    assert result["success"] is True
    assert len(result["data"]["sample_values"]["Product"]) == 3
    assert result["data"]["sample_values"]["Product"] == [
        "Laptop", "Mouse", "Keyboard"
    ]
