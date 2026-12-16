
# ==========================================
# INSIGHTMATE AI - TOOL DEFINITIONS
# ==========================================

# These definitions describe the analysis
# operations available to the AI assistant.


ANALYSIS_TOOLS = [
    {
        "name": "calculate_total",
        "description": (
            "Calculate the total sum of a numeric "
            "column such as revenue, sales, profit "
            "or quantity."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "column": {
                    "type": "string",
                    "description": "Name of the numeric column."
                }
            },
            "required": ["column"]
        }
    },

    {
        "name": "calculate_average",
        "description": (
            "Calculate the average value of a numeric column."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "column": {
                    "type": "string",
                    "description": "Name of the numeric column."
                }
            },
            "required": ["column"]
        }
    },

    {
        "name": "find_maximum",
        "description": (
            "Find the highest value in a numeric column."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "column": {
                    "type": "string",
                    "description": "Name of the numeric column."
                }
            },
            "required": ["column"]
        }
    },

    {
        "name": "find_minimum",
        "description": (
            "Find the lowest value in a numeric column."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "column": {
                    "type": "string",
                    "description": "Name of the numeric column."
                }
            },
            "required": ["column"]
        }
    },

    {
        "name": "find_top_categories",
        "description": (
            "Find the most frequent categories "
            "in a categorical column."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "column": {
                    "type": "string",
                    "description": "Name of the categorical column."
                },
                "top_n": {
                    "type": "integer",
                    "description": "Number of top categories to return."
                }
            },
            "required": ["column"]
        }
    },

    {
        "name": "check_missing_values",
        "description": (
            "Check missing values in the uploaded dataset."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "column": {
                    "type": "string",
                    "description": (
                        "Optional column name. "
                        "If omitted, check all columns."
                    )
                }
            },
            "required": []
        }
    },

    {
        "name": "check_duplicates",
        "description": (
            "Count duplicate rows in the dataset."
        ),
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },

    {
        "name": "calculate_unique_count",
        "description": (
            "Count the number of unique values "
            "in a dataset column."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "column": {
                    "type": "string",
                    "description": "Name of the column."
                }
            },
            "required": ["column"]
        }
    }
]
