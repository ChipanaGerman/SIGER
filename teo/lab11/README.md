# SIGER — Entregables de Práctica de Laboratorio N.° 11 (`teo/lab11/`)

**Curso:** Tecnología de Objetos (Tema 19: Proyecto de Investigación Formativa II: implementación, experimentación y comunicación)  
**Escuela:** Escuela Profesional de Ingeniería de Sistemas — Universidad Nacional de San Agustín de Arequipa (UNSA)  
**Fecha:** 10 de diciembre de 2026  
**Repositorio:** https://github.com/ChipanaGerman/SIGER  

## 👥 Integrantes del Equipo
- **German Arturo Chipana Jeronimo** (`gchipanaj@unsa.edu.pe`)
- **Leonardo Juan Jose Baca Calsin** (`lbacac@unsa.edu.pe`)
- **Giovanni Patrick Mejia Rondan** (`gmejiar@unsa.edu.pe`)
- **Renato Xavier Ponce Llerena** (`rponcel@unsa.edu.pe`)

## 📁 Contenido de `teo/lab11/`
- `SIGER_Lab11_Informe.docx` — Informe final de investigación formativa II (método experimental, POO avanzada, 5 patrones GoF con problema/participantes/diagrama/código/beneficio/costo, concurrencia medida, 2 mejoras aplicadas con efecto comprobado, análisis de preguntas, limitaciones y referencias).
- `SIGER_Manual_Usuario.pdf` — Manual de Usuario paso a paso en formato PDF (instalación, operación del Cockpit, caso volumen/plumas, flota aérea de drones, atajos, exportación CSV y JSON).
- `SIGER_Memoria_Descriptiva.pdf` — Memoria Descriptiva técnica en formato PDF (arquitectura física, especificaciones de clases, rutas OSRM, compilación y pruebas).
- `presentacion_lab11.html` — Presentación web interactiva final de Lab 11 (10 slides con resultados experimentales y mejoras).
- `Guion_Video_Lab11_2Personas.md` — Guión de video / exposición final para 2 personas (9 min exactos).
- `matriz_trazabilidad_final.csv` — Matriz final completa de trazabilidad (`RF-01..RF-10`, `RNF-01..RNF-03`).
- `reporte_pruebas_mediciones.md` — Reporte consolidado de pruebas CTest (`119/119`), auditoría estática y resultados sobre las 870 rutas OSRM.
- `datos/` — Tablas CSV y JSON crudas generadas por `scripts/experimento_lab11.py`.
- `diagrams/` — Gráficos experimentales y mapa de patrones en PNG.
- **Presentación y Paper complementarios:** `../../docs/presentacion/presentacion_siger.html` y `../../docs/ieee/SIGER_Paper_IEEE.pdf`.

## 🧪 Reproducción Completa (Compilación, Pruebas y Experimento)
```powershell
cmake -S . -B build -G Ninja
cmake --build build
ctest --test-dir build --output-on-failure
python scripts/experimento_lab11.py
.\build\SIGER.exe
```
