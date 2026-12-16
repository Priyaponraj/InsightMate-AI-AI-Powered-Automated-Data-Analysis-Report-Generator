
import pandas as pd


def load_dataset(uploaded_file):
    """
    Read an uploaded CSV or Excel file
    and return it as a Pandas DataFrame.
    """

    try:
        file_name = uploaded_file.name.lower()

        if file_name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)

        elif file_name.endswith((".xlsx", ".xls")):
            df = pd.read_excel(uploaded_file)

        else:
            raise ValueError("Unsupported file format. Upload CSV or Excel.")

        return df

    except Exception as e:
        raise ValueError(f"Error loading dataset: {e}")
