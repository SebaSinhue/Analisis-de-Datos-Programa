import time
from flask import Blueprint, request, redirect
from app.config import UPLOAD_DIR, ACTIVE_CSV_PATH

upload_bp = Blueprint("upload", __name__)

@upload_bp.post("/upload")
def upload():
    f = request.files.get("file")
    if not f:
        return redirect("/")

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    ts = int(time.time())
    saved_path = UPLOAD_DIR / f"{ts}_{f.filename}"
    f.save(saved_path)

    # reemplaza el archivo activo
    with open(saved_path, "rb") as src, open(ACTIVE_CSV_PATH, "wb") as dst:
        dst.write(src.read())

    return redirect("/")