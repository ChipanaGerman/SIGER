# Reporte de Pruebas y Mediciones Reproducibles — SIGER (Lab 11)

**Fecha de ejecución:** 10 de diciembre de 2026  
**Script generador:** [`scripts/experimento_lab11.py`](../../scripts/experimento_lab11.py)  
**Datos crudos exportados:** `teo/lab11/datos/benchmark_ctest.csv`, `auditoria_calidad_codigo.csv`, `experimento_flota_trafico.csv`, `resumen_experimento.json`

---

## 1. Benchmark Repetido de Pruebas Unitarias (N = 5 ejecuciones por suite)

| Suite | Aserciones Aprobadas | Fallidas | Media (ms) | Desv. Est. (ms) | Mínimo (ms) | Máximo (ms) |
|---| :---: | :---: | :---: | :---: | :---: | :---: |
| `test_dominio` | **66 / 66** | 0 | 37.97 ms | 20.25 ms | 26.74 ms | 73.95 ms |
| `test_generico` | **39 / 39** | 0 | 188.71 ms | 10.24 ms | 179.18 ms | 204.54 ms |
| `test_threading` | **14 / 14** | 0 | 712.20 ms | 12.01 ms | 699.90 ms | 727.87 ms |
| **Total Global** | **119 / 119 (100%)** | **0** | **938.88 ms** | — | — | — |

---

## 2. Auditoría Cuantitativa de Calidad Interna (`src/` y `tests/`)

| Métrica Estática Auditada | Valor Medido | Interpretación de Calidad |
|---| :---: | :--- |
| Archivos fuente y prueba (`.h` / `.cpp`) | **59** (`56 src` + `3 tests`) | Modularización equilibrada por capas MVC |
| Líneas totales en `src/` y `tests/` | **7,321** | Escala completa de prototipo funcional |
| Includes de Qt Widgets/Charts en `src/model/` | **0** | Bajo acoplamiento; Modelo 100% independiente de GUI |
| Operadores `new` / `delete` crudos en `src/model/` | **0 / 0** | Gestión RAII estricta; cero fugas de memoria |
| Referencias a Smart Pointers (`shared` / `unique` / `weak`) | **97 / 4 / 8** | Propiedad compartida, exclusiva y observadores sin ciclos |
| Primitivas de sincronización (`mutex` / `cond_var` / `atomic`) | **23 / 1 / 14** | Control formal de carreras de datos y conteo lock-free |
| Retornos seguros con `std::optional` | **13** | Manejo explícito de vacíos sin punteros nulos |

---

## 3. Experimento Controlado sobre 870 Rutas OSRM de Arequipa

- **Distancia promedio real por calles:** `4.924 km` (rango `0.259 km` – `19.241 km`)
- **Waypoints promedio por ruta:** `159.58` puntos (máximo `609` puntos)
- **Tiempo promedio de recorrido (Dron exento de tráfico vs. Flota terrestre):**
  - **Fluido (1.0x):** Dron `3.69 min` · Moto `4.92 min` · Auto `5.91 min` · Camión `7.39 min`
  - **Moderado (1.25x):** Dron `3.69 min` · Moto `6.16 min` · Auto `7.39 min` · Camión `9.23 min`
  - **Hora Punta (1.6x):** Dron `3.69 min` · Moto `7.88 min` · Auto `9.45 min` · Camión `11.82 min`
  - **Ganancia en Hora Punta:** El Dron mantiene `3.69 min` constantes, reduciendo en **53.2%** el tiempo frente a Moto y **60.9%** frente a Auto.
