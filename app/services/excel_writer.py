from openpyxl import Workbook

from openpyxl.styles import (
    Font,
    PatternFill,
    Alignment,
    Border,
    Side
)

from app.config.settings import OUTPUT_SHEET_NAME


HEADER_BLUE = "1F4E79"
HEADER_DARK_BLUE = "0F2F5F"
HEADER_YELLOW = "FFFF00"
BORDER_COLOR = "000000"

LIGHT_GREEN_FILL = PatternFill(
    fill_type="solid",
    start_color="EBF1DE",
    end_color="EBF1DE"
)

medium = Side(
    border_style="medium",
    color=BORDER_COLOR
)

border = Border(
    left=medium,
    right=medium,
    top=medium,
    bottom=medium
)


def adjust_column_widths(ws, dataframe):
    for col_idx, col_name in enumerate(dataframe.columns, start=1):
        max_length = len(str(col_name))
        
        for row in ws.iter_rows(min_row=2, min_col=col_idx, max_col=col_idx):
            for cell in row:
                if cell.value:
                    max_length = max(max_length, len(str(cell.value)))
        
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[ws.cell(row=1, column=col_idx).column_letter].width = adjusted_width


def format_open_ops_header(ws, dataframe):
    blue_fill = PatternFill(
        "solid",
        fgColor=HEADER_BLUE
    )

    dark_blue_fill = PatternFill(
        "solid",
        fgColor=HEADER_DARK_BLUE
    )

    yellow_fill = PatternFill(
        "solid",
        fgColor=HEADER_YELLOW
    )

    white_font = Font(
        name="Ericsson Hilda",
        size=9,
        bold=True,
        color="FFFFFF"
    )

    black_font = Font(
        name="Ericsson Hilda",
        size=9,
        bold=True,
        color="000000"
    )

    alignment = Alignment(
        horizontal="center",
        vertical="center",
        wrap_text=True
    )

    yellow_columns = {
        "Incident Bucket",
        "Sheet bucket",
        "Age Bucket"
    }

    for col_idx, col_name in enumerate(
        dataframe.columns,
        start=1
    ):

        cell = ws.cell(
            row=1,
            column=col_idx
        )

        cell.alignment = alignment

        if col_name == "Ageing of TT (days)":
            cell.fill = dark_blue_fill
            cell.font = white_font

        elif col_name in yellow_columns:
            cell.fill = yellow_fill
            cell.font = black_font

        else:
            cell.fill = blue_fill
            cell.font = white_font


def write_open_ops_sheet(ws, dataframe):

    for r_idx, row in enumerate(
        dataframe.values.tolist(),
        start=2
    ):
        for c_idx, value in enumerate(
            row,
            start=1
        ):
            cell = ws.cell(
                row=r_idx,
                column=c_idx,
                value=value
            )
            
            column_name = dataframe.columns[c_idx - 1]

            highlight_columns = {
                "HPSM Status",
                "Incident Bucket",
                "Sheet bucket",
                "Age Bucket"
            }

            if column_name in highlight_columns:
                cell.fill = LIGHT_GREEN_FILL
                cell.border = border

            if column_name == "Start \n(date & time)":
                cell.number_format = "yyyy-mm-dd hh:mm"

            elif column_name in [
                "Alarm received time",
                "Acknowledge time by service owner"
            ]:
                cell.number_format = "hh:mm"

    for c_idx, col_name in enumerate(
        dataframe.columns,
        start=1
    ):
        ws.cell(
            row=1,
            column=c_idx,
            value=col_name
        )

    body_font = Font(
        name="Ericsson Hilda",
        size=9
    )

    for row in ws.iter_rows():
        for cell in row:
            cell.font = body_font
            cell.border = border

    format_open_ops_header(
        ws,
        dataframe
    )

    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions

    adjust_column_widths(
        ws,
        dataframe
    )


def write_summary_table_1(
    ws,
    table,
    start_row=3
):

    header_fill = PatternFill(
        "solid",
        fgColor="D9EAF7"
    )

    font = Font(
        name="Ericsson Hilda",
        size=9,
        bold=True
    )

    alignment = Alignment(
        horizontal="center",
        vertical="center"
    )

    ws.merge_cells(
        start_row=start_row,
        start_column=1,
        end_row=start_row,
        end_column=2
    )

    ws.cell(
        row=start_row,
        column=1,
        value="Count of TT"
    )

    ws.row_dimensions[start_row].height = 28
    ws.row_dimensions[start_row + 1].height = 40

    columns = table.columns.tolist()

    for col_idx, col_name in enumerate(
        columns,
        start=3
    ):
        ws.cell(
            row=start_row,
            column=col_idx,
            value=col_name
        )

    ws.merge_cells(
        start_row=start_row + 1,
        start_column=1,
        end_row=start_row + 1,
        end_column=2
    )

    ws.cell(
        row=start_row + 1,
        column=1,
        value="Row Labels"
    )

    for row_idx, row_name in enumerate(
        table.index,
        start=start_row + 2
    ):

        ws.cell(
            row=row_idx,
            column=1,
            value=row_name
        )

        for col_idx, value in enumerate(
            table.loc[row_name],
            start=3
        ):
            ws.cell(
                row=row_idx,
                column=col_idx,
                value=int(value)
            )

    max_row = start_row + 1 + len(table.index)

    # Row 1 Header
    for cell in ws[start_row]:
        cell.fill = header_fill
        cell.border = border
        cell.font = font
        cell.alignment = alignment

    # Row 2 Header
    for cell in ws[start_row + 1]:
        cell.fill = header_fill
        cell.border = border
        cell.font = font
        cell.alignment = alignment

    # Grand Total Row
    for cell in ws[max_row]:
        cell.fill = header_fill
        cell.border = border
        cell.font = font
        cell.alignment = alignment

    # Normal Data Rows
    for row_num in range(start_row + 2, max_row):

        for cell in ws[row_num]:

            if cell.value is not None:
                cell.border = border
                cell.alignment = alignment

    ws.column_dimensions["A"].width = 24

    ws.column_dimensions["B"].width = 10
    ws.column_dimensions["C"].width = 14
    ws.column_dimensions["D"].width = 10
    ws.column_dimensions["E"].width = 18
    ws.column_dimensions["F"].width = 10

    return max_row + 3


def write_summary_table_2(
    ws,
    table,
    start_row
):

    header_fill = PatternFill(
        "solid",
        fgColor="B4C6E7"
    )

    font = Font(
        name="Ericsson Hilda",
        size=9,
        bold=True
    )

    alignment = Alignment(
        horizontal="center",
        vertical="center"
    )

    ws.merge_cells(
        start_row=start_row,
        start_column=2,
        end_row=start_row,
        end_column=3
    )

    ws.merge_cells(
        start_row=start_row,
        start_column=4,
        end_row=start_row,
        end_column=5
    )

    ws.row_dimensions[start_row].height = 28
    ws.row_dimensions[start_row + 1].height = 40

    ws.cell(
        start_row,
        1,
        ""
    )

    ws.cell(
        start_row,
        2,
        "App"
    )

    ws.cell(
        start_row,
        4,
        "Infra"
    )

    ws.cell(
        start_row,
        6,
        "Grand Total"
    )

    headers = [
        "Category",
        "Service Impact",
        "Non-Impact Incident",
        "Service Impact",
        "Non-Impact Incident",
        ""
    ]

    for col_idx, value in enumerate(
        headers,
        start=1
    ):
        ws.cell(
            start_row + 1,
            col_idx,
            value
        )

    for row_idx, row_name in enumerate(
        table.index,
        start=start_row + 2
    ):

        ws.cell(
            row_idx,
            1,
            row_name
        )

        values = table.loc[row_name]

        ws.cell(row_idx, 2, int(values["App_Service_Impact"]))
        ws.cell(row_idx, 3, int(values["App_Non_Impact"]))
        ws.cell(row_idx, 4, int(values["Infra_Service_Impact"]))
        ws.cell(row_idx, 5, int(values["Infra_Non_Impact"]))
        ws.cell(row_idx, 6, int(values["Grand Total"]))

    end_row = start_row + 1 + len(table.index)

    # Header Row
    for cell in ws[start_row]:
        cell.fill = header_fill
        cell.border = border
        cell.font = font
        cell.alignment = alignment

    # Sub Header Row
    for cell in ws[start_row + 1]:
        cell.fill = header_fill
        cell.border = border
        cell.font = font
        cell.alignment = alignment

    # Grand Total Row
    for cell in ws[end_row]:
        cell.fill = header_fill
        cell.border = border
        cell.font = font
        cell.alignment = alignment

    # Data Rows
    for row_num in range(start_row + 2, end_row):

        for cell in ws[row_num]:

            if cell.value is not None:
                cell.border = border
                cell.alignment = alignment

    ws.column_dimensions["A"].width = 24

    ws.column_dimensions["B"].width = 11
    ws.column_dimensions["C"].width = 11
    ws.column_dimensions["D"].width = 11
    ws.column_dimensions["E"].width = 18
    ws.column_dimensions["F"].width = 10


def write_ageing_report(
    ageing_df,
    summary_table_1,
    summary_table_2,
    output_path
):

    wb = Workbook()

    ws1 = wb.active
    ws1.title = "Open Ops Incidents"

    write_open_ops_sheet(
        ws1,
        ageing_df
    )

    ws2 = wb.create_sheet(
        "Summary"
    )

    next_row = write_summary_table_1(
        ws2,
        summary_table_1
    )

    write_summary_table_2(
        ws2,
        summary_table_2,
        next_row
    )

    wb.save(output_path)
    wb.close()