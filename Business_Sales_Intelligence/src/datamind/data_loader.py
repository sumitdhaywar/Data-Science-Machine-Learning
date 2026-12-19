import pandas as pd


def load_csv(file_path):
    """Load a CSV file and return its DataFrame."""
    result={"success":False,"data":None,"error":None}
    try:
        result["data"] = pd.read_csv(file_path)
        result["success"]=True
    except FileNotFoundError:
        result["error"]="File not found"

    except pd.errors.EmptyDataError:
        result["error"]="CSV file is empty"

    except pd.errors.ParserError:
        result["error"]="Invalid CSV Format"

    except PermissionError:
        result["error"]="Permission error"
    return result