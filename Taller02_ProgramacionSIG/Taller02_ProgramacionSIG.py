# Taller 02 – Hidrología y Calidad del Aire
# Autor: Andrés Urquijo Parra

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# EJERCICIO 1: HIDROLOGÍA RÍO MAGDALENA
# -----------------------------
estaciones = ["Honda", "Puerto Berrío", "Barrancabermeja", "Puerto Wilches", "Calamar"]
caudales_m3s = np.array([1500, 2100, 2800, 3200, 4500])

caudal_max = np.max(caudales_m3s)
caudal_promedio = np.mean(caudales_m3s)
caudales_ls = caudales_m3s * 1000

print("=== Ejercicio 1: Hidrología ===")
print("Caudal máximo (m³/s):", caudal_max)
print("Caudal promedio (m³/s):", caudal_promedio)
print("Caudales en litros por segundo (l/s):", caudales_ls)

# -----------------------------
# EJERCICIO 2: CALIDAD DEL AIRE BOGOTÁ
# -----------------------------
df_aire = pd.DataFrame({
    "estacion": ["Carvajal", "Kennedy", "Fontibón", "Suba", "Usaquén"],
    "pm25": [55, 42, 38, 15, 12]
})

print("\n=== Ejercicio 2: Calidad del Aire ===")
print("\nResumen del DataFrame:")
print(df_aire.info())
print(df_aire.describe())

# Filtrar estaciones con PM2.5 > 15
df_alerta = df_aire[df_aire["pm25"] > 15].copy()
df_alerta["estado"] = "Crítico"
print("\nEstaciones con alerta crítica:\n", df_alerta)


plt.figure(figsize=(8,5))
plt.bar(df_aire["estacion"], df_aire["pm25"], color='skyblue')
plt.axhline(y=15, color='red', linestyle='--', label='Límite OMS')
plt.xlabel("Estación")
plt.ylabel("PM2.5 (µg/m³)")
plt.title("Niveles de PM2.5 en Bogotá")
plt.legend()
plt.tight_layout()
plt.show()