
import pandas as pd
import plotly.express as px


# ==========================================
# 1. IDENTIFY DATASET COLUMNS
# ==========================================

def get_column_types(df):

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_columns = df.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()

    date_columns = []

    for column in df.columns:

        if pd.api.types.is_datetime64_any_dtype(df[column]):
            date_columns.append(column)

        elif any(
            word in column.lower()
            for word in ["date", "time"]
        ):
            date_columns.append(column)

    return numeric_columns, categorical_columns, date_columns


# ==========================================
# 2. BAR CHART
# ==========================================

def create_bar_chart(df, category_column, value_column):

    chart_data = (
        df.groupby(category_column, dropna=False)[value_column]
        .sum()
        .reset_index()
        .sort_values(value_column, ascending=False)
        .head(15)
    )

    fig = px.bar(
        chart_data,
        x=category_column,
        y=value_column,
        title=f"{value_column} by {category_column}",
        text_auto=".2s"
    )

    fig.update_layout(
        xaxis_title=category_column,
        yaxis_title=value_column,
        template="plotly_white"
    )

    return fig


# ==========================================
# 3. LINE CHART
# ==========================================

def create_line_chart(df, date_column, value_column):

    chart_data = df[[date_column, value_column]].copy()

    chart_data[date_column] = pd.to_datetime(
        chart_data[date_column],
        errors="coerce"
    )

    chart_data = chart_data.dropna()

    chart_data = (
        chart_data.groupby(date_column)[value_column]
        .sum()
        .reset_index()
        .sort_values(date_column)
    )

    fig = px.line(
        chart_data,
        x=date_column,
        y=value_column,
        title=f"{value_column} Trend Over Time",
        markers=True
    )

    fig.update_layout(
        xaxis_title=date_column,
        yaxis_title=value_column,
        template="plotly_white"
    )

    return fig


# ==========================================
# 4. PIE CHART
# ==========================================

def create_pie_chart(df, category_column):

    chart_data = (
        df[category_column]
        .fillna("Missing")
        .value_counts()
        .head(10)
        .reset_index()
    )

    chart_data.columns = [category_column, "Count"]

    fig = px.pie(
        chart_data,
        names=category_column,
        values="Count",
        title=f"Distribution of {category_column}",
        hole=0.4
    )

    fig.update_layout(
        template="plotly_white"
    )

    return fig


# ==========================================
# 5. HISTOGRAM
# ==========================================

def create_histogram(df, numeric_column):

    fig = px.histogram(
        df,
        x=numeric_column,
        title=f"Distribution of {numeric_column}",
        nbins=30
    )

    fig.update_layout(
        xaxis_title=numeric_column,
        yaxis_title="Frequency",
        template="plotly_white"
    )

    return fig


# ==========================================
# 6. CORRELATION HEATMAP
# ==========================================

def create_correlation_heatmap(df):

    numeric_df = df.select_dtypes(
        include="number"
    )

    if numeric_df.shape[1] < 2:
        return None

    correlation = numeric_df.corr()

    fig = px.imshow(
        correlation,
        text_auto=".2f",
        color_continuous_scale="RdBu_r",
        zmin=-1,
        zmax=1,
        title="Correlation Heatmap"
    )

    fig.update_layout(
        template="plotly_white"
    )

    return fig


# ==========================================
# 7. GENERATE AUTOMATIC VISUALIZATIONS
# ==========================================

def generate_visualizations(df):

    charts = {}

    numeric_columns, categorical_columns, date_columns = (
        get_column_types(df)
    )

    # Bar chart
    if categorical_columns and numeric_columns:

        charts["Bar Chart"] = create_bar_chart(
            df,
            categorical_columns[0],
            numeric_columns[0]
        )

    # Line chart
    if date_columns and numeric_columns:

        charts["Line Chart"] = create_line_chart(
            df,
            date_columns[0],
            numeric_columns[0]
        )

    # Pie chart
    if categorical_columns:

        charts["Pie Chart"] = create_pie_chart(
            df,
            categorical_columns[0]
        )

    # Histogram
    if numeric_columns:

        charts["Histogram"] = create_histogram(
            df,
            numeric_columns[0]
        )

    # Correlation heatmap
    if len(numeric_columns) >= 2:

        heatmap = create_correlation_heatmap(df)

        if heatmap is not None:
            charts["Correlation Heatmap"] = heatmap

    return charts
