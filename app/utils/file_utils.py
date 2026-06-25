from datetime import datetime, timedelta


def get_output_filename(report_date: str) -> str:
    """
    report_date format:
    2026-06-25
    """

    selected_date = datetime.strptime(report_date, "%Y-%m-%d")

    ageing_date = selected_date - timedelta(days=1)

    day = ageing_date.day

    if 11 <= day <= 13:
        suffix = "th"
    else:
        suffix = {
            1: "st",
            2: "nd",
            3: "rd"
        }.get(day % 10, "th")

    formatted_date = ageing_date.strftime("%B")

    return f"Ageing incidents 48 hours {day}{suffix} {formatted_date}.xlsx"