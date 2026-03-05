from flask import Blueprint, render_template, request
from app.config import ACTIVE_CSV_PATH, CHART_DIR, UMBRAL_REPROBADO, TOP_MATERIAS, TOP_RIESGOS
from app.repositories.csv_repository import CsvRepository
from app.services.analytics_service import AnalyticsService
from app.services.chart_service import ChartService

dashboard_bp = Blueprint("dashboard", __name__)

@dashboard_bp.get("/")
def dashboard():
    year_raw = request.args.get("anio", "").strip()
    year = int(year_raw) if year_raw.isdigit() else None

    repo = CsvRepository(ACTIVE_CSV_PATH)
    analytics = AnalyticsService(repo, umbral_reprobado=UMBRAL_REPROBADO)
    charts = ChartService(CHART_DIR)

    res = analytics.compute_all(year=year)

    top_materias = res.materias_reprobacion.head(TOP_MATERIAS)
    top_riesgos = res.riesgos_academicos.head(TOP_RIESGOS)

    suffix = f"_{year}" if year is not None else "_all"
    img_materias = charts.materias_bar(top_materias, filename=f"materias{suffix}.png")
    img_carreras = charts.carreras_line(res.carreras_promedio, filename=f"carreras{suffix}.png")
    img_sem_prom = charts.semestre_promedio(res.promedio_semestre, filename=f"semestre_promedio{suffix}.png")
    img_sem_rep = charts.semestre_reprobacion(res.reprobacion_semestre, filename=f"semestre_reprobacion{suffix}.png")

    return render_template(
        "dashboard.html",
        years=res.years,
        selected_year=year,
        materias=top_materias.to_dict(orient="records"),
        riesgos=top_riesgos.to_dict(orient="records"),
        img_materias=f"/static/charts/{img_materias}",
        img_carreras=f"/static/charts/{img_carreras}",
        img_sem_prom=f"/static/charts/{img_sem_prom}",
        img_sem_rep=f"/static/charts/{img_sem_rep}",
    )