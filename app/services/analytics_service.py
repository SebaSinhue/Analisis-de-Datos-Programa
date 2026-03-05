from dataclasses import dataclass
import pandas as pd

@dataclass
class AnalyticsResult:
    materias_reprobacion: pd.DataFrame
    carreras_promedio: pd.DataFrame
    promedio_semestre: pd.DataFrame
    reprobacion_semestre: pd.DataFrame
    riesgos_academicos: pd.DataFrame
    years: list[int]

class AnalyticsService:
    def __init__(self, repo, umbral_reprobado: float = 6.0):
        self.repo = repo
        self.umbral = umbral_reprobado

    def compute_all(self, year: int | None = None) -> AnalyticsResult:
        df = self.repo.load()

        # lista de años disponibles
        years = sorted({int(y) for y in df["anio"].dropna().unique().tolist()})

        # filtro opcional por año (sin JS): /?anio=2024
        if year is not None:
            df = df[df["anio"] == year].copy()

        # reprobado
        df["reprobado"] = df["calificacion"] < self.umbral

        # 1) Materias con mayor índice de reprobación
        materias = (
            df.groupby("materia", dropna=False)
              .agg(
                  total=("materia", "count"),
                  reprobados=("reprobado", "sum")
              )
        )
        materias["indice"] = materias["reprobados"] / materias["total"]
        materias = materias.sort_values("indice", ascending=False).reset_index()

        # 2) Carreras con mayor promedio
        carreras = (
            df.groupby("carrera")["calificacion"]
              .mean()
              .sort_values(ascending=False)
              .reset_index()
              .rename(columns={"calificacion": "promedio"})
        )

        # 3) Tendencias por semestre
        prom_sem = (
            df.groupby("semestre")["calificacion"]
              .mean()
              .sort_index()
              .reset_index()
              .rename(columns={"calificacion": "promedio"})
        )

        rep_sem = (
            df.groupby("semestre")["reprobado"]
              .mean()
              .sort_index()
              .reset_index()
              .rename(columns={"reprobado": "tasa_reprobacion"})
        )

        # 4) Riesgo académico
        riesgos = (
            df.groupby("id_estudiante")
              .agg(
                  promedio=("calificacion", "mean"),
                  reprobados=("reprobado", "sum"),
                  carrera=("carrera", "first")
              )
              .reset_index()
        )
        riesgos["riesgo"] = (riesgos["reprobados"] >= 2) | (riesgos["promedio"] < 7)

        riesgos = riesgos.sort_values(
            by=["riesgo", "reprobados", "promedio"],
            ascending=[False, False, True]
        )

        return AnalyticsResult(
            materias_reprobacion=materias,
            carreras_promedio=carreras,
            promedio_semestre=prom_sem,
            reprobacion_semestre=rep_sem,
            riesgos_academicos=riesgos,
            years=years
        )