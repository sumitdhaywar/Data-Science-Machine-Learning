
import pandas as pd


def profile_dataset(df):
    """
    Profile every column in a Pandas DataFrame.

    Args:
        df (pd.DataFrame): Dataset to profile.

    Returns:
        dict: Profiling results or an error message.
    """

    # Step 1: Validate input
    if not isinstance(df, pd.DataFrame):
        return {
            "success": False,
            "data": None,
            "error": "Given data is not a DataFrame"
        }

    # Step 2: Initialize profiling dictionaries
    column_data_types = {}
    missing_count = {}
    missing_percentage = {}
    unique_count = {}
    sample_values = {}

    # Step 3: Profile every column
    for column in df.columns:

        # Detect data type
        column_data_types[column] = str(df[column].dtype)

        # Calculate missing values
        missing_count[column] = int(df[column].isnull().sum())

        # Calculate missing percentage
        if len(df) == 0:
            missing_percentage[column] = 0.0
        else:
            missing_percentage[column] = (
                missing_count[column] / len(df)
            ) * 100

        # Count unique values
        unique_count[column] = int(df[column].nunique())

        # Get first three sample values
        sample_values[column] = df[column].head(3).tolist()

    # Step 4: Return profiling results
    return {
        "success": True,
        "data": {
            "column_data_types": column_data_types,
            "missing_count": missing_count,
            "missing_percentage": missing_percentage,
            "unique_count": unique_count,
            "sample_values": sample_values
        },
        "error": None
    }
