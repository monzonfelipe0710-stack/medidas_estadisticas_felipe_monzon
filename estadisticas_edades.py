"""
Trabajo Práctico - Estadística con Edades
Calcula medidas estadísticas y genera visualización de edades de estudiantes.
"""

import numpy as np
from collections import Counter
import matplotlib.pyplot as plt

# ============================================================================
# 1) DATOS
# ============================================================================

# Array con las edades de todos los estudiantes de segundo año
edades = np.array([18, 19, 20, 21, 22, 23, 24, 19, 20, 21, 22, 20, 
                   19, 21, 20, 22, 23, 20, 19, 21, 20, 22, 21, 20, 19])

print("=" * 60)
print("TRABAJO PRÁCTICO - ESTADÍSTICA CON EDADES")
print("=" * 60)

print("\n1) DATOS")
print("-" * 40)
print(f"Array de edades: {edades}")
print(f"Cantidad de estudiantes: {len(edades)}")
print(f"\nTipo de variable: CUANTITATIVA CONTINUA")
print("(Las edades son valores numéricos continuos, medidos en años)")

# ============================================================================
# 2) MEDIDAS ESTADÍSTICAS
# ============================================================================

print("\n2) MEDIDAS ESTADÍSTICAS")
print("-" * 40)

# Media
media = np.mean(edades)
print(f"Media: {media:.2f} años")

# Mediana
mediana = np.median(edades)
print(f"Mediana: {mediana:.2f} años")

# Moda
conteo = Counter(edades)
moda = conteo.most_common(1)[0][0]
print(f"Moda: {moda} años (aparece {conteo[moda]} veces)")

# Varianza (muestral)
varianza = np.var(edades, ddof=1)
print(f"Varianza: {varianza:.2f}")

# Desviación estándar (muestral)
desviacion_std = np.std(edades, ddof=1)
print(f"Desviación estándar: {desviacion_std:.2f} años")

# Rango
rango = np.max(edades) - np.min(edades)
print(f"Rango: {rango} años (de {np.min(edades)} a {np.max(edades)})")

print("\n--- Interpretación ---")
print(f"Media ({media:.2f}) vs Mediana ({mediana:.2f}):")
if abs(media - mediana) < 0.5:
    print("La media y la mediana son similares.")
    print("Esto indica que la distribución es SIMÉTRICA (o casi simétrica).")
    print("No hay sesgo pronunciado hacia valores altos o bajos.")
else:
    print("Hay diferencia entre media y mediana.")
    if media > mediana:
        print("La media es mayor: sesgo hacia la derecha (valores altos).")
    else:
        print("La media es menor: sesgo hacia la izquierda (valores bajos).")

print(f"\nDesviación estándar ({desviacion_std:.2f}):")
print("Nos indica la dispersión de las edades respecto a la media.")
print(f"Un valor de {desviacion_std:.2f} años significa que la mayoría")
print(f"de estudiantes tienen edades entre {media - desviacion_std:.1f} y {media + desviacion_std:.1f} años.")

print(f"\nRango ({rango} años):")
if rango <= 5:
    print("El rango es BAJO: las edades están muy concentradas.")
    print("Hay poca variabilidad entre los estudiantes.")
else:
    print("El rango es ALTO: hay diversidad de edades.")
    print("Existe variabilidad significativa en el grupo.")

# ============================================================================
# 3) PERCENTILES
# ============================================================================

print("\n3) PERCENTILES")
print("-" * 40)

q1 = np.percentile(edades, 25)
q2 = np.percentile(edades, 50)
q3 = np.percentile(edades, 75)

print(f"Percentil 25 (Q1): {q1} años")
print(f"Percentil 50 (Q2): {q2} años")
print(f"Percentil 75 (Q3): {q3} años")

print("\n--- Interpretación ---")
print(f"Q1: El 25% de los alumnos tienen {q1} años o menos.")
print(f"     Por debajo de Q1 están aproximadamente el 25% de los estudiantes.")
print(f"\nQ2: Es igual a la mediana ({q2} años).")
print(f"     Representa el valor central que divide los datos en dos partes iguales.")
print(f"     El 50% de los estudiantes tienen {q2} años o menos.")
print(f"\nQ3: El 75% de los alumnos tienen {q3} años o menos.")
print(f"     Solo el 25% de los estudiantes tienen más de {q3} años.")
print(f"     El 50% central de los datos (IQR) está entre Q1={q1} y Q3={q3} años.")

# ============================================================================
# 4) GRÁFICO - HISTOGRAMA
# ============================================================================

print("\n4) GRÁFICO - HISTOGRAMA")
print("-" * 40)

plt.figure(figsize=(10, 6))
plt.hist(edades, bins=7, edgecolor='black', color='skyblue', alpha=0.7)
plt.title('Distribución de Edades - Estudiantes de Segundo Año', fontsize=14, fontweight='bold')
plt.xlabel('Edad (años)', fontsize=12)
plt.ylabel('Frecuencia (cantidad de estudiantes)', fontsize=12)
plt.axvline(media, color='red', linestyle='--', linewidth=2, label=f'Media = {media:.1f}')
plt.axvline(mediana, color='green', linestyle='--', linewidth=2, label=f'Mediana = {mediana:.1f}')
plt.axvline(moda, color='orange', linestyle='--', linewidth=2, label=f'Moda = {moda}')
plt.legend()
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('grafico_edades.png', dpi=150, bbox_inches='tight')
print("Histograma guardado como 'grafico_edades.png'")

print("\n--- Interpretación del Histograma ---")
print("La mayoría de las edades se concentran en el rango de 19-21 años.")
print("El valor más frecuente es 20 años (moda).")
print("La distribución es aproximadamente simétrica, centrada en 20-21 años.")

print("\n" + "=" * 60)
print("FIN DEL TRABAJO PRÁCTICO")
print("=" * 60)
