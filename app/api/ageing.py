from pathlib import Path

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    HTTPException
)

from fastapi.responses import FileResponse

from app.config.settings import (
    UPLOAD_FOLDER,
    OUTPUT_FOLDER
)

from app.utils.file_utils import get_output_filename

from app.services.excel_reader import read_it_daily
from app.services.ageing_processor import generate_open_ops_incidents
from app.services.excel_writer import write_ageing_report
from app.services.summary_service import (
    generate_summary_table_1,
    generate_summary_table_2
)


router = APIRouter()


@router.post("/generate-ageing-report")
async def generate_ageing_report(
    file: UploadFile = File(...),
    report_date: str = Form(...)
):

    try:

        if not file.filename.endswith(".xlsx"):
            raise HTTPException(
                status_code=400,
                detail="Only .xlsx files are allowed"
            )

        upload_path = UPLOAD_FOLDER / file.filename

        with open(upload_path, "wb") as buffer:
            buffer.write(await file.read())

        # read_it_daily now automatically strips spaces from column names
        df = read_it_daily(upload_path)

        ageing_df = generate_open_ops_incidents(df)

        # Verify filtered data and missing values
        print(
            ageing_df[
                [
                    "No of SD/Interactions",
                    "Alarm received(Yes/No)",
                    "Alarm received time",
                    "Acknowledge time by service owner"
                ]
            ].head(20)
        )

        output_filename = get_output_filename(report_date)

        output_path = OUTPUT_FOLDER / output_filename

        summary_table_1 = generate_summary_table_1(
            ageing_df
        )

        summary_table_2 = generate_summary_table_2(
            ageing_df
        )

        write_ageing_report(
            ageing_df,
            summary_table_1,
            summary_table_2,
            output_path
        )

        return FileResponse(
            path=str(output_path),
            filename=output_filename,
            media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    except Exception as e:
        print("ERROR:", str(e))
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )