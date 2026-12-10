# practica_barras_pastel.py — Práctica guiada 4a-bis (Python)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   python scripts/practica_barras_pastel.py
#
# Requiere: pandas, matplotlib.
#
# Reglas del buen gráfico que debes aplicar:
#   - título que diga qué se muestra
#   - ejes con unidades ("Días registrados", "Ventas (USD)")
#   - escala desde cero en las barras
#   - barras ordenadas por magnitud y horizontales para etiquetas largas
#   - pastel solo con 2–4 categorías y mensaje de proporción
#   - gráficos guardados como archivo en figuras/

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # permite ejecutar sin pantalla

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter

AZUL, ORO = "#205080", "#8a6d1f"
SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)

# Colores consistentes entre gráficos: Sierra en azul y Costa en oro.
COLOR_REGION = {"Sierra": AZUL, "Costa": ORO}
COLOR_SUCURSAL = {
    "Quito Norte": AZUL, "Quito Sur": AZUL, "Cuenca": AZUL,
    "Guayaquil Centro": ORO, "Guayaquil Norte": ORO,
}
# Formateador del eje con separador de miles (12,345).
MILES = FuncFormatter(lambda x, _: f"{x:,.0f}")


def guardar(fig, nombre):
    """Guarda la figura como PNG y libera la memoria."""
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    # ------------------------------------------------------------------
    # TODO 1: carga data/ventas_diarias.csv en `ventas`
    # ------------------------------------------------------------------
    ventas = pd.read_csv("data/ventas_diarias.csv")
    print("Dimensiones:", ventas.shape)  # (280, 5)
    print("Sucursales:", ventas["sucursal"].nunique(),
          "· días por sucursal:", ventas.groupby("sucursal").size().unique())
    print()

    # ------------------------------------------------------------------
    # TODO 2: tablas de frecuencia (absoluta y relativa) por región y sucursal
    #         Cada fila es un día de una sucursal: contar filas = contar días.
    # ------------------------------------------------------------------
    dias_region = ventas["region"].value_counts()
    rel_region = ventas["region"].value_counts(normalize=True)
    dias_sucursal = ventas["sucursal"].value_counts()
    rel_sucursal = ventas["sucursal"].value_counts(normalize=True)

    tabla_region = pd.DataFrame({"absoluta": dias_region, "relativa": rel_region.round(3)})
    tabla_sucursal = pd.DataFrame({"absoluta": dias_sucursal, "relativa": rel_sucursal.round(3)})
    print("Frecuencia de días por región:\n", tabla_region, "\n")
    print("Frecuencia de días por sucursal:\n", tabla_sucursal, "\n")

    # Verificación: las absolutas suman 280 y las relativas 1.0.
    assert dias_region.sum() == len(ventas) == 280
    assert dias_sucursal.sum() == 280
    assert abs(rel_region.sum() - 1) < 1e-9 and abs(rel_sucursal.sum() - 1) < 1e-9
    print("Verificación: absolutas suman", dias_region.sum(),
          "y relativas suman", round(rel_region.sum(), 3), "\n")

    # ------------------------------------------------------------------
    # TODO 3: barras de días por región (verticales, escala desde cero)
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(6, 4))
    dias_region.plot(kind="bar", ax=ax,
                     color=[COLOR_REGION[r] for r in dias_region.index])
    ax.set_title("Días de venta registrados por región (28/09–22/11/2026)")
    ax.set_xlabel("Región")
    ax.set_ylabel("Días registrados")
    ax.set_ylim(0, 200)  # escala desde cero: la altura es la magnitud
    ax.tick_params(axis="x", rotation=0)
    for i, v in enumerate(dias_region):
        ax.text(i, v + 3, f"{v}", ha="center")
    guardar(fig, "barras_dias_region")

    # ------------------------------------------------------------------
    # TODO 4: barras de días por sucursal (horizontales, 0–60)
    # ------------------------------------------------------------------
    d_suc = dias_sucursal.sort_values()  # orden por magnitud (aquí todas empatan en 56)
    fig, ax = plt.subplots(figsize=(6, 3.5))
    d_suc.plot(kind="barh", ax=ax, color=[COLOR_SUCURSAL[s] for s in d_suc.index])
    ax.set_title("Días de venta registrados por sucursal")
    ax.set_xlabel("Días registrados")
    ax.set_ylabel("")
    ax.set_xlim(0, 60)
    for i, v in enumerate(d_suc):
        ax.text(v + 0.5, i, f"{v}", va="center")
    guardar(fig, "barras_dias_sucursal")

    # ------------------------------------------------------------------
    # TODO 5: volumen por región y por sucursal + venta media por día
    # ------------------------------------------------------------------
    vol_region = ventas.groupby("region")["ventas"].sum().sort_values(ascending=False)
    vol_sucursal = ventas.groupby("sucursal")["ventas"].sum().sort_values()
    media_dia_region = (vol_region / dias_region).round(2)  # USD por día registrado

    # ------------------------------------------------------------------
    # TODO 6: barras de volumen (región vertical, sucursal horizontal ordenada)
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(6, 4))
    vol_region.plot(kind="bar", ax=ax, color=[COLOR_REGION[r] for r in vol_region.index])
    ax.set_title("Ventas totales por región (USD, 8 semanas)")
    ax.set_xlabel("Región")
    ax.set_ylabel("Ventas (USD)")
    ax.set_ylim(0, vol_region.max() * 1.15)  # desde cero
    ax.yaxis.set_major_formatter(MILES)
    ax.tick_params(axis="x", rotation=0)
    for i, v in enumerate(vol_region):
        ax.text(i, v * 1.01, f"{v:,.0f}", ha="center")
    guardar(fig, "barras_volumen_region")

    fig, ax = plt.subplots(figsize=(6, 3.5))
    vol_sucursal.plot(kind="barh", ax=ax, color=[COLOR_SUCURSAL[s] for s in vol_sucursal.index])
    ax.set_title("Ventas totales por sucursal (USD, 8 semanas)")
    ax.set_xlabel("Ventas (USD)")
    ax.set_ylabel("")
    ax.set_xlim(0, vol_sucursal.max() * 1.18)
    ax.xaxis.set_major_formatter(MILES)
    for i, v in enumerate(vol_sucursal):
        ax.text(v * 1.01, i, f"{v:,.0f}", va="center")
    guardar(fig, "barras_volumen_sucursal")

    # ------------------------------------------------------------------
    # TODO 7: pastel de región (2 categorías, base: días)
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(4.5, 4.5))
    dias_region.plot(kind="pie", ax=ax, autopct="%.1f%%", startangle=90,
                     colors=[COLOR_REGION[r] for r in dias_region.index],
                     textprops={"color": "white", "fontsize": 12}, wedgeprops={"edgecolor": "white"})
    for t in ax.texts:  # porcentajes en blanco; nombres de región en negro
        t.set_color("white" if t.get_text().endswith("%") else "black")
    ax.set_ylabel("")
    ax.set_title("Proporción de días por región")
    guardar(fig, "pastel_dias_region")

    # ------------------------------------------------------------------
    # TODO 8: pastel de sucursal (5 categorías, base: dólares)
    # ------------------------------------------------------------------
    v_pie = vol_sucursal.sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(5, 5))
    v_pie.plot(kind="pie", ax=ax, autopct="%.1f%%", startangle=90,
               colors=["#c9a646", "#e3cf8f", "#4f81bd", "#8fb0d9", "#c8d8ec"],  # Costa oro, Sierra azul
               wedgeprops={"edgecolor": "white"})
    ax.set_ylabel("")
    ax.set_title("Participación en ventas (USD) por sucursal")
    guardar(fig, "pastel_volumen_sucursal")

    # ------------------------------------------------------------------
    # TODO 9: tablas de referencia y confirmación de los 6 gráficos
    # ------------------------------------------------------------------
    comparacion = pd.DataFrame({
        "dias": dias_region,
        "% dias": (rel_region * 100).round(1),
        "ventas_usd": vol_region,
        "% volumen": (vol_region / vol_region.sum() * 100).round(1),
        "venta_media_dia": media_dia_region,
    }).loc[["Sierra", "Costa"]]
    print("Días vs. volumen por región:\n", comparacion.to_string(), "\n")

    tabla_vol_suc = pd.DataFrame({
        "ventas_usd": vol_sucursal.sort_values(ascending=False),
        "% volumen": (vol_sucursal / vol_sucursal.sum() * 100).round(1),
    }).sort_values("ventas_usd", ascending=False)
    print("Volumen por sucursal:\n", tabla_vol_suc.to_string(), "\n")

    print("Gráficos generados:", sorted(p.name for p in SALIDA.glob("*.png")))
    print(f"Listo: revisa los gráficos en {SALIDA}/")


if __name__ == "__main__":
    main()
