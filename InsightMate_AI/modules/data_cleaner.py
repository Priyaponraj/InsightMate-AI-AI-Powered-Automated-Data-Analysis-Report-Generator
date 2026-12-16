
import pandas as pd


def get_data_quality(df):
    """
    Check missing values and duplicate records.
    """

    quality_report = pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str).values,
        "Missing Values": df.isnull().sum().values,
        "Missing Percentage": (
            df.isnull().mean().values * 100
        ).round(2)
    })

    duplicate_count = df.duplicated().sum()

    return quality_report, duplicate_count


def remove_duplicates(df):
    """
    Remove duplicate rows from the dataset.
    """

    cleaned_df = df.drop_duplicates().copy()

    removed_count = len(df) - len(cleaned_df)

    return cleaned_df, removed_count


def handle_missing_values(df):
    """
    Fill missing numerical values with median
    and categorical values with mode.
    """

    cleaned_df = df.copy()

    for column in cleaned_df.columns:

        if cleaned_df[column].isnull().sum() > 0:

            if pd.api.types.is_numeric_dtype(cleaned_df[column]):

                median_value = cleaned_df[column].median()
                cleaned_df[column] = cleaned_df[column].fillna(
                    median_value
                )

            else:

                mode_value = cleaned_df[column].mode()

                if not mode_value.empty:
                    cleaned_df[column] = cleaned_df[column].fillna(
                        mode_value[0]
                    )

    return cleaned_df
