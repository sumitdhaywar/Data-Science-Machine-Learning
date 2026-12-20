
import json
import pandas as pd
from pathlib import Path


def load_file(file_path):
    """Load supported business data files."""

    result = {
        "success": False,
        "data": None,
        "error": None
    }

    # Validate input type
    if not isinstance(file_path, (str, Path)):
        result["error"] = "Invalid file path type"
        return result

    # Validate empty path
    if isinstance(file_path, str) and not file_path.strip():
        result["error"] = "File path cannot be empty"
        return result

    file_path = Path(file_path)

    try:
        # Check directory
        if file_path.is_dir():
            result["error"] = "Path is a directory, not a file"
            return result

        # Identify file extension
        extension = file_path.suffix.lower()

        # Select readers
        readers = {
            ".csv": pd.read_csv,
            ".xlsx": pd.read_excel
        }

        reader = readers.get(extension)

        if extension not in readers and extension != ".json":
            result["error"] = f"Unsupported file format: {extension}"
            return result

        # Check physical file size
        if file_path.stat().st_size == 0:
            result["error"] = "File is empty"
            return result

        # Load JSON
        if extension == ".json":

            with open(file_path, "r", encoding="utf-8") as file:
                json_content = file.read()

            # Check whitespace-only JSON
            if not json_content.strip():
                result["error"] = "File is empty"
                return result

            json_data = json.loads(json_content)

            if isinstance(json_data, dict):
                result["data"] = pd.json_normalize([json_data])

            elif isinstance(json_data, list):

                if not all(isinstance(item, dict) for item in json_data):
                    result["error"] = "JSON array must contain only objects"
                    return result

                result["data"] = pd.json_normalize(json_data)

            else:
                result["error"] = "Unsupported JSON structure"
                return result

        # Load CSV or Excel
        else:
            result["data"] = reader(file_path)

        # Check whether loaded data is empty
        if result["data"].empty:
            result["data"] = None
            result["error"] = "File is empty"
            return result

        result["success"] = True

    except FileNotFoundError:
        result["error"] = "File not found"

    except pd.errors.EmptyDataError:
        result["error"] = "File is empty"

    except pd.errors.ParserError:
        result["error"] = "Invalid file format or content"

    except PermissionError:
        result["error"] = "Permission error"

    except ValueError:
        result["error"] = "Invalid file format or content"

    return result
