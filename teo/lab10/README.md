# SIGER — Entregables de Práctica de Laboratorio N.° 10 (`teo/lab10/`)

**Curso:** Tecnología de Objetos (Tema 18: Proyecto de Investigación Formativa I: formulación, diseño y prototipo MVC)  
**Escuela:** Escuela Profesional de Ingeniería de Sistemas — Universidad Nacional de San Agustín de Arequipa (UNSA)  
**Fecha:** 10 de diciembre de 2026  
**Repositorio:** https://github.com/ChipanaGerman/SIGER  

## 👥 Integrantes del Equipo
- **German Arturo Chipana Jeronimo** (`gchipanaj@unsa.edu.pe`)
- **Leonardo Juan Jose Baca Calsin** (`lbacac@unsa.edu.pe`)
- **Giovanni Patrick Mejia Rondan** (`gmejiar@unsa.edu.pe`)
- **Renato Xavier Ponce Llerena** (`rponcel@unsa.edu.pe`)

## 🛠️ Versiones de Software Verificadas
- **Estándar de Lenguaje:** C++17 (`CMAKE_CXX_STANDARD 17`, justificado por compatibilidad ABI con Qt 6.12 MinGW-w64)
- **Compilador:** MinGW-w64 GCC `13.1.0` (`x86_64-posix-seh-rev1`)
- **Framework GUI:** Qt `6.12.0` (`Core`, `Widgets`, `Charts`)
- **Build System:** CMake `4.1.0` + Ninja `1.12.1` (compilación fuera del árbol en `build/`)
- **Control de Versiones:** Git `2.49.0.windows.1`

## 📁 Contenido de `teo/lab10/`
- `SIGER_Lab10_Informe.docx` — Informe técnico completo del Laboratorio 10 en formato Microsoft Word (protocolo, matriz de 6 antecedentes, requerimientos y criterios de aceptación, trazabilidad, diseño POO/MVC, patrones candidatos, incremento funcional, análisis de preguntas, riesgos, decisiones, licencias, cronograma y referencias).
- `presentacion_lab10.html` — Presentación web interactiva (8 slides para exposición de 7 minutos).
- `Guion_Video_Lab10_2Personas.md` — Guión de video / exposición para 2 personas (7 min exactos).
- `matriz_trazabilidad.csv` — Matriz inicial de trazabilidad (`Objetivo / Pregunta ↔ Requerimiento ↔ Clase ↔ Prueba ↔ Indicador`).
- `diagrams/` — Fuentes `.puml` y diagramas PNG de Clases, Arquitectura MVC y Cronograma.

## 🚀 Reproducción del Incremento Funcional MVC (Fuera del Árbol)
```powershell
cmake -S . -B build -G Ninja
cmake --build build
ctest --test-dir build --output-on-failure
.\build\SIGER.exe
```

## ⚖️ Licencias
- **Código fuente propio SIGER:** Licencia MIT (`../../LICENSE`).
- **Qt 6.12.0:** LGPLv3 / GPLv3 (enlace dinámico en tiempo de ejecución).
- **Datos geoespaciales OSRM / OpenStreetMap:** ODbL 1.0 (caché local offline `resources/rutas_arequipa.json`).
