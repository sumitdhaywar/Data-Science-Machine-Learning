import pandas as pd
from datamind.data_loader import load_file
from unittest.mock import patch

# CSV
def test_load_csv():
    
    df = load_file(
        "data/datamind_business_sales_day10.csv"
    )

    assert isinstance(df["data"], pd.DataFrame)
    assert df["success"]==True
def test_load_csv_file_not_found():
    result = load_file(
            "data/datamind_business_salesday10.csv"
        )
    assert result["success"]==False
    assert result["data"] is None
    assert result["error"] == "File not found"   
def test_empty_csv_file():
    result = load_file("data/empty_test.csv")

    assert result["success"] == False
    assert result["data"] is None
    assert result["error"] == "File is empty"


def test_invalid_csv_file():
    result = load_file("data/invalid_test.csv")

    assert result["success"] == False
    assert result["data"] is None
    assert result["error"] == "Invalid file format or content"
def test_permission_error():
    with patch(
        "datamind.data_loader.pd.read_csv"
    ) as mock_read:

        mock_read.side_effect = PermissionError

        result = load_file(
            "data/datamind_business_sales_day10.csv"
        )

    assert result["success"] is False
    assert result["data"] is None
    assert result["error"] == "Permission error"
def test_load_csv_invalid_input_type():
    result =load_file(123)
    assert result["success"]==False
    assert result["data"] is None
    assert result["error"]=="Invalid file path type"
def test_load_csv_empty_path():
    result =load_file("")
    assert result["success"]==False
    assert result["data"] is None
    assert result["error"]=="File path cannot be empty"
def test_load_csv_whitespace_path():
    result = load_file("   ")

    assert result["success"] is False
    assert result["data"] is None
    assert result["error"] == "File path cannot be empty"
def test_load_csv_with_pathlib_path():
    from pathlib import Path

    file_path = Path("data/datamind_business_sales_day10.csv")
    result = load_file(file_path)

    assert result["success"] is True
    assert result["data"] is not None
    assert result["error"] is None
# excel
def test_load_excel(tmp_path):
    file_path = tmp_path / "sales.xlsx"

    test_data = pd.DataFrame({
        "Product": ["Laptop", "Phone"],
        "Sales": [50000, 20000]
    })

    test_data.to_excel(file_path, index=False)

    result = load_file(file_path)

    assert result["success"] is True
    assert isinstance(result["data"], pd.DataFrame)
    assert result["error"] is None
    assert len(result["data"]) == 2
def test_invalid_excel_file(tmp_path):
    file_path = tmp_path / "invalid.xlsx"

    file_path.write_text("This is not a valid Excel file")

    result = load_file(file_path)

    assert result["success"] == False
    assert result["data"] is None
    assert result["error"] is not None
def test_excel_file_not_found():
    result = load_file("data/missing_sales.xlsx")

    assert result["success"] == False
    assert result["data"] is None
    assert result["error"] == "File not found"
def test_excel_permission_error():
    with patch(
        "datamind.data_loader.Path.stat"
    ) as mock_stat:
        mock_stat.return_value.st_size = 100

        with patch(
            "datamind.data_loader.pd.read_excel"
        ) as mock_read:

            mock_read.side_effect = PermissionError

            result = load_file(
                "data/datamind_business_sales_day10.xlsx"
            )

    assert result["success"] == False
    assert result["data"] is None
    assert result["error"] == "Permission error"
    assert result["error"] == "Permission error"
def test_empty_excel_file(tmp_path):
    file_path = tmp_path / "empty.xlsx"

    empty_data = pd.DataFrame()
    empty_data.to_excel(file_path, index=False)

    result = load_file(file_path)

    assert result["success"] == False
    assert result["data"] is None
    assert result["error"] == "File is empty"
# json
def test_load_json(tmp_path):
    file_path = tmp_path / "sales.json"

    test_data = pd.DataFrame({
        "Product": ["Laptop", "Phone"],
        "Sales": [50000, 20000]
    })

    test_data.to_json(file_path, orient="records")

    result = load_file(file_path)

    assert result["success"] == True
    assert isinstance(result["data"], pd.DataFrame)
    assert result["error"] is None
    assert len(result["data"]) == 2
def test_json_file_not_found():
    result = load_file("data/missing_sales.json")

    assert result["success"] == False
    assert result["data"] is None
    assert result["error"] == "File not found"
def test_invalid_json_file(tmp_path):
    file_path = tmp_path / "invalid.json"

    file_path.write_text(
        '{"Product": "Laptop", invalid}'
    )

    result = load_file(file_path)

    assert result["success"] == False
    assert result["data"] is None
    assert result["error"] is not None
def test_empty_json_file(tmp_path):
    file_path = tmp_path / "empty.json"
    file_path.write_text("")

    result = load_file(file_path)

    assert result["success"] == False
    assert result["data"] is None
    assert result["error"] == "File is empty"
def test_directory_path(tmp_path):
    directory = tmp_path / "business_data"
    directory.mkdir()

    result = load_file(directory)

    assert result["success"] == False
    assert result["data"] is None
    assert result["error"] == "Path is a directory, not a file"
def test_single_json_record(tmp_path):
    file_path = tmp_path / "single_record.json"

    file_path.write_text(
        '{"Product": "Laptop", "Sales": 50000}'
    )

    result = load_file(file_path)
    print(result)
    assert result["success"] == True
    assert isinstance(result["data"], pd.DataFrame)
    assert len(result["data"]) == 1
    assert result["data"].iloc[0]["Product"] == "Laptop"

def test_json_array_with_numbers(tmp_path):
    file_path = tmp_path / "numbers.json"
    file_path.write_text("[100, 200, 300]", encoding="utf-8")

    result = load_file(file_path)

    assert result["success"] is False
    assert result["data"] is None
    assert result["error"] == "JSON array must contain only objects"


def test_json_array_with_mixed_values(tmp_path):
    file_path = tmp_path / "mixed.json"
    file_path.write_text(
        '[{"Product": "Laptop"}, 100]',
        encoding="utf-8"
    )

    result = load_file(file_path)

    assert result["success"] is False
    assert result["data"] is None
    assert result["error"] == "JSON array must contain only objects"


def test_empty_json_array(tmp_path):
    file_path = tmp_path / "empty.json"
    file_path.write_text("[]", encoding="utf-8")

    result = load_file(file_path)

    assert result["success"] is False
    assert result["data"] is None
    assert result["error"] == "File is empty"

def test_whitespace_only_json(tmp_path):
    file_path = tmp_path / "whitespace.json"

    file_path.write_text("   \n  \t  ", encoding="utf-8")

    result = load_file(file_path)

    assert result["success"] is False
    assert result["data"] is None
    assert result["error"] == "File is empty"
def test_nested_json(tmp_path):
    file_path = tmp_path / "nested.json"

    file_path.write_text(
        """
        {
            "order_id": 101,
            "customer": {
                "name": "Rahul",
                "city": "Mumbai"
            },
            "sales": {
                "amount": 2500
            }
        }
        """,
        encoding="utf-8"
    )

    result = load_file(file_path)

    assert result["success"] is True
    assert result["error"] is None
    assert result["data"].iloc[0]["order_id"] == 101
    assert result["data"].iloc[0]["customer.name"] == "Rahul"
    assert result["data"].iloc[0]["customer.city"] == "Mumbai"
    assert result["data"].iloc[0]["sales.amount"] == 2500
def test_json_scalar_value(tmp_path):
    file_path = tmp_path / "scalar.json"
    file_path.write_text("42", encoding="utf-8")

    result = load_file(file_path)

    assert result["success"] is False
    assert result["data"] is None
    assert result["error"] == "Unsupported JSON structure"
def test_whitespace_only_csv(tmp_path):
    file_path = tmp_path / "whitespace.csv"
    file_path.write_text("   \n   \n", encoding="utf-8")

    result = load_file(file_path)

    assert result["success"] is False
    assert result["data"] is None
    assert result["error"] == "File is empty"