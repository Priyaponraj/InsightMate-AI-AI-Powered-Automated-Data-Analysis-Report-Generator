
import pandas as pd


# ==========================================
# 1. HELPER FUNCTION
# ==========================================

def safe_value(value):
    """
    Convert Pandas and NumPy values
    into standard Python values.
    """

    if pd.isna(value):
        return None

    if hasattr(value, "item"):
        return value.item()

    return value


# ==========================================
# 2. DATASET SUMMARY
# ==========================================

def get_dataset_summary(df):

    return {
        "total_rows": int(df.shape[0]),
        "total_columns": int(df.shape[1]),
        "column_names": df.columns.tolist(),
        "duplicate_rows": int(df.duplicated().sum()),
        "total_missing_values": int(df.isnull().sum().sum())
    }


# ==========================================
# 3. NUMERICAL ANALYSIS
# ==========================================

def get_numeric_insights(df):

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    insights = {}

    for column in numeric_columns:

        series = df[column].dropna()

        if series.empty:
            continue

        insights[column] = {
            "total": safe_value(round(series.sum(), 2)),
            "average": safe_value(round(series.mean(), 2)),
            "minimum": safe_value(series.min()),
            "maximum": safe_value(series.max()),
            "median": safe_value(round(series.median(), 2))
        }

    return insights


# ==========================================
# 4. CATEGORICAL ANALYSIS
# ==========================================

def get_categorical_insights(df):

    categorical_columns = df.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()

    insights = {}

    for column in categorical_columns:

        series = df[column].dropna()

        if series.empty:
            continue

        top_values = series.value_counts().head(5)

        insights[column] = {
            "unique_values": int(series.nunique()),

            "top_values": {
                str(key): int(value)
                for key, value in top_values.items()
            }
        }

    return insights


# ==========================================
# 5. DATA QUALITY ANALYSIS
# ==========================================

def get_quality_insights(df):

    quality = {}

    for column in df.columns:

        missing_count = int(df[column].isnull().sum())

        missing_percentage = (
            df[column].isnull().mean() * 100
        )

        quality[column] = {
            "missing_values": missing_count,
            "missing_percentage": round(
                missing_percentage, 2
            )
        }

    return quality


# ==========================================
# 6. TIME-BASED ANALYSIS
# ==========================================

def get_time_insights(df):

    insights = {}

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    for column in df.columns:

        if not any(
            word in column.lower()
            for word in ["date", "time"]
        ):
            continue

        dates = pd.to_datetime(
            df[column],
            errors="coerce"
        )

        valid_dates = dates.notna()

        if not valid_dates.any():
            continue

        insights[column] = {
            "start_date": str(dates[valid_dates].min().date()),
            "end_date": str(dates[valid_dates].max().date())
        }

        # Calculate monthly trends for numerical columns
        if numeric_columns:

            temp_df = pd.DataFrame({
                "date": dates,
                "value": df[numeric_columns[0]]
            }).dropna()

            if not temp_df.empty:

                monthly_data = (
                    temp_df.set_index("date")
                    .resample("ME")["value"]
                    .sum()
                )

                insights[column]["monthly_trend"] = {
                    str(date.date()): round(float(value), 2)
                    for date, value in monthly_data.items()
                }

                insights[column]["trend_metric"] = (
                    numeric_columns[0]
                )

    return insights


# ==========================================
# 7. CORRELATION ANALYSIS
# ==========================================

def get_correlation_insights(df):

    numeric_df = df.select_dtypes(
        include="number"
    )

    if numeric_df.shape[1] < 2:
        return {}

    correlation_matrix = numeric_df.corr()

    correlations = {}

    columns = correlation_matrix.columns.tolist()

    for i in range(len(columns)):

        for j in range(i + 1, len(columns)):

            col1 = columns[i]
            col2 = columns[j]

            correlation_value = correlation_matrix.loc[
                col1, col2
            ]

            if pd.notna(correlation_value):

                correlations[f"{col1} vs {col2}"] = round(
                    float(correlation_value), 2
                )

    return correlations


# ==========================================
# 8. PREPARE ALL ANALYSIS FINDINGS
# ==========================================

def prepare_analysis_findings(df):

    if df.empty:
        return {
            "error": "The uploaded dataset is empty."
        }

    findings = {

        "dataset_summary": get_dataset_summary(df),

        "data_quality": get_quality_insights(df),

        "numeric_insights": get_numeric_insights(df),

        "categorical_insights": get_categorical_insights(df),

        "time_insights": get_time_insights(df),

        "correlation_insights": get_correlation_insights(df)

    }

    return findings
