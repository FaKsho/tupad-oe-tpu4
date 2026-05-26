# ==============================================
# Análisis de Ventas - TUP Organización Empresarial
# Rol: P2 - Paco (Desarrollador Técnico)
# ==============================================

import pandas as pd
import matplotlib.pyplot as plt
import os

csv = pd.read_csv("datos/dataset.csv")

# PREPARACIÓN DE DATOS
# Convertimos la fecha a tipo datetime para poder
# agrupar por mes correctamente
csv["sales_date"] = pd.to_datetime(csv["sales_date"])
csv["mes"] = csv["sales_date"].dt.to_period("M")

# -----------------------------------------------
# INDICADORES BÁSICOS

# Ventas totales
ventas_totales = csv["sales_amount"].sum()
print(f"Ventas totales: {ventas_totales:.0f} unidades.")

# Días con más y menos ventas
venta_maxima = csv["sales_amount"].max()
venta_minima = csv["sales_amount"].min()
print(f"Ventas máxima: {venta_maxima:.0f} unidades.")
print(f"Ventas mínima: {venta_minima:.0f} unidades.")

# Promedio diario de ventas
promedio_diario = csv["sales_amount"].mean()
print(f"Promedio diario: {promedio_diario:.0f} unidades.")

# Ventas por mes
ventas_por_mes = csv.groupby("mes")["sales_amount"].sum()
print("\nVentas por mes:")
print(ventas_por_mes)

# -----------------------------------------------
# GRÁFICO
# Creación de la representación gráfica de los
# datos procesados.

os.makedirs("resultados/", exist_ok=True)

plt.figure(figsize=(15, 5))
plt.plot(csv["sales_date"], csv["sales_amount"], marker="o", color="steelblue", linewidth=2)
plt.title("Evolución Diaria de Ventas | Primer Trimestre 2024")
plt.xlabel("Fecha")
plt.ylabel("Unidades vendidas")
plt.xticks(rotation=45)
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("resultados/grafico_resultados.png")
print("\nGráfico guardado en resultados/grafico_resultados.png")
