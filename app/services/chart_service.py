import matplotlib
matplotlib.use("Agg")
import os
import matplotlib.pyplot as plt

class ChartService:
    def __init__(self, out_dir: str):
        self.out_dir = out_dir
        os.makedirs(out_dir, exist_ok=True)

    def _save(self, filename: str):
        path = os.path.join(self.out_dir, filename)
        plt.tight_layout()
        plt.savefig(path, dpi=150)
        plt.close()
        return filename

    def materias_bar(self, df_top, filename="materias.png"):
        plt.figure()
        plt.bar(df_top["materia"], df_top["indice"])
        plt.xticks(rotation=25, ha="right")
        plt.ylabel("Índice de reprobación")
        return self._save(filename)

    def carreras_line(self, df, filename="carreras.png"):
        plt.figure()
        plt.plot(df["carrera"], df["promedio"], marker="o")
        plt.xticks(rotation=25, ha="right")
        plt.ylabel("Promedio")
        return self._save(filename)

    def semestre_promedio(self, df, filename="semestre_promedio.png"):
        plt.figure()
        plt.plot(df["semestre"], df["promedio"], marker="o")
        plt.xlabel("Semestre")
        plt.ylabel("Promedio")
        return self._save(filename)

    def semestre_reprobacion(self, df, filename="semestre_reprobacion.png"):
        plt.figure()
        plt.plot(df["semestre"], df["tasa_reprobacion"], marker="o")
        plt.xlabel("Semestre")
        plt.ylabel("Tasa de reprobación")
        return self._save(filename)