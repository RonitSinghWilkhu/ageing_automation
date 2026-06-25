import pandas as pd


ROW_ORDER = [
    "Business CR",
    "IT Ops/Planning",
    "IT Ops/Vendor",
    "Network Ops",
    "IT Ops/Service Assurance"
]


SHEET_BUCKET_ORDER = [
    "Open App",
    "Open App Non Impact Incident",
    "Open Infra",
    "Open Infra Non Impact Incident"
]


def generate_summary_table_1(df):

    pivot = pd.pivot_table(
        df,
        index="Incident Bucket",
        columns="Sheet bucket",
        values="TT",
        aggfunc="count",
        fill_value=0
    )

    for col in SHEET_BUCKET_ORDER:
        if col not in pivot.columns:
            pivot[col] = 0

    pivot = pivot.reindex(
        ROW_ORDER,
        fill_value=0
    )

    pivot = pivot[SHEET_BUCKET_ORDER]

    pivot["Grand Total"] = pivot.sum(axis=1)

    grand_total = pivot.sum(axis=0)

    pivot.loc["Grand Total"] = grand_total

    return pivot


def generate_summary_table_2(df):

    result = pd.DataFrame(index=ROW_ORDER)

    result["App_Service_Impact"] = 0
    result["App_Non_Impact"] = 0
    result["Infra_Service_Impact"] = 0
    result["Infra_Non_Impact"] = 0

    grouped = (
        df.groupby(
            ["Incident Bucket", "Sheet bucket"]
        )
        .size()
        .reset_index(name="Count")
    )

    for _, row in grouped.iterrows():

        bucket = row["Incident Bucket"]
        sheet_bucket = row["Sheet bucket"]
        count = row["Count"]

        if bucket not in result.index:
            continue

        if sheet_bucket == "Open App":
            result.loc[bucket, "App_Service_Impact"] = count

        elif sheet_bucket == "Open App Non Impact Incident":
            result.loc[bucket, "App_Non_Impact"] = count

        elif sheet_bucket == "Open Infra":
            result.loc[bucket, "Infra_Service_Impact"] = count

        elif sheet_bucket == "Open Infra Non Impact Incident":
            result.loc[bucket, "Infra_Non_Impact"] = count

    result["Grand Total"] = result.sum(axis=1)

    grand_total = result.sum(axis=0)

    result.loc["Grand Total"] = grand_total

    return result