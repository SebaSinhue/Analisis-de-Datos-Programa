import pandas as pd

# Ajusté a lo que tu proyecto necesita (incluye anio)
REQUIRED_COLUMNS = {"id_estudiante", "carrera", "materia", "calificacion", "semestre", "anio"}

class CsvRepository:
    def __init__(self, path: str):
        self.path = path

    def load(self) -> pd.DataFrame:
        df = pd.read_csv(self.path)

        missing = REQUIRED_COLUMNS - set(df.columns)
        if missing:
            raise ValueError(f"CSV inválido. Faltan columnas: {sorted(missing)}")
        df["carrera"] = df["carrera"].astype(str).str.strip()
        df["materia"] = df["materia"].astype(str).str.strip()

        # Evita bugs por strings
        df["calificacion"] = pd.to_numeric(df["calificacion"], errors="coerce")
        df["semestre"] = pd.to_numeric(df["semestre"], errors="coerce").astype("Int64")
        df["anio"] = pd.to_numeric(df["anio"], errors="coerce").astype("Int64")
        df["id_estudiante"] = pd.to_numeric(df["id_estudiante"], errors="coerce").astype("Int64")

        df = df.dropna(subset=["id_estudiante", "calificacion", "semestre", "anio", "carrera", "materia"])
        return df