
import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="InsightMate AI",
    page_icon="📊",
    layout="wide"
)

# Application title
st.title("📊 InsightMate AI")
st.subheader("AI-Powered Automated Data Analysis & Report Generator")

st.write(
    "Upload your CSV or Excel dataset to explore "
    "data quality, KPIs, and interactive visualizations."
)

# File uploader
uploaded_file = st.file_uploader(
    "Upload your dataset",
    type=["csv", "xlsx"]
)

# Read uploaded dataset
if uploaded_file is not None:

    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.success("Dataset uploaded successfully!")

    # Dataset preview
    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    # Dataset information
    rows, columns = df.shape

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Rows", rows)
    col2.metric("Total Columns", columns)
    col3.metric("Duplicate Rows", df.duplicated().sum())

    # Missing values
    st.subheader("Missing Values")
    missing_values = df.isnull().sum()

    missing_df = pd.DataFrame({
        "Column": missing_values.index,
        "Missing Values": missing_values.values
    })

    st.dataframe(missing_df)

else:
    st.info("Please upload a CSV or Excel file to begin.")
