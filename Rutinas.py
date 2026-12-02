import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ruta_csv = r"C:\Users\DELL\Documents\PROGRAMACION 1\ProgramasC\datos_grafica.csv"
carpeta_salida = os.path.dirname(os.path.abspath(__file__))

# Leer CSV detectando coma o punto y coma automáticamente
df = pd.read_csv(ruta_csv, sep=None, engine="python")
df.columns = [col.strip() for col in df.columns]

print("Columnas detectadas:", list(df.columns))
print(df.head())

# Buscar columnas de forma flexible
def buscar_columna(columnas, pistas, fallback=None):
    for pista in pistas:
        for col in columnas:
            if pista in col.lower():
                return col
    return fallback

col_n = buscar_columna(df.columns, ["^n$", "n"], df.columns[0])
for col in df.columns:
    if col.strip().lower() == "n":
        col_n = col
        break

col_izq = buscar_columna(df.columns, ["izq", "left", "suma_izq"])
col_der = buscar_columna(df.columns, ["der", "right", "suma_der"])
col_cen = buscar_columna(df.columns, ["cen", "mid", "punto", "suma_cen"])

# Si alguna columna de suma no viene en el CSV, calcularla para f(x) = 4 - x^2 en [-1, 2]
a, b = -1.0, 2.0

def riemann(n_val, modo):
    n_int = int(n_val)
    dx_val = (b - a) / n_int
    total = 0.0
    for k in range(n_int):
        x_izq = a + k * dx_val
        if modo == "izq":
            x_eval = x_izq
        elif modo == "der":
            x_eval = x_izq + dx_val
        else:
            x_eval = x_izq + 0.5 * dx_val
        total += (4.0 - x_eval ** 2) * dx_val
    return total

ns_serie = pd.to_numeric(df[col_n], errors="coerce")
val_izq = pd.to_numeric(df[col_izq], errors="coerce") if col_izq else ns_serie.apply(lambda n_v: riemann(n_v, "izq"))
val_der = pd.to_numeric(df[col_der], errors="coerce") if col_der else ns_serie.apply(lambda n_v: riemann(n_v, "der"))
val_cen = pd.to_numeric(df[col_cen], errors="coerce") if col_cen else ns_serie.apply(lambda n_v: riemann(n_v, "cen"))

# 1. Gráfica de convergencia hacia el área exacta (9)
plt.figure(figsize=(10, 5))
plt.plot(ns_serie, val_izq, marker="o", label="Izquierda")
plt.plot(ns_serie, val_der, marker="s", label="Derecha")
plt.plot(ns_serie, val_cen, marker="^", label="Centro")
plt.axhline(9.0, linestyle="--", color="black", label="Área exacta (9)")

plt.title("Convergencia de Sumas de Riemann: f(x) = 4 - x^2 en [-1, 2]")
plt.xlabel("Número de subintervalos (n)")
plt.ylabel("Área aproximada")
plt.legend()
plt.grid(True, linestyle=":", alpha=0.6)
plt.tight_layout()

out_convergencia = os.path.join(carpeta_salida, "convergencia_riemann.png")
plt.savefig(out_convergencia, dpi=300)
plt.close()

# 2. Gráfica geométrica de rectángulos para n = 6 en [-1, 2]
n_ejemplo = 6
dx = (b - a) / n_ejemplo
x_curva = np.linspace(a - 0.3, b + 0.3, 400)
y_curva = 4.0 - x_curva ** 2

fig, axes = plt.subplots(1, 3, figsize=(15, 4.5), sharey=True)
metodos = ["Izquierda", "Centro", "Derecha"]

for ax, metodo in zip(axes, metodos):
    ax.plot(x_curva, y_curva, color="black", linewidth=2, label="f(x) = 4 - x^2")
    for k in range(n_ejemplo):
        x_izq = a + k * dx
        if metodo == "Izquierda":
            x_eval = x_izq
        elif metodo == "Derecha":
            x_eval = x_izq + dx
        else:
            x_eval = x_izq + 0.5 * dx

        alto = 4.0 - x_eval ** 2
        ax.bar(
            x_izq,
            alto,
            width=dx,
            align="edge",
            alpha=0.35,
            edgecolor="blue",
            linewidth=1,
        )
        ax.plot(x_eval, alto, "ro", markersize=4)

    ax.set_title(f"{metodo} (n = {n_ejemplo})")
    ax.set_xlabel("x")
    ax.grid(True, linestyle=":", alpha=0.6)

axes[0].set_ylabel("y = f(x)")
plt.suptitle("Rectángulos de Riemann sobre f(x) = 4 - x^2 en [-1, 2]", fontsize=13)
plt.tight_layout()

out_rectangulos = os.path.join(carpeta_salida, "rectangulos_riemann.png")
plt.savefig(out_rectangulos, dpi=300)
plt.close()

print("Listo! Imágenes guardadas en:")
print(" -", out_convergencia)
print(" -", out_rectangulos) 