from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent  # raíz del proyecto

DATA_DIR = BASE_DIR / "data"
STATIC_DIR = BASE_DIR / "app" / "static"
CHART_DIR = STATIC_DIR / "charts"
UPLOAD_DIR = DATA_DIR / "uploads"

# usa el archivo real que sí tienes ahorita
ACTIVE_CSV_PATH = DATA_DIR / "datos_rendimiento_universidad_bueno.csv"

UMBRAL_REPROBADO = 6.0
TOP_MATERIAS = 10
TOP_RIESGOS = 20