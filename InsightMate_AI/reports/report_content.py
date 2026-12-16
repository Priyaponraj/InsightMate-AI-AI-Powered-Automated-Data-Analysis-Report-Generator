
def prepare_report_content(
    dataset_name,
    total_rows,
    total_columns,
    kpis,
    quality_report,
    insights=None,
    ai_report=None
):
    """
    Prepare structured content for InsightMate AI PDF report.
    """

    # Dataset overview
    dataset_overview = {
        "dataset_name": dataset_name,
        "total_rows": total_rows,
        "total_columns": total_columns
    }

    # Executive summary
    executive_summary = (
        f"The dataset '{dataset_name}' contains "
        f"{total_rows:,} rows and {total_columns} columns. "
        "This report presents key performance indicators, "
        "data quality observations, and AI-powered analytical "
        "findings to support business decision-making."
    )

    # KPI information
    if not isinstance(kpis, dict):
        kpis = {}

    # Data quality information
    if quality_report is None:
        quality_report = {}

    # Automated insights
    if insights is None:
        insights = []

    if isinstance(insights, str):
        insights = [insights]

    # Gemini AI report
    if ai_report is None:
        ai_report = "AI analysis has not been generated yet."

    # Final report
    report = {
        "title": "InsightMate AI - Data Analysis Report",

        "dataset_name": dataset_name,

        "dataset_overview": dataset_overview,

        "executive_summary": executive_summary,

        "kpis": kpis,

        "data_quality": quality_report,

        "insights": insights,

        "ai_report": ai_report
    }

    return report
