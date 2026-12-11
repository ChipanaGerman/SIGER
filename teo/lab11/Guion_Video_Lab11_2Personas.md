# 🎬 Guión de Video / Exposición Final — LAB 11 (9 Minutos · 2 Personas)

**Presentación:** [`teo/lab11/presentacion_lab11.html`](presentacion_lab11.html) *(Tecla **`S`** abre Vista de Presentador con cronómetro)*  
**Duración objetivo:** **9 minutos exactos** (`0:00 – 9:00`, ideal para explicar resultados + demostración reproducible en video)

---

## ⏱️ Reparto de Exposición

| Bloque | Slides | Expositor | Tiempo | Acumulado |
| :--- | :---: | :--- | :---: | :---: |
| **Bloque 1:** Portada, Método Experimental, POO/RAII, 5 Patrones GoF y Concurrencia | **01 – 05** | **Expositor 1** | 4 min 15 s | `0:00 – 4:15` |
| **Bloque 2:** Experimentos OSRM/CTest, 2 Mejoras Comprobadas, Demo + PDFs y Conclusiones | **06 – 10** | **Expositor 2** | 4 min 45 s | `4:15 – 9:00` |

---

## 🎙️ BLOQUE 1 — Expositor 1 (`0:00 – 4:15`)

### **Slide 01 — Portada Lab 11 (`0:00 – 0:45` | 45 s)**
> *"Hola profesor/a, somos el equipo de **SIGER** de Ingeniería de Sistemas de la UNSA. En este video presentamos los resultados finales del **Laboratorio N.° 11 (versión `v2.0.0`)**.*
> *Tras formular la arquitectura MVC en el Lab 10, completamos la implementación, ejecutamos experimentos controlados sobre las **870 rutas reales de Arequipa**, auditamos la calidad interna del código y validamos **119 de 119 aserciones** en CTest."*

### **Slide 02 — Diseño Experimental y Protocolo Reproducible (`0:45 – 1:35` | 50 s)**
> *"Para responder empíricamente a nuestra pregunta de investigación **P-1**, diseñamos un protocolo reproducible automatizado en `scripts/experimento_lab11.py` con tres frentes:*
> *Primero, comparar el tiempo de recorrido de nuestra flota terrestre contra el nuevo **Dron aéreo** sobre las 870 rutas OSRM bajo tráfico Fluido (1.0x), Moderado (1.25x) y Hora Punta (1.6x).*
> *Segundo, medir `test_dominio`, `test_generico` y `test_threading` con **5 repeticiones** para obtener medias y desviación estándar.*
> *Y tercero, realizar una auditoría estática cuantitativa sobre los 59 archivos de código."*

### **Slide 03 — POO Avanzada, Templates, Sobrecarga y Errores (`1:35 – 2:25` | 50 s)**
> *"En POO avanzada, `Vehiculo` y `Paquete` implementan polimorfismo dinámico completo. La auditoría estática confirma **cero `new` y cero `delete` crudos** en todo `src/model/`, gestionando la memoria con 97 referencias a `shared_ptr`, 4 `unique_ptr` y 8 `weak_ptr`.*
> *Además usamos tres templates propios (`Cola<T>`, `Repositorio<T, Key>`, `Ruta<CoordType>`), lambdas pertinentes en `extraerSi` y búsqueda funcional, la **sobrecarga natural del operador `<<`** en `Ruta.h` y recuperación segura ante errores mediante 13 retornos con `std::optional`, `invalid_argument` y `try/catch`."*

### **Slide 04 — 5 Patrones GoF: Beneficio vs. Costo (`2:25 – 3:20` | 55 s)**
> *"Aplicamos cinco patrones GoF cubriendo todas las categorías exigidas, evaluando tanto sus beneficios como sus costos:*
> *En **Creacionales**, `Factory Method` permitió agregar `DronFactory` bajo Open-Closed a costa de una clase fábrica por tipo, y `Singleton` cargó una sola vez los 6.89 MB del JSON OSRM.*
> *En **Estructurales**, `Facade` (`GestorPedidos`) simplifica la API del controlador y `Adapter` (`ServicioRutas`) aísla el formato externo OSRM hacia `QPointF`.*
> *Y en **Comportamiento**, `Strategy` calcula tarifas dinámicas con peso facturable y `Observer` actualiza la vista con `weak_ptr` manteniendo cero acoplamiento UI en el Modelo."*

### **Slide 05 — Concurrencia en 6 Hilos y Control de Carreras (`3:20 – 4:15` | 55 s)**
> *"En concurrencia, `SimuladorEntregas` ejecuta **6 hilos consumidores independientes**: 1 Dron, 2 Motos, 2 Autos y 1 Camión, sincronizados con 23 mutexes, `condition_variable` y 14 contadores `std::atomic`.*
> *Cada hilo usa `extraerSi` con compatibilidad dual peso/volumen, suelta el `unique_lock` antes de simular el viaje y cede el turno 50 ms (Round-Robin cooperativo) para evitar inanición.*
> *En `test_threading`, 1000 operaciones paralelas en `Cola<T>` y 9 entregas simultáneas completaron con cero pérdidas y cero deadlocks. Doy pase a mi compañero para presentar los resultados experimentales y mejoras."*

---

## 🎙️ BLOQUE 2 — Expositor 2 (`4:15 – 9:00`)

### **Slide 06 — Experimento A: Flota Terrestre vs. Dron (`4:15 – 5:15` | 1 min)**
> *"Gracias. En el Experimento A evaluamos las 870 rutas reales de Arequipa (distancia media de 4.92 km). Como muestra el gráfico comparativo, en tráfico fluido (1.0x) la Moto promedia 4.9 min, Auto 5.9 min y Camión 7.4 min.*
> *Sin embargo, al pasar a **Hora Punta (1.6x)** la flota terrestre se retrasa a 7.9 min en Moto, 9.5 min en Auto y 11.8 min en Camión, mientras el **Dron aéreo (80 km/h)** —exento de congestión vial— mantiene **3.69 minutos constantes**, reduciendo en **53.2%** el tiempo frente a Moto y **60.9%** frente a Auto."*

### **Slide 07 — Experimento B: Benchmark CTest y OSRM (`5:15 – 6:05` | 50 s)**
> *"En el Experimento B, la distribución de las 870 rutas OSRM muestra trayectorias desde 0.26 km hasta 19.24 km con un promedio de 159.6 waypoints calle por calle.*
> *Al ejecutar las suites CTest durante 5 repeticiones independientes, obtuvimos **100% de éxito en todas las corridas**: `test_dominio` (66/66) en 38 ms, `test_generico` (39/39) en 189 ms y `test_threading` (14/14) en 712 ms, sumando **119 aserciones en menos de un segundo**."*

### **Slide 08 — Auditoría de Calidad y 2 Mejoras Comprobadas (`6:05 – 7:05` | 1 min)**
> *"Al auditar cohesión, acoplamiento, modificabilidad y comprobabilidad confirmamos **0 includes de Qt Widgets** en `src/model/`. Además aplicamos **dos mejoras mayores** tras revisión docente:*
> *Primero (**commit `050f6ea`**): incorporamos capacidad volumétrica en **$\text{m}^3$** y **peso facturable**, resolviendo el caso de **15 kg de plumas ($0.18\text{ m}^3$)** que la Moto rechaza ($0.04\text{ m}^3$) y se deriva automáticamente al Auto ($0.40\text{ m}^3$), comprobado con 9 nuevas aserciones.*
> *Segundo (**commit `36e4706`**): extendimos el dominio con **`Dron`** y **`DronFactory`** respetando Open-Closed sin tocar las clases previas, sumando 16 nuevas aserciones y subiendo de 94 a **119 pruebas totales** con cero regresiones."*

### **Slide 09 — Demostración Reproducible y Documentación PDF (`7:05 – 8:15` | 1 min 10 s)**
*(Ideal mostrar en pantalla `.\build\SIGER.exe` por 30–40 segundos o mostrar las capturas + comando `ctest`)*
> *"Para demostrar reproducibilidad, en `SIGER.exe` podemos ingresar 15 kg con 0.18 $\text{m}^3$ viendo cómo el formulario cambia automáticamente de Moto a Auto, generar un Lote Demo en Hora Punta 1.6x, observar al **Dron 🛸** trazando su ruta en **Cyan** sin retraso de tráfico, alternar el Cockpit con **`F10`**, Modo Oscuro con **`Ctrl+D`** y exportar reportes CSV/JSON.*
> *Asimismo, en `teo/lab11/` entregamos el **Manual de Usuario en PDF**, la **Memoria Descriptiva en PDF**, la matriz de trazabilidad final y los datos crudos CSV."*

### **Slide 10 — Discusión, Limitaciones y Cierre (`8:15 – 9:00` | 45 s)**
> *"Finalmente, reconocemos con rigor científico tres limitaciones: el uso de caché OSRM estática con factor de tráfico global, un modelo simplificado de batería para el Dron sin estaciones físicas de recarga, y mediciones ejecutadas en simulación de escritorio en lugar de campo.*
> *En conclusión, SIGER (`v2.0.0` en GitHub) cumple todos los requisitos del Laboratorio 11 con arquitectura limpia, 5 patrones GoF, concurrencia segura y evidencia experimental reproducible. Muchas gracias."*
