import json
import pandas as pd
from flask import Blueprint, send_file
from app.config import ACTIVE_CSV_PATH, DATA_DIR

export_bp = Blueprint("export", __name__)

@export_bp.get("/export/csv")
def export_csv():
    if not ACTIVE_CSV_PATH.exists():
        raise FileNotFoundError(f"No existe el CSV activo: {ACTIVE_CSV_PATH}")

    return send_file(
        ACTIVE_CSV_PATH,
        as_attachment=True,
        download_name="dataset.csv"
    )

@export_bp.get("/export/json")
def export_json():
    if not ACTIVE_CSV_PATH.exists():
        raise FileNotFoundError(f"No existe el CSV activo: {ACTIVE_CSV_PATH}")

    df = pd.read_csv(ACTIVE_CSV_PATH)
    payload = df.to_dict(orient="records")

    out_path = DATA_DIR / "export.json"

    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    return send_file(
        out_path,
        as_attachment=True,
        download_name="dataset.json"
    )