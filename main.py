import pandas as pd
import matplotlib.pyplot as plt

peliculas = pd.read_csv("peliculas.csv")

nuevasPeliculas = peliculas[["titulo", "genero", "calificacion"]].copy()
nuevasPeliculas["Clásica"] = peliculas["anio"] < 1995

nuevasPeliculas["Apreciación"] = ""

nuevasPeliculas.loc[nuevasPeliculas["calificacion"] > 8.5, "Apreciación"] = "Excelente"
nuevasPeliculas.loc[(nuevasPeliculas["calificacion"] >= 7.0) & (nuevasPeliculas["calificacion"] <= 8.5), "Apreciación"] = "Buena"
nuevasPeliculas.loc[(nuevasPeliculas["calificacion"] >= 5.0) & (nuevasPeliculas["calificacion"] < 7.0), "Apreciación"] = "Regular"
nuevasPeliculas.loc[(nuevasPeliculas["calificacion"] >= 3.0) & (nuevasPeliculas["calificacion"] < 5.0), "Apreciación"] = "Mala"
nuevasPeliculas.loc[(nuevasPeliculas["calificacion"] >= 0.0) & (nuevasPeliculas["calificacion"] < 3.0), "Apreciación"] = "Pésima"

nuevasPeliculas.to_csv("peliculasProcesadas.csv", index=False, encoding="utf-8-sig")

promedios = nuevasPeliculas.groupby("genero")["calificacion"].mean()
promedios.plot(kind="bar", title="Promedio de calificación por género", xlabel="Género", ylabel="Promedio de calificación")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("generosCalificaciones.png")
plt.close()

cantidades = nuevasPeliculas["genero"].value_counts()
cantidades.plot(kind="bar", title="Cantidad de películas por género", xlabel="Género", ylabel="Cantidad de películas")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("generosCantidad.png")
plt.close()

print("Archivo procesado y gráficas creadas correctamente.")
