import pandas as pd


def get_dataset_overview(df):
    """
    Generate a summary of a pandas DataFrame.
    """

    if not isinstance(df, pd.DataFrame):
        return {
            "success": False,
            "data": None,
            "error": "Input must be a pandas DataFrame."
        }

    columns_info = []

    for position, column_name in enumerate(df.columns):
        columns_info.append({
            "name": column_name,
            "data_type": str(df.iloc[:, position].dtype)
        })

    data = {
        "total_rows": int(df.shape[0]),
        "total_columns": int(df.shape[1]),
        "column_names": list(df.columns),
        "columns_info": columns_info,
        "missing_cells": int(df.isna().sum().sum()),
        "memory_usage_bytes": int(
            df.memory_usage(index=True, deep=True).sum()
        )
    }

    return {
        "success": True,
        "data": data,
        "error": None
    }