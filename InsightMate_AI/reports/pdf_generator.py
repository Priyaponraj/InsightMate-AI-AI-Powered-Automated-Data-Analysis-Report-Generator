
import os
import re

from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import (
    getSampleStyleSheet,
    ParagraphStyle
)
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image,
    PageBreak,
    HRFlowable
)


# ==========================================
# 1. CREATE PDF STYLES
# ==========================================

def get_pdf_styles():

    styles = getSampleStyleSheet()

    styles.add(
        ParagraphStyle(
            name="ReportTitle",
            parent=styles["Title"],
            fontSize=21,
            leading=27,
            textColor=colors.HexColor("#1E3A5F"),
            alignment=TA_CENTER,
            spaceAfter=20
        )
    )

    styles.add(
        ParagraphStyle(
            name="SectionHeading",
            parent=styles["Heading2"],
            fontSize=14,
            leading=19,
            textColor=colors.HexColor("#2563EB"),
            spaceBefore=14,
            spaceAfter=9
        )
    )

    styles.add(
        ParagraphStyle(
            name="AIHeading",
            parent=styles["Heading3"],
            fontSize=11,
            leading=15,
            textColor=colors.HexColor("#1E3A5F"),
            spaceBefore=10,
            spaceAfter=6
        )
    )

    styles.add(
        ParagraphStyle(
            name="ReportBody",
            parent=styles["BodyText"],
            fontSize=9,
            leading=14,
            spaceAfter=7
        )
    )

    styles.add(
        ParagraphStyle(
            name="ReportBullet",
            parent=styles["BodyText"],
            fontSize=9,
            leading=13,
            leftIndent=15,
            firstLineIndent=-8,
            spaceAfter=5
        )
    )

    return styles


# ==========================================
# 2. CONVERT INLINE MARKDOWN
# ==========================================

def format_inline_markdown(text):

    text = escape(str(text))

    # Bold text: **text**
    text = re.sub(
        r"\*\*(.+?)\*\*",
        r"<b>\1</b>",
        text
    )

    # Bold text: __text__
    text = re.sub(
        r"__(.+?)__",
        r"<b>\1</b>",
        text
    )

    # Italic text: *text*
    text = re.sub(
        r"(?<!\*)\*([^*]+?)\*(?!\*)",
        r"<i>\1</i>",
        text
    )

    # Inline code: `text`
    text = re.sub(
        r"`([^`]+)`",
        r'<font name="Courier">\1</font>',
        text
    )

    return text


# ==========================================
# 3. CONVERT GEMINI MARKDOWN TO PDF
# ==========================================

def markdown_to_pdf_elements(markdown_text, styles):

    elements = []

    if not markdown_text:
        elements.append(
            Paragraph(
                "No AI analysis available.",
                styles["ReportBody"]
            )
        )
        return elements

    lines = str(markdown_text).splitlines()

    paragraph_lines = []

    def flush_paragraph():

        if paragraph_lines:

            paragraph_text = " ".join(paragraph_lines)

            elements.append(
                Paragraph(
                    format_inline_markdown(paragraph_text),
                    styles["ReportBody"]
                )
            )

            paragraph_lines.clear()

    for line in lines:

        line = line.strip()

        # Empty line
        if not line:
            flush_paragraph()
            continue

        # Markdown horizontal separator
        if re.match(r"^(-{3,}|\*{3,}|_{3,})$", line):
            flush_paragraph()
            elements.append(Spacer(1, 5))
            continue

        # Main heading
        if line.startswith("# "):

            flush_paragraph()

            heading = format_inline_markdown(
                line[2:].strip()
            )

            elements.append(
                Paragraph(
                    heading,
                    styles["SectionHeading"]
                )
            )

            continue

        # Subheading
        if line.startswith("## ") or line.startswith("### "):

            flush_paragraph()

            heading = re.sub(
                r"^#{2,3}\s+",
                "",
                line
            )

            elements.append(
                Paragraph(
                    format_inline_markdown(heading),
                    styles["AIHeading"]
                )
            )

            continue

        # Bullet points
        bullet_match = re.match(
            r"^[-*+]\s+(.+)",
            line
        )

        if bullet_match:

            flush_paragraph()

            bullet_text = format_inline_markdown(
                bullet_match.group(1)
            )

            elements.append(
                Paragraph(
                    f"&bull; {bullet_text}",
                    styles["ReportBullet"]
                )
            )

            continue

        # Numbered list
        number_match = re.match(
            r"^(\d+)[.)]\s+(.+)",
            line
        )

        if number_match:

            flush_paragraph()

            number = number_match.group(1)

            content = format_inline_markdown(
                number_match.group(2)
            )

            elements.append(
                Paragraph(
                    f"<b>{number}.</b> {content}",
                    styles["ReportBullet"]
                )
            )

            continue

        # Blockquote
        if line.startswith(">"):

            flush_paragraph()

            quote = format_inline_markdown(
                line.lstrip("> ").strip()
            )

            elements.append(
                Paragraph(
                    quote,
                    styles["ReportBody"]
                )
            )

            continue

        # Normal paragraph
        paragraph_lines.append(line)

    # Add remaining paragraph
    flush_paragraph()

    return elements


# ==========================================
# 4. CREATE TABLE
# ==========================================

def create_report_table(data, col_widths=None):

    table = Table(
        data,
        colWidths=col_widths,
        repeatRows=1,
        hAlign="LEFT"
    )

    table.setStyle(
        TableStyle([
            (
                "BACKGROUND",
                (0, 0),
                (-1, 0),
                colors.HexColor("#1E3A5F")
            ),
            (
                "TEXTCOLOR",
                (0, 0),
                (-1, 0),
                colors.white
            ),
            (
                "FONTNAME",
                (0, 0),
                (-1, 0),
                "Helvetica-Bold"
            ),
            (
                "GRID",
                (0, 0),
                (-1, -1),
                0.5,
                colors.grey
            ),
            (
                "ROWBACKGROUNDS",
                (0, 1),
                (-1, -1),
                [
                    colors.white,
                    colors.HexColor("#EFF6FF")
                ]
            ),
            (
                "VALIGN",
                (0, 0),
                (-1, -1),
                "TOP"
            ),
            (
                "LEFTPADDING",
                (0, 0),
                (-1, -1),
                8
            ),
            (
                "RIGHTPADDING",
                (0, 0),
                (-1, -1),
                8
            ),
            (
                "TOPPADDING",
                (0, 0),
                (-1, -1),
                7
            ),
            (
                "BOTTOMPADDING",
                (0, 0),
                (-1, -1),
                7
            )
        ])
    )

    return table


# ==========================================
# 5. GENERATE PDF REPORT
# ==========================================

def generate_pdf_report(
    report,
    chart_paths=None,
    output_path="reports/InsightMate_Report.pdf"
):

    try:

        # Create reports directory
        os.makedirs(
            os.path.dirname(output_path) or ".",
            exist_ok=True
        )

        # Create document
        document = SimpleDocTemplate(
            output_path,
            pagesize=A4,
            rightMargin=40,
            leftMargin=40,
            topMargin=40,
            bottomMargin=40
        )

        styles = get_pdf_styles()

        elements = []

        # ----------------------------------
        # REPORT TITLE
        # ----------------------------------

        elements.append(
            Paragraph(
                format_inline_markdown(
                    report.get(
                        "title",
                        "InsightMate AI Report"
                    )
                ),
                styles["ReportTitle"]
            )
        )

        elements.append(
            HRFlowable(
                width="100%",
                thickness=1,
                color=colors.HexColor("#2563EB")
            )
        )

        elements.append(Spacer(1, 15))

        # ----------------------------------
        # DATASET OVERVIEW
        # ----------------------------------

        elements.append(
            Paragraph(
                "1. Dataset Overview",
                styles["SectionHeading"]
            )
        )

        overview = report.get(
            "dataset_overview",
            {}
        )

        overview_data = [
            ["Metric", "Value"],
            [
                "Dataset Name",
                str(overview.get("dataset_name", "N/A"))
            ],
            [
                "Total Rows",
                str(overview.get("total_rows", 0))
            ],
            [
                "Total Columns",
                str(overview.get("total_columns", 0))
            ]
        ]

        elements.append(
            create_report_table(
                overview_data,
                [200, 270]
            )
        )

        elements.append(Spacer(1, 15))

        # ----------------------------------
        # EXECUTIVE SUMMARY
        # ----------------------------------

        elements.append(
            Paragraph(
                "2. Executive Summary",
                styles["SectionHeading"]
            )
        )

        summary = report.get(
            "executive_summary",
            "No executive summary available."
        )

        elements.append(
            Paragraph(
                format_inline_markdown(summary),
                styles["ReportBody"]
            )
        )

        elements.append(Spacer(1, 10))

        # ----------------------------------
        # KPI SUMMARY
        # ----------------------------------

        elements.append(
            Paragraph(
                "3. Key Performance Indicators",
                styles["SectionHeading"]
            )
        )

        kpis = report.get("kpis", {})

        kpi_data = [
            ["KPI Name", "KPI Value"]
        ]

        for key, value in kpis.items():

            kpi_data.append([
                str(key),
                str(value)
            ])

        if len(kpi_data) == 1:

            kpi_data.append([
                "No KPI information available",
                "-"
            ])

        elements.append(
            create_report_table(
                kpi_data,
                [250, 220]
            )
        )

        elements.append(Spacer(1, 15))

        # ----------------------------------
        # DATA QUALITY REPORT
        # ----------------------------------

        elements.append(
            Paragraph(
                "4. Data Quality Report",
                styles["SectionHeading"]
            )
        )

        quality = report.get(
            "data_quality",
            {}
        )

        # Handle list of quality records
        if isinstance(quality, list) and quality:

            quality_keys = list(
                dict.fromkeys(
                    key
                    for item in quality
                    if isinstance(item, dict)
                    for key in item
                )
            )

            if quality_keys:

                quality_data = [
                    [str(key) for key in quality_keys]
                ]

                for item in quality:

                    if isinstance(item, dict):

                        quality_data.append([
                            str(item.get(key, "N/A"))
                            for key in quality_keys
                        ])

                elements.append(
                    create_report_table(quality_data)
                )

        elif isinstance(quality, dict):

            quality_data = [
                ["Quality Metric", "Value"]
            ]

            for key, value in quality.items():

                if isinstance(value, (dict, list, tuple)):
                    value = str(value)

                quality_data.append([
                    str(key),
                    str(value)
                ])

            elements.append(
                create_report_table(
                    quality_data,
                    [200, 270]
                )
            )

        else:

            elements.append(
                Paragraph(
                    escape(str(quality)),
                    styles["ReportBody"]
                )
            )

        elements.append(Spacer(1, 15))

        # ----------------------------------
        # AUTOMATED FINDINGS
        # ----------------------------------

        automated_insights = report.get(
            "insights",
            []
        )

        if automated_insights:

            elements.append(
                Paragraph(
                    "5. Automated Analysis Findings",
                    styles["SectionHeading"]
                )
            )

            if isinstance(automated_insights, str):
                automated_insights = [automated_insights]

            for insight in automated_insights:

                elements.extend(
                    markdown_to_pdf_elements(
                        insight,
                        styles
                    )
                )

        # ----------------------------------
        # GEMINI AI ANALYSIS
        # ----------------------------------

        ai_report = report.get("ai_report")

        if ai_report:

            elements.append(
                PageBreak()
            )

            elements.append(
                Paragraph(
                    "6. AI-Generated Analysis Findings",
                    styles["SectionHeading"]
                )
            )

            elements.extend(
                markdown_to_pdf_elements(
                    ai_report,
                    styles
                )
            )

        # ----------------------------------
        # DATA VISUALIZATIONS
        # ----------------------------------

        valid_charts = []

        if chart_paths:

            if isinstance(chart_paths, dict):
                chart_paths = list(chart_paths.values())

            valid_charts = [
                path
                for path in chart_paths
                if isinstance(path, str)
                and os.path.exists(path)
            ]

        if valid_charts:

            elements.append(PageBreak())

            elements.append(
                Paragraph(
                    "7. Data Visualizations",
                    styles["SectionHeading"]
                )
            )

            for chart_path in valid_charts:

                chart_image = Image(
                    chart_path,
                    width=6.2 * inch,
                    height=3.8 * inch,
                    kind="proportional"
                )

                elements.append(chart_image)
                elements.append(Spacer(1, 20))

        # ----------------------------------
        # BUILD PDF
        # ----------------------------------

        document.build(elements)

        return output_path

    except Exception as e:

        raise RuntimeError(
            f"PDF generation failed: {str(e)}"
        )
