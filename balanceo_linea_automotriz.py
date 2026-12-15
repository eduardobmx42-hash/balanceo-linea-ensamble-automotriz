import matplotlib.pyplot as plt
import numpy as np

# Parámetros operativos (Turno 9.5 hrs = 505 min efectivos | Meta = 30 unidades)
tiempo_disponible = 505.0
demanda_objetivo = 30
takt_time = tiempo_disponible / demanda_objetivo

estaciones = [
    "E1: Cabina", "E2: Arnés", "E3: Tablero", "E4: Motor", "E5: Tren Motriz",
    "E6: Frenos", "E7: Neumáticos", "E8: Cristales", "E9: Fluidos", "E10: Rev. Final"
]
tiempos_ciclo = [12.5, 14.0, 15.2, 22.4, 24.1, 13.8, 19.5, 15.0, 11.2, 14.5]

# Diagnóstico
cuello_botella = max(tiempos_ciclo)
eficiencia = (sum(tiempos_ciclo) / (len(estaciones) * cuello_botella)) * 100
capacidad = tiempo_disponible / cuello_botella

print(f"Takt Time: {takt_time:.2f} min | Cuello de Botella: {cuello_botella:.2f} min")
print(f"Capacidad Actual: {capacidad:.1f} unidades | Eficiencia: {eficiencia:.2f}%")

# Generación de Gráfica para GitHub
colores = ['#d9534f' if t > takt_time else '#428bca' for t in tiempos_ciclo]
plt.figure(figsize=(10, 5))
barras = plt.bar(estaciones, tiempos_ciclo, color=colores)
plt.axhline(y=takt_time, color='#2ca02c', linestyle='--', linewidth=2, label=f'Takt Time ({takt_time:.2f} min)')

plt.title('Balanceo de Línea de Ensamble Automotriz (10 Estaciones)', fontsize=13, fontweight='bold')
plt.ylabel('Tiempo de Ciclo (minutos)')
plt.xticks(rotation=30, ha='right')
plt.legend()
plt.grid(axis='y', linestyle=':', alpha=0.6)
plt.tight_layout()
plt.savefig('grafica_balanceo_linea.png', dpi=300)
plt.show()
