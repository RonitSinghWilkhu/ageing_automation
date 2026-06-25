import pandas as pd


def generate_open_ops_incidents(df: pd.DataFrame) -> pd.DataFrame:

    filtered_df = df[
        (df["Ageing of TT (days)"] >= 3)
        &
        (~df["Incident Bucket"].isin(["Dev", "PDI"]))
    ]

    filtered_df = filtered_df.copy()

    # Fill any remaining NaN/blank values with "NA"
    filtered_df = filtered_df.fillna("NA")

    return filtered_df