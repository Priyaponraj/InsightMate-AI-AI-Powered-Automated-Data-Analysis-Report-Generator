
import streamlit as st
import pandas as pd

from modules.data_loader import load_dataset

from modules.data_cleaner import (
    get_data_quality,
    remove_duplicates,
    handle_missing_values
)

from modules.kpi_engine import calculate_kpis

# Page Configuration
st.set_page_config(
    page_title="InsightMate AI",
    page_icon="📊",
    layout="wide"
)

# Application Title
st.title("📊 InsightMate AI")
st.subheader("AI-Powered Automated Data Analysis & Report Generator")

st.write("Upload your dataset to analyze and clean your data.")


# File Upload
uploaded_file = st.file_uploader(
    "Upload CSV or Excel File",
    type=["csv", "xlsx", "xls"]
)


# Read Uploaded Dataset
if uploaded_file is not None:

    try:
        df = load_dataset(uploaded_file)

        # Store original dataset
        st.session_state["original_df"] = df.copy()

        # Use previously cleaned dataset if available
        if "cleaned_df" not in st.session_state:
            st.session_state["cleaned_df"] = df.copy()

        st.success("Dataset uploaded successfully!")

        # Dataset Preview
        st.subheader("Dataset Preview")
        st.dataframe(df.head(), use_container_width=True)

        # Dataset Information
        rows, columns = df.shape

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Rows", rows)
        col2.metric("Total Columns", columns)
        col3.metric("Duplicate Rows", df.duplicated().sum())

        # Data Quality Report
        st.subheader("Data Quality Report")

        current_df = st.session_state["cleaned_df"]

        quality_report, duplicate_count = get_data_quality(current_df)

        st.dataframe(quality_report, use_container_width=True)

        st.metric("Duplicate Rows", duplicate_count)

        # Remove Duplicates
        if st.button("Remove Duplicate Rows"):

            cleaned_df, removed_count = remove_duplicates(current_df)

            st.session_state["cleaned_df"] = cleaned_df

            st.success(f"{removed_count} duplicate rows removed!")

        # Handle Missing Values
        if st.button("Handle Missing Values"):

            cleaned_df = handle_missing_values(current_df)

            st.session_state["cleaned_df"] = cleaned_df

            st.success("Missing values handled successfully!")

        # Display Cleaned Dataset
        st.subheader("Cleaned Dataset")

        st.dataframe(
            st.session_state["cleaned_df"].head(),
            use_container_width=True
        )

        # Automatic KPI Analysis
        st.subheader("📈 Automatic Business KPIs")

        current_df = st.session_state["cleaned_df"]

        kpis = calculate_kpis(current_df)

        if kpis:

            kpi_items = list(kpis.items())

            for start in range(0, len(kpi_items), 3):

                cols = st.columns(3)

                for i, (name, value) in enumerate(
                        kpi_items[start:start + 3]
                ):
                    cols[i].metric(name, value)

        else:
            st.info("No suitable KPI columns detected.")

        # Reset Dataset
        if st.button("Reset Dataset"):

            st.session_state["cleaned_df"] = (
                st.session_state["original_df"].copy()
            )

            st.success("Dataset restored to original version.")

    except Exception as e:
        st.error(f"Error: {e}")

else:
    st.info("Please upload a CSV or Excel file to begin.")
