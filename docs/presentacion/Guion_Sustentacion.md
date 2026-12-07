# 🎤 Guión de Sustentación — SIGER
**Sistema Integrado de Gestión y Simulación de Entregas Rápidas**  
**Curso:** Tecnología de Objetos · UNSA — Arequipa, 2026

> [!TIP]
> Tecla **`S`** en la presentación para abrir la **Vista de Presentador** con el guión y el cronómetro.  
> Tecla **`F`** para modo pantalla completa. **`ESC`** para salir del lightbox de imágenes.

---

## 📋 Reparto de Exposición

| Slide | Contenido | Expositor | Tiempo |
|:---:|:---|:---|:---:|
| 01 | Portada y presentación del equipo | **German Arturo Chipana Jeronimo** | ~1 min |
| 02 | Problemática y solución SIGER (Volumen + Drones) | **German Arturo Chipana Jeronimo** | ~1 min |
| 03 | Arquitectura MVC y stack tecnológico | **German Arturo Chipana Jeronimo** | ~1 min |
| 04 | POO Avanzada, Volumen (m³) y Principio Open-Closed | **Leonardo Juan Jose Baca Calsin** | ~1 min |
| 05 | Patrones GoF I: Factory Method & Strategy | **Leonardo Juan Jose Baca Calsin** | ~1.5 min |
| 06 | Programación genérica, Templates y RAII | **Giovanni Patrick Mejia Rondan** | ~1.5 min |
| 07 | Patrones GoF II: Singleton & Observer | **Giovanni Patrick Mejia Rondan** | ~1.5 min |
| 08 | Concurrencia — Modelo Productor/Consumidor | **Renato Xavier Ponce Llerena** | ~1.5 min |
| 09 | Balanceo de carga y prevención de Deadlocks | **Renato Xavier Ponce Llerena** | ~1 min |
| 10 | Live Demo — Cockpit Dashboard, Plumas y Dron | **German Arturo Chipana Jeronimo** | ~2.5 min |
| 11 | Pruebas unitarias (119 aserciones) y calidad | **Todos** | ~1 min |
| 12 | Conclusiones y preguntas | **Todos** | ~1 min |

**⏱ Tiempo total estimado: 15 minutos (exposición + 3-5 min de preguntas)**

---

## 🎙️ Guión Detallado por Integrante

---

### SLIDE 01 — Portada
**Expositor: German Arturo Chipana Jeronimo**

> *"Buenos días / tardes, profesor. Somos el equipo SIGER de la Escuela Profesional de Ingeniería de Sistemas de la UNSA. Presento a mis compañeros: Leonardo Baca, Giovanni Mejia y Renato Ponce.*
>
> *Hoy les presentamos **SIGER**: un Sistema Integrado de Gestión y Simulación de Entregas Rápidas, desarrollado en C++17 con Qt6, que combina concurrencia multihilo real con 6 agentes (terrestres y aéreos), validación logística por peso y volumen (m³), cinco patrones de diseño GoF, plantillas genéricas propias y enrutamiento por calles reales de Arequipa usando OSRM.*
>
> *El proyecto supera las 6,200 líneas de código efectivo e implementa 119 aserciones de pruebas unitarias con una tasa de aprobación del 100%."*

---

### SLIDE 02 — Problemática y Solución
**Expositor: German Arturo Chipana Jeronimo**

> *"El problema que abordamos es la gestión ineficiente de pedidos simultáneos en empresas de delivery urbano en Arequipa.*
>
> *No basta evaluar únicamente el peso en kilogramos: cargas de baja densidad y alto volumen —como trasladar 15 kg de plumas— no caben en la mochila de una moto aunque cumplan en peso. Asimismo, envíos médicos urgentes quedan bloqueados por la congestión vehicular terrestre.*
>
> *SIGER resuelve esto con tres pilares: primero, **asignación automática dual por peso (kg) y volumen (m³)** con tarifa por peso facturable. Segundo, **simulación concurrente en 6 hilos** que incluye **Drones autónomos a 80 km/h exentos de tráfico**, además de Motos, Autos y Camión. Y tercero, **870 rutas viales reales de Arequipa** precalculadas con OSRM en caché local offline."*

---

### SLIDE 03 — Arquitectura MVC
**Expositor: German Arturo Chipana Jeronimo**

> *"La arquitectura del sistema sigue el patrón MVC de forma estricta.*
>
> *El **Modelo** concentra toda la lógica de negocio: la jerarquía `Vehiculo` (incluyendo `Dron`), `Pedido`, `GestorPedidos`, `SimuladorEntregas` con 6 hilos y nuestras estructuras genéricas.*
>
> *Los **Controladores** `PedidoController` y `SimulacionController` traducen las acciones de la interfaz en llamadas al modelo y propagan eventos mediante Signals y Slots de Qt.*
>
> *Las **Vistas** (`MainWindow`, `MapaView`, `DashboardView` de 11 columnas con Volumen, `FormPedido`, `FlotaView` con 6 tarjetas y `EstadisticasView`) renderizan el estado sin acoplarse a la lógica interna.*
>
> *En cifras: 59 archivos fuente y test, 6,249 líneas de código, 30 nodos metropolitanos de Arequipa y 870 rutas viales."*

---

### SLIDE 04 — POO Avanzada, Volumen y Principio Open-Closed
**Expositor: Leonardo Juan Jose Baca Calsin**

> *"Me corresponde presentar la capa de dominio del sistema.*
>
> *Implementamos dos jerarquías polimórficas rigurosas. La clase abstracta `Vehiculo` declara métodos virtuales puros (`calcularCosto`, `getTipo`, `calcularTiempoEntrega`) y ahora encapsula tanto capacidad en peso como **capacidad volumétrica en m³**, mediante el método sobrecargado `puedeCargar(pesoKg, volumenM3)`.*
>
> *Cada subclase define sus límites reales: Moto hasta 15 kg y 0.04 m³, Auto hasta 100 kg y 0.40 m³, Camión hasta 2000 kg y 8.00 m³. Así, un paquete de 15 kg de plumas con 0.18 m³ es rechazado por la Moto y derivado automáticamente al Auto.*
>
> *Además, aplicamos el **Principio Open-Closed (OCP)** extendiendo el dominio con la nueva clase `Dron` (3 kg, 0.008 m³, 80 km/h, altitud 80 m y batería) sin modificar ni romper ninguna clase terrestre existente."*

---

### SLIDE 05 — Factory Method & Strategy
**Expositor: Leonardo Juan Jose Baca Calsin**

> *"Los primeros dos patrones GoF que implementamos son Factory Method y Strategy.*
>
> ***Factory Method + Registry**: la interfaz abstracta `VehiculoFactory` declara `crearVehiculo(...)` devolviendo un `shared_ptr<Vehiculo>`. Al incorporar drones, bastó con crear `DronFactory` y registrarla en `FactoriaVehiculos` junto a `MotoFactory`, `AutoFactory` y `CamionFactory`, manteniendo desacoplado al cliente.*
>
> ***Strategy**: la interfaz `IEstrategiaTarifa` calcula tarifas con `TarifaEstandarStrategy`, `TarifaFragilStrategy` y `TarifaPesadaStrategy`. Como mejora logística, `Pedido` y `FormPedido` evalúan el **peso facturable** (`max(pesoKg, volumenM3 * 200.0)`), asegurando cobros justos cuando un paquete ocupa gran volumen aunque sea ligero."*

---

### SLIDE 06 — Programación Genérica
**Expositor: Giovanni Patrick Mejia Rondan**

> *"Mi responsabilidad fue el módulo de programación genérica y gestión de memoria.*
>
> *Nuestra estructura central es **`Cola<T>`**, un contenedor FIFO genérico thread-safe protegido con `std::mutex` y `std::lock_guard`. Su método `extraerSi(predicado)` recibe una función lambda y extrae solo el primer pedido compatible en peso y volumen con el vehículo que consulta, preservando el orden del resto de la cola.*
>
> *Usamos los tres punteros inteligentes de la STL: `unique_ptr` en el registro de factorías, `shared_ptr` para los pedidos y vehículos compartidos, y `weak_ptr` en la lista de observadores.*
>
> *Resultado: cero llamadas manuales a `new` y `delete` en toda la lógica de negocio."*

---

### SLIDE 07 — Singleton & Observer
**Expositor: Giovanni Patrick Mejia Rondan**

> *"Los otros dos patrones GoF son Singleton y Observer.*
>
> ***Singleton**: `ServicioRutas` carga las 870 rutas de Arequipa en memoria compartida una única vez usando el patrón Scott Meyers de C++17, thread-safe por estándar.*
>
> ***Observer**: `ISubject` mantiene un vector de `std::weak_ptr<IObserver>`. Cuando un pedido cambia de estado, notifica eventos **fuera del mutex** de la lista para prevenir deadlocks anidados y purga automáticamente observadores expirados."*

---

### SLIDE 08 — Concurrencia
**Expositor: Renato Xavier Ponce Llerena**

> *"El módulo de concurrencia implementa el modelo Productor-Consumidor.*
>
> *Los pedidos ingresados desde `FormPedido` o el Lote Demo entran a la `Cola<shared_ptr<Pedido>>`. Del otro lado operan **6 hilos consumidores** independientes (`std::thread`): 1 Dron, 2 Motos, 2 Autos y 1 Camión.*
>
> *Cada hilo espera sin gastar CPU mediante `std::condition_variable::wait_for`, extrae el primer pedido donde `esCompatibleCon(tipo, capKg, capVol)` sea verdadero, libera inmediatamente el mutex y simula la entrega.*
>
> *Como mejora clave del Dron en el simulador, su velocidad aérea es de 80 km/h y su factor de tráfico se fija en `1.0`, por lo que la congestión vial solo afecta a los vehículos terrestres."*

---

### SLIDE 09 — Balanceo y Deadlocks
**Expositor: Renato Xavier Ponce Llerena**

> *"Para evitar inanición y deadlocks aplicamos:*
>
> *1. **Round-Robin cooperativo**: al completar un envío, cada hilo cede el turno durante 50 ms (`sleep_for(50ms)`) para que los demás agentes de la misma categoría procesen pedidos de forma equitativa.*
> *2. **Reglas Anti-Deadlock**: liberar el `unique_lock` antes de simular la ruta, notificar observers fuera del lock, invocar `thread::join()` fuera del mutex al detener la simulación, y escalonar despachos cada 700 ms.*
> *3. En `FlotaView`, las 6 tarjetas (`R-101` a `R-106`) muestran en vivo el avance y la capacidad dual en kg y m³ de cada agente."*

---

### SLIDE 10 — Live Demo
**Expositor: German Arturo Chipana Jeronimo**

**Secuencia de demostración (seguir en orden):**

1. Lanzar `build/SIGER.exe`.
2. **Probar Caso Docente (15 kg de plumas) en `FormPedido`:**
   - Ingresar **Peso = `15.0` kg** y **Volumen = `0.010` m³** → mostrar que sugiere **Moto**.
   - Subir **Volumen a `0.180` m³** → mostrar que automáticamente cambia a **Auto** y recalcula la tarifa por peso facturable.
   - Seleccionar **Tipo = Frágil**, **Peso = `1.5` kg**, **Volumen = `0.004` m³** → mostrar sugerencia automática de **Dron Aéreo**.
3. Presionar **`🎲 Lote Demo`** → seleccionar **15 pedidos** (incluye Dron médico urgente y cargamento de plumas). Señalar la columna **Volumen** en `DashboardView`.
4. Cambiar tráfico a **"Hora Punta (1.6x)"** y pulsar **`▶ Iniciar Simulación`**.
5. Señalar en `MapaView` el **Dron 🛸** volando rápido con trazo **Cyan** sin retraso de tráfico, y al **Auto** llevando las plumas.
6. Presionar **`F10`** (Cockpit Unificado) y **`Ctrl+D`** (Modo Oscuro).
7. Ir a **"Monitoreo de Flota"** (mostrar las **6 tarjetas** con kg y m³).
8. Ir a **"Estadísticas"** y mostrar **Exportar CSV** / **`Ctrl+S`** (JSON con `volumenM3`).

---

### SLIDE 11 — Pruebas Unitarias
**Todos los integrantes**

> *"Implementamos 3 suites automatizadas ejecutadas con CTest:*
>
> - *`test_dominio`: **66 aserciones** (polimorfismo, tarifas Strategy, **9 pruebas del caso 15 kg de plumas/volumen** y **16 pruebas de extensibilidad OCP con Dron**).*
> - *`test_generico`: **39 aserciones** (`Cola<T>`, `Repositorio`, `Ruta`, Singleton).*
> - *`test_threading`: **14 aserciones** de concurrencia, balanceo y parada sin deadlocks.*
>
> *Resultado: **119 de 119 aserciones aprobadas (100%) en 1.92 segundos**."*

---

### SLIDE 12 — Conclusiones
**Todos los integrantes**

> *"SIGER cumple y supera los requerimientos del curso de Tecnología de Objetos. Tras la primera revisión, la arquitectura demostró su flexibilidad real al integrar control volumétrico (m³) y flota aérea de Drones respetando el Principio Open-Closed y validándolo con 119 pruebas unitarias en verde.*
>
> *El repositorio completo está actualizado en `github.com/ChipanaGerman/SIGER`. Estamos listos para sus preguntas."*

---

## ❓ Posibles Preguntas del Jurado y Respuestas Preparadas

| Pregunta | Respuesta |
|:---|:---|
| *"¿Cómo aseguraron que 15 kg de plumas no vayan en moto?"* | Validación dual en `Vehiculo::puedeCargar(pesoKg, volumenM3)` y `Pedido::esCompatibleCon(tipo, capKg, capVol)`. La moto tiene tope `0.04 m³` y las plumas `0.18 m³`, así que la moto las rechaza y el hilo del Auto (`0.40 m³`) las toma. |
| *"¿Cómo implementaron el Dron sin romper el código existente?"* | Mediante **Open-Closed (OCP)** y **Factory Method**: `Dron` hereda de `Vehiculo` y `DronFactory` se registra en `FactoriaVehiculos`, sin alterar `Moto`, `Auto` ni `Camion`. |
| *"¿Cómo cobran si un paquete es liviano pero muy voluminoso?"* | Con el **peso facturable** estándar logístico: `std::max(pesoKg, volumenM3 * 200.0)` pasado al patrón `Strategy`. |
| *"¿Por qué usaron `weak_ptr` en el Observer?"* | Evita referencias circulares Modelo↔Vista y purga automáticamente observadores destruidos. |
| *"¿Cómo garantizan ausencia de race conditions y deadlocks?"* | `Cola<T>` usa `std::mutex` + `lock_guard` (RAII); el simulador suelta el `unique_lock` antes de simular el viaje, notifica observers fuera del lock y hace `join()` fuera del mutex. |
