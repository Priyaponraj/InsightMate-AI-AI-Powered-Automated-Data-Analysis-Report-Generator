
import streamlit as st
import pandas as pd
import os
import plotly.io as pio

from modules.data_loader import load_dataset

from modules.data_cleaner import (
    get_data_quality,
    remove_duplicates,
    handle_missing_values
)

from modules.kpi_engine import calculate_kpis

from modules.visualization import generate_visualizations

from modules.insight_generator import prepare_analysis_findings


from modules.insight_generator import prepare_analysis_findings

from llm.gemini_client import explain_analysis_findings

from llm.chatbot import answer_data_question
from modules.insight_generator import prepare_analysis_findings


from reports.report_content import prepare_report_content
from reports.pdf_generator import generate_pdf_report
from reports.chart_exporter import export_chart

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="InsightMate AI",
    page_icon="📊",
    layout="wide"
)


# ==========================================
# 2. APPLICATION TITLE
# ==========================================

st.title("📊 InsightMate AI")

st.subheader(
    "AI-Powered Automated Data Analysis & Report Generator"
)

st.write(
    "Upload your CSV or Excel dataset to analyze, "
    "clean and explore your data."
)


# ==========================================
# 3. FILE UPLOADER
# ==========================================

uploaded_file = st.file_uploader(
    "Upload CSV or Excel File",
    type=["csv", "xlsx", "xls"]
)


# ==========================================
# 4. READ UPLOADED DATASET
# ==========================================

if uploaded_file is not None:

    try:

        # Load dataset
        df = load_dataset(uploaded_file)

        # Check whether a new file has been uploaded
        file_id = (
            uploaded_file.name,
            uploaded_file.size
        )

        if st.session_state.get("file_id") != file_id:

            # Store original dataset
            st.session_state["original_df"] = df.copy()

            # Store working dataset
            st.session_state["cleaned_df"] = df.copy()

            # Store uploaded file information
            st.session_state["file_id"] = file_id

        st.success("Dataset uploaded successfully!")


        # ==========================================
        # 5. DATASET PREVIEW
        # ==========================================

        st.subheader("📋 Dataset Preview")

        current_df = st.session_state["cleaned_df"]

        st.dataframe(
            current_df.head(),
            use_container_width=True
        )


        # ==========================================
        # 6. DATASET INFORMATION
        # ==========================================

        st.subheader("📊 Dataset Overview")

        rows, columns = current_df.shape

        duplicate_count = current_df.duplicated().sum()

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Rows",
            rows
        )

        col2.metric(
            "Total Columns",
            columns
        )

        col3.metric(
            "Duplicate Rows",
            duplicate_count
        )


        # ==========================================
        # 7. DATA QUALITY REPORT
        # ==========================================

        st.subheader("🔍 Data Quality Report")

        quality_report, duplicate_count = get_data_quality(
            current_df
        )

        st.dataframe(
            quality_report,
            use_container_width=True
        )

        col1, col2 = st.columns(2)

        col1.metric(
            "Duplicate Records",
            duplicate_count
        )

        col2.metric(
            "Total Missing Values",
            current_df.isnull().sum().sum()
        )


        # ==========================================
        # 8. DATA CLEANING
        # ==========================================

        st.subheader("🧹 Data Cleaning")

        col1, col2 = st.columns(2)

        # Remove duplicates
        with col1:

            if st.button(
                "Remove Duplicate Rows",
                use_container_width=True
            ):

                cleaned_df, removed_count = remove_duplicates(
                    st.session_state["cleaned_df"]
                )

                st.session_state["cleaned_df"] = cleaned_df

                st.success(
                    f"{removed_count} duplicate rows removed!"
                )

                st.rerun()


        # Handle missing values
        with col2:

            if st.button(
                "Handle Missing Values",
                use_container_width=True
            ):

                cleaned_df = handle_missing_values(
                    st.session_state["cleaned_df"]
                )

                st.session_state["cleaned_df"] = cleaned_df

                st.success(
                    "Missing values handled successfully!"
                )

                st.rerun()


        # ==========================================
        # 9. CLEANED DATASET
        # ==========================================

        st.subheader("✨ Cleaned Dataset")

        current_df = st.session_state["cleaned_df"]

        st.dataframe(
            current_df.head(),
            use_container_width=True
        )

        st.write(
            f"Cleaned Dataset Shape: {current_df.shape[0]} rows "
            f"and {current_df.shape[1]} columns"
        )


        # ==========================================
        # 10. AUTOMATIC KPI ANALYSIS
        # ==========================================

        st.subheader("📈 Automatic Business KPIs")

        kpis = calculate_kpis(current_df)

        if kpis:

            kpi_items = list(kpis.items())

            # Display three KPI cards per row
            for start in range(0, len(kpi_items), 3):

                cols = st.columns(3)

                for i, (name, value) in enumerate(
                    kpi_items[start:start + 3]
                ):

                    cols[i].metric(
                        label=name,
                        value=value
                    )

        else:

            st.info(
                "No suitable KPI columns detected in this dataset."
            )

        # ==========================================
        # AUTOMATIC DATA VISUALIZATION
        # ==========================================

        st.subheader("📊 Interactive Data Visualizations")

        current_df = st.session_state["cleaned_df"]

        charts = generate_visualizations(current_df)

        if charts:

            for chart_name, fig in charts.items():
                st.markdown(f"### {chart_name}")

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

        else:

            st.info(
                "Not enough suitable columns to generate charts."
            )

        # ==========================================
        # AUTOMATED ANALYSIS FINDINGS
        # ==========================================

        st.subheader("💡 Automated Analysis Findings")

        current_df = st.session_state["cleaned_df"]

        findings = prepare_analysis_findings(current_df)

        if "error" in findings:

            st.warning(findings["error"])

        else:

            st.write("Analysis findings prepared successfully!")

            with st.expander("View Dataset Summary"):

                st.json(findings["dataset_summary"])

            with st.expander("View Numerical Insights"):

                st.json(findings["numeric_insights"])

            with st.expander("View Categorical Insights"):

                st.json(findings["categorical_insights"])

            with st.expander("View Time-Based Insights"):

                st.json(findings["time_insights"])

            with st.expander("View Correlation Insights"):

                st.json(findings["correlation_insights"])

            with st.expander("View Data Quality Insights"):

                st.json(findings["data_quality"])

        # ==========================================
        #  AI-POWERED DATA ANALYSIS
        # ==========================================

        st.subheader("🤖 AI Data Analyst")

        if st.button("Generate AI Analysis"):
            with st.spinner("Gemini is analyzing your dataset..."):
                current_df = st.session_state["cleaned_df"]

                # Prepare Python-generated findings
                findings = prepare_analysis_findings(current_df)

                # Generate AI explanation
                ai_report = explain_analysis_findings(findings)

                st.session_state["ai_report"] = ai_report

        # Display AI report
        if "ai_report" in st.session_state:
            st.markdown("### 💡 AI Analysis Report")

            st.markdown(st.session_state["ai_report"])

        # --------------------------------
        # PDF REPORT GENERATION
        # --------------------------------

        # ==========================================
        # PDF REPORT GENERATION
        # ==========================================

        st.divider()

        st.header("📄 Download Analysis Report")

        if st.button("Generate PDF Report"):

            try:

                with st.spinner("Generating your PDF report..."):

                    # Get current cleaned dataset
                    current_df = st.session_state["cleaned_df"]

                    # Prepare analysis findings
                    findings = prepare_analysis_findings(current_df)

                    # Get AI report if available
                    ai_report = st.session_state.get(
                        "ai_report",
                        "AI analysis has not been generated yet."
                    )

                    # Convert quality DataFrame into dictionary
                    quality_dict = quality_report.to_dict(
                        orient="records"
                    ) if isinstance(quality_report, pd.DataFrame) else quality_report

                    # Export charts
                    chart_paths = []

                    for chart_name, fig in charts.items():
                        # Plotly figure to PNG
                        import plotly.io as pio

                        chart_path = f"reports/charts/{chart_name}.png"

                        os.makedirs("reports/charts", exist_ok=True)

                        pio.write_image(
                            fig,
                            chart_path,
                            width=1200,
                            height=700,
                            scale=2
                        )

                        chart_paths.append(chart_path)

                    # Prepare PDF content
                    report = prepare_report_content(

                        dataset_name=uploaded_file.name,

                        total_rows=current_df.shape[0],

                        total_columns=current_df.shape[1],

                        kpis=kpis,

                        quality_report=quality_dict,

                        insights=[
                            str(ai_report)
                        ]

                    )

                    # Generate PDF
                    pdf_path = generate_pdf_report(
                        report=report,
                        chart_paths=chart_paths
                    )

                # Read generated PDF
                with open(pdf_path, "rb") as pdf_file:

                    pdf_bytes = pdf_file.read()

                st.success("PDF report generated successfully!")

                # Download PDF
                st.download_button(
                    label="⬇️ Download PDF Report",
                    data=pdf_bytes,
                    file_name="InsightMate_AI_Report.pdf",
                    mime="application/pdf"
                )

            except Exception as e:

                st.error(f"PDF generation failed: {str(e)}")

        # ==========================================
        # AI CHATBOT
        # ==========================================

        st.divider()

        st.header("💬 InsightMate AI Chatbot")

        st.write(
            "Ask questions about your uploaded dataset "
            "and get AI-powered explanations."
        )

        if "chat_history" not in st.session_state:
            st.session_state["chat_history"] = []

        if "cleaned_df" in st.session_state:

            # Display previous chat messages
            for message in st.session_state["chat_history"]:
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])

            # User enters a question
            user_question = st.chat_input(
                "Ask something about your dataset..."
            )

            if user_question:
                # Display user question
                st.session_state["chat_history"].append({
                    "role": "user",
                    "content": user_question
                })

                with st.chat_message("user"):
                    st.markdown(user_question)

                # Generate AI answer
                with st.chat_message("assistant"):
                    with st.spinner("InsightMate AI is thinking..."):
                        findings = prepare_analysis_findings(
                            st.session_state["cleaned_df"]
                        )

                        ai_answer = answer_data_question(
                            user_question,
                            findings
                        )

                        st.markdown(ai_answer)

                # Save AI response
                st.session_state["chat_history"].append({
                    "role": "assistant",
                    "content": ai_answer
                })

        else:
            st.info("Please upload a dataset to start chatting.")

        # ==========================================
        # 11. RESET DATASET
        # ==========================================

        st.divider()

        if st.button(
            "🔄 Reset Dataset",
            use_container_width=True
        ):

            st.session_state["cleaned_df"] = (
                st.session_state["original_df"].copy()
            )

            st.success(
                "Dataset restored to its original version!"
            )

            st.rerun()


    except Exception as e:

        st.error(
            f"Something went wrong: {e}"
        )




# ==========================================
# 12. NO FILE UPLOADED
# ==========================================

else:

    st.info(
        "Please upload a CSV or Excel file to begin your analysis."
    )

