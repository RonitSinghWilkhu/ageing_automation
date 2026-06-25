import pandas as pd

from app.config.settings import SOURCE_SHEET_NAME


def read_it_daily(file_path: str) -> pd.DataFrame:

    df = pd.read_excel(
        file_path,
        sheet_name=SOURCE_SHEET_NAME,
        keep_default_na=False
    )

    # Remove leading/trailing spaces from headers
    df.columns = df.columns.str.strip()

    return df