
import pandas as pd


def calculate_kpis(df):
    """
    Automatically identify business columns
    and calculate important KPIs.
    """

    kpis = {}

    # Identify numeric columns
    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    # Identify categorical columns
    categorical_columns = df.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()

    # Identify date columns
    date_columns = []

    for column in df.columns:

        if pd.api.types.is_datetime64_any_dtype(df[column]):
            date_columns.append(column)

        elif any(word in column.lower() for word in ["date", "time"]):
            date_columns.append(column)

    # Total records
    kpis["Total Records"] = len(df)

    # Total columns
    kpis["Total Columns"] = len(df.columns)

    # Numeric KPIs
    for column in numeric_columns:

        column_name = column.lower()

        if any(word in column_name for word in ["revenue", "sales", "amount"]):
            kpis[f"Total {column}"] = round(df[column].sum(), 2)

        elif "profit" in column_name:
            kpis[f"Total {column}"] = round(df[column].sum(), 2)

        elif any(word in column_name for word in ["quantity", "units"]):
            kpis[f"Total {column}"] = round(df[column].sum(), 2)

        elif any(word in column_name for word in ["discount", "roi", "rate", "percentage"]):
            kpis[f"Average {column}"] = round(df[column].mean(), 2)

    # Categorical KPIs
    for column in categorical_columns:

        if any(word in column.lower() for word in ["customer", "user", "product", "order", "id"]):
            kpis[f"Unique {column}"] = df[column].nunique()

    # Date range
    for column in date_columns:

        dates = pd.to_datetime(df[column], errors="coerce").dropna()

        if not dates.empty:

            kpis[f"{column} Start Date"] = str(dates.min().date())
            kpis[f"{column} End Date"] = str(dates.max().date())

    return kpis
