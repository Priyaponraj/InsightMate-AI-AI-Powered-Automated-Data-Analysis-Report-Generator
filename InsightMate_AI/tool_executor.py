
import pandas as pd


# ==========================================
# INSIGHTMATE AI - TOOL EXECUTOR
# ==========================================

def execute_analysis_tool(df, tool_name, arguments=None):
    """
    Execute approved data analysis tools
    on the uploaded Pandas DataFrame.
    """

    if df is None or df.empty:
        return {"error": "No dataset is available."}

    arguments = arguments or {}

    try:

        # 1. CALCULATE TOTAL
        if tool_name == "calculate_total":

            column = arguments.get("column")

            if column not in df.columns:
                return {"error": f"Column '{column}' not found."}

            if not pd.api.types.is_numeric_dtype(df[column]):
                return {"error": "Selected column must be numeric."}

            return {
                "column": column,
                "total": round(float(df[column].sum()), 2)
            }

        # 2. CALCULATE AVERAGE
        elif tool_name == "calculate_average":

            column = arguments.get("column")

            if column not in df.columns:
                return {"error": f"Column '{column}' not found."}

            if not pd.api.types.is_numeric_dtype(df[column]):
                return {"error": "Selected column must be numeric."}

            return {
                "column": column,
                "average": round(float(df[column].mean()), 2)
            }

        # 3. FIND MAXIMUM
        elif tool_name == "find_maximum":

            column = arguments.get("column")

            if column not in df.columns:
                return {"error": f"Column '{column}' not found."}

            if not pd.api.types.is_numeric_dtype(df[column]):
                return {"error": "Selected column must be numeric."}

            return {
                "column": column,
                "maximum": float(df[column].max())
            }

        # 4. FIND MINIMUM
        elif tool_name == "find_minimum":

            column = arguments.get("column")

            if column not in df.columns:
                return {"error": f"Column '{column}' not found."}

            if not pd.api.types.is_numeric_dtype(df[column]):
                return {"error": "Selected column must be numeric."}

            return {
                "column": column,
                "minimum": float(df[column].min())
            }

        # 5. FIND TOP CATEGORIES
        elif tool_name == "find_top_categories":

            column = arguments.get("column")
            top_n = arguments.get("top_n", 5)

            if column not in df.columns:
                return {"error": f"Column '{column}' not found."}

            if not (
                pd.api.types.is_object_dtype(df[column])
                or isinstance(df[column].dtype, pd.CategoricalDtype)
                or pd.api.types.is_string_dtype(df[column])
            ):
                return {"error": "Selected column must be categorical."}

            if isinstance(top_n, bool) or not isinstance(top_n, int):
                return {"error": "top_n must be an integer."}

            if not 1 <= top_n <= 20:
                return {"error": "top_n must be between 1 and 20."}

            result = df[column].value_counts().head(top_n)

            return {
                "column": column,
                "top_categories": {
                    str(key): int(value)
                    for key, value in result.items()
                }
            }

        # 6. CHECK MISSING VALUES
        elif tool_name == "check_missing_values":

            column = arguments.get("column")

            if column:

                if column not in df.columns:
                    return {"error": f"Column '{column}' not found."}

                return {
                    "column": column,
                    "missing_values": int(df[column].isnull().sum())
                }

            return {
                "missing_values": {
                    col: int(count)
                    for col, count in df.isnull().sum().items()
                },
                "total_missing_values": int(df.isnull().sum().sum())
            }

        # 7. CHECK DUPLICATES
        elif tool_name == "check_duplicates":

            return {
                "duplicate_rows": int(df.duplicated().sum())
            }

        # 8. CALCULATE UNIQUE COUNT
        elif tool_name == "calculate_unique_count":

            column = arguments.get("column")

            if column not in df.columns:
                return {"error": f"Column '{column}' not found."}

            return {
                "column": column,
                "unique_count": int(df[column].nunique())
            }

        # UNKNOWN TOOL
        else:
            return {
                "error": f"Unknown analysis tool: {tool_name}"
            }

    except Exception as e:

        return {
            "error": f"Analysis failed: {str(e)}"
        }
