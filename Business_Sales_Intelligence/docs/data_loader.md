# DATAMIND Data Loader

## 1. Purpose

The DATAMIND Data Loader is responsible for loading business data from CSV files into the application.

It helps users import their business data without manually entering every record. The loaded data is converted into a Pandas DataFrame so that other DATAMIND modules can process, analyse, and generate useful business insights from it.

The Data Loader also handles common file-loading errors and returns a standard result structure. This makes data ingestion more reliable and helps other modules work with the loaded data consistently.

## 2. Supported File Format

The current version supports:

- CSV (Comma-Separated Values)

Support for other formats, such as Excel and JSON, can be added in future versions.

## 3. Function Description

### `load_csv(file_path)`

This function loads a CSV file using the Pandas library.

It accepts a file path, attempts to read the CSV file, and returns a dictionary containing the operation status, loaded data, and error information.

## 4. Input Parameters

| Parameter | Type | Description |
|---|---|---|
| `file_path` | String | Path of the CSV file that needs to be loaded. |

## 5. Return Structure

The function returns a dictionary with three keys:

| Key | Type | Description |
|---|---|---|
| `success` | Boolean | Indicates whether the file was loaded successfully. |
| `data` | DataFrame or None | Contains the loaded data if successful; otherwise, None. |
| `error` | String or None | Contains an error message if loading fails; otherwise, None. |

### Successful Result

When the CSV file loads successfully:

- `success` is `True`.
- `data` contains a Pandas DataFrame.
- `error` is `None`.

### Failed Result

When loading fails:

- `success` is `False`.
- `data` is `None`.
- `error` contains an appropriate error message.

## 6. Error Handling

The current implementation handles the following errors:

| Error | Returned Message |
|---|---|
| FileNotFoundError | File not found |
| EmptyDataError | CSV file is empty |
| ParserError | Invalid CSV Format |
| PermissionError | Permission error |

This prevents common file-loading problems from interrupting the application unexpectedly.

## 7. Testing

The Data Loader is tested using pytest.

The current test cases cover:

1. Loading a valid CSV file.
2. Handling a missing file.
3. Handling an empty CSV file.
4. Handling an invalid CSV format.
5. Handling a permission error.

The tests check the returned dictionary to verify that the function reports success or failure correctly and returns the expected data and error information.

Additional tests can be introduced as the Data Loader supports more file formats and features.