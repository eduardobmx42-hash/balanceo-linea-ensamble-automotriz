# Balanceo y Sistematización de Línea de Ensamble Automotriz

Herramienta analítica desarrollada en Python y Java para evaluar tiempos de ciclo, calcular el *Takt Time* y detectar cuellos de botella en una línea de ensamble automotriz de 10 estaciones.

## Parámetros Evaluados
* **Tiempo disponible por turno:** 505 minutos efectivos
* **Demanda objetivo:** 30 unidades/turno
* **Takt Time calculado:** 16.83 minutos/unidad

## Resultados Principales
* **Cuellos de botella detectados:** Estación 5 (Tren Motriz: 24.1 min), Estación 4 (Motor: 22.4 min) y Estación 7 (Neumáticos: 19.5 min).
* **Capacidad real inicial:** 20.95 unidades/turno (déficit de 9.05 unidades).
* **Eficiencia de balanceo:** 67.30%.

![Gráfica de Balanceo de Línea](grafica_balanceo_linea.png)
