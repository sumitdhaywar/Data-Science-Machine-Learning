import pandas as pd


def analyze_missing_values(df):

    # Validate input
    if not isinstance(df, pd.DataFrame):
        return {
            "success": False,
            "data": None,
            "error": "Input must be a pandas DataFrame."
        }

    # Handle DataFrame with zero rows
    if len(df) == 0:
        missing_count = pd.Series(
            0, index=df.columns, dtype="int64"
        )

        missing_percentage = pd.Series(
            0.0, index=df.columns, dtype="float64"
        )

    else:
        # Calculate missing values
        missing_count = df.isnull().sum()

        # Calculate missing percentage
        missing_percentage = (missing_count / len(df)) * 100

    return {
        "success": True,
        "data": {
            "missing_count": missing_count,
            "missing_percentage": missing_percentage
        },
        "error": None
    }