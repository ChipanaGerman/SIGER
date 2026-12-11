# 🎬 Guión de Video / Exposición — LAB 10 (7 Minutos · 2 Personas)

**Presentación:** [`teo/lab10/presentacion_lab10.html`](presentacion_lab10.html) *(Tecla **`S`** abre Vista de Presentador con cronómetro)*  
**Duración objetivo:** **7 minutos exactos** (`0:00 – 7:00`)

---

## ⏱️ Reparto de Exposición

| Bloque | Slides | Expositor | Tiempo | Acumulado |
| :--- | :---: | :--- | :---: | :---: |
| **Bloque 1:** Portada, Protocolo, Antecedentes/Ética y Requerimientos | **01 – 04** | **Expositor 1** | 3 min 30 s | `0:00 – 3:30` |
| **Bloque 2:** Diagrama de Clases, MVC/Patrones, Incremento MVC + Mini Demo y Gestión Git | **05 – 08** | **Expositor 2** | 3 min 30 s | `3:30 – 7:00` |

---

## 🎙️ BLOQUE 1 — Expositor 1 (`0:00 – 3:30`)

### **Slide 01 — Portada (`0:00 – 0:45` | 45 s)**
> *"Hola profesor/a, somos el equipo de **SIGER** —Sistema Integrado de Gestión y Simulación de Entregas Rápidas— de la Escuela Profesional de Ingeniería de Sistemas de la UNSA.*
> *En este video presentamos los entregables del **Laboratorio N.° 10**: la formulación del problema investigable, el diseño orientado a objetos con arquitectura MVC, nuestros requerimientos con trazabilidad y el incremento funcional desarrollado en **C++17 y Qt 6.12**, organizado bajo la convención **`teo/lab10/`** en GitHub."*

### **Slide 02 — Necesidad, Pregunta y Objetivos (`0:45 – 1:40` | 55 s)**
> *"Partimos de una necesidad real en Arequipa Metropolitana: en empresas locales de reparto de última milla, la asignación manual de pedidos y el cálculo en línea recta generan rutas irreales, vehículos mal asignados y software acoplado.*
> *Nuestra pregunta de investigación **P-1** plantea en qué medida una arquitectura orientada a objetos en C++17 bajo MVC, con jerarquías polimórficas, estructuras genéricas thread-safe y **870 rutas reales OSRM** garantiza asignación exacta, trazabilidad y baja latencia.*
> *Para responderla definimos cuatro objetivos: formular requisitos y antecedentes (**OE-1**), diseñar el dominio polimórfico (**OE-2**), separar estrictamente las capas MVC con patrones pertinentes (**OE-3**) e implementar un incremento funcional compilado en `build/` (**OE-4**)."*

### **Slide 03 — Antecedentes, Indicadores y Ética (`1:40 – 2:35` | 55 s)**
> *"Sistematizamos seis antecedentes clave: Toth & Vigo en ruteo capacitado CVRP, Luxen & Vetter sobre OSRM y OpenStreetMap, Gamma et al. en patrones GoF, Fowler en separación MVC, las C++ Core Guidelines en RAII y Qt 6.12 para interfaces reactivas. Esto reveló la brecha de integrar rutas viales reales con arquitectura limpia en C++.*
> *Definimos cinco indicadores medibles (**IND-01 a IND-05**): 100% de exactitud en capacidad, cero dependencias UI en `src/model/`, latencia MVC menor a 50 ms, cobertura total de las 870 rutas OSRM offline y creación de escenarios de prueba en menos de 10 segundos.*
> *En ética y licencias, todos los datos son sintéticos sobre nodos públicos de Arequipa, con licencia **MIT** propia (`LICENSE`), Qt 6.12 bajo **LGPLv3** y datos OSM bajo **ODbL 1.0**."*

### **Slide 04 — Requerimientos y Trazabilidad (`2:35 – 3:30` | 55 s)**
> *"Especificamos **8 Requerimientos Funcionales (`RF-01` a `RF-08`)** —desde el registro validado de pedidos, polimorfismo de flota, cálculo dinámico de tarifas, rutas OSRM offline, cola y repositorio genéricos, hasta persistencia JSON/CSV— y **5 No Funcionales (`RNF-01` a `RNF-05`)** enfocados en separación MVC, memoria segura RAII, usabilidad, compilación CMake out-of-tree y licencias.*
> *Todos quedan vinculados uno a uno en `matriz_trazabilidad.csv`. Ahora le doy el pase a mi compañero para explicar el diseño POO, la arquitectura MVC y el prototipo."*

---

## 🎙️ BLOQUE 2 — Expositor 2 (`3:30 – 7:00`)

### **Slide 05 — Diseño OO y Diagrama de Clases (`3:30 – 4:25` | 55 s)**
*(Hacer clic en el diagrama si desean mostrar el zoom de las clases)*
> *"Gracias. En el diagrama de clases diseñamos dos jerarquías abstractas puras: **`Vehiculo`** y **`Paquete`**, con métodos virtuales puros y destructores virtuales.*
> *Las subclases (`Moto`, `Auto`, `Camion` y la extensión `Dron`, además de `PaqueteEstandar` y `PaqueteFragil`) implementan sus propias reglas de costo, tiempo y prioridad.*
> *También encapsulamos contenedores genéricos propios —**`Cola<T>`** thread-safe y **`Repositorio<T, Key>`**— y gestionamos toda la memoria mediante **RAII** (`shared_ptr`, `unique_ptr`, `weak_ptr`), con cero `new`/`delete` crudos en el dominio."*

### **Slide 06 — Arquitectura MVC y Patrones Candidatos (`4:25 – 5:20` | 55 s)**
> *"Como muestra el diagrama MVC, la capa **Vista** (`src/view/`) jamás toca el **Modelo** (`src/model/`). La comunicación pasa siempre por **`PedidoController`** y **`SimulacionController`** mediante Signals/Slots de Qt y el contrato `IObserver`.*
> *Tal como pide el Lab 10, identificamos patrones sin forzar su uso: en **Creacionales**, `Factory Method` (`VehiculoFactory`) para crear flota desacoplada y `Singleton` (`ServicioRutas`) para cargar una sola vez los 6.89 MB del JSON OSRM; y en **Estructurales**, `Facade` en `GestorPedidos` y `Adapter` en `ServicioRutas` para traducir el esquema OSRM a `QPointF`."*

### **Slide 07 — Incremento Funcional MVC y Prototipo (`5:20 – 6:15` | 55 s)**
*(Tip para el video: pueden mostrar brevemente `SIGER.exe` registrando 1 pedido desde `FormPedido` hasta la tabla)*
> *"Nuestro incremento funcional recorre el ciclo completo **Vista → Controlador → Modelo → Vista**: el usuario registra un pedido en `FormPedido`, se emite `sigNuevoPedido`, `PedidoController` instancia `Pedido` y llama a `GestorPedidos::registrarPedido()`, el cual lo guarda, encola y notifica vía `IObserver` para pintar instantáneamente la fila en `DashboardView`.*
> *Todo compila fuera del árbol en `build/` con CMake + Ninja y pasa el plan inicial de pruebas en `ctest`."*

### **Slide 08 — Gestión Git, Cronograma y Cierre (`6:15 – 7:00` | 45 s)**
> *"Finalmente, el historial en GitHub refleja más de 33 commits semánticos incrementales desde la configuración CMake inicial (`1d2ecb5`) hasta el paquete completo en **`teo/lab10/`**, incluyendo el informe Word de 12 páginas, fuentes PlantUML, la justificación de C++17 por compatibilidad ABI con Qt 6.12 y el cronograma hasta el Laboratorio 11.*
> *Muchas gracias."*
