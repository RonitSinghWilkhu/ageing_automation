from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent

UPLOAD_FOLDER = BASE_DIR / "temp" / "uploads"
OUTPUT_FOLDER = BASE_DIR / "temp" / "outputs"

SOURCE_SHEET_NAME = "All Open Raw"
OUTPUT_SHEET_NAME = "Open Ops Incidents"

UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)
OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)