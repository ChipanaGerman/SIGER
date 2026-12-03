# 📘 GUÍA MAESTRA DE SUSTENTACIÓN — SIGER (Edición Final con Mejoras)
## Todo lo que necesitas saber, entender y dominar para sacar 20
**Estudiante:** German Arturo Chipana Jeronimo  
**Proyecto:** SIGER (Sistema Integrado de Gestión y Simulación de Entregas Rápidas)  
**Curso:** Tecnología de Objetos — UNSA, 2026  

---

# 🧠 1. ¿Qué es SIGER en palabras sencillas?

Imagina una mezcla entre **PedidosYa / Uber Eats** y un **simulador de tráfico y despacho aéreo-terrestre en tiempo real**, construido desde cero en **C++17 y Qt6**, funcionando sobre el **mapa real de la ciudad de Arequipa**.

### ¿Qué hace exactamente?
1. Tú registras pedidos de entrega (o presionas un botón para que se cree un lote automático). Cada pedido tiene un origen en Arequipa (ej. *Plaza de Armas*), un destino (ej. *Mall Aventura Porongoche*), un **peso en kilogramos**, un **volumen en metros cúbicos ($\text{m}^3$)** y un tipo (**Estándar** o **Frágil**).
2. El sistema calcula automáticamente la **tarifa en Soles** (usando **peso facturable**, que considera tanto el peso real como el volumen ocupado), la **distancia real por calles** (no una línea recta imaginaria, sino doblando esquinas reales con OpenStreetMap) y **sugiere el vehículo óptimo**.
3. Cuando le das a **Iniciar Simulación**, se despiertan **6 agentes repartidores** en segundo plano (**1 Dron Aéreo, 2 Motos, 2 Autos y 1 Camión**). Cada repartidor es un **hilo independiente de tu computadora (`std::thread`)**.
4. Los repartidores toman pedidos compatibles tanto en **peso** como en **volumen** con su vehículo, salen a operar en el mapa visual (los drones vuelan sin sufrir tráfico a $80\text{ km/h}$, mientras motos, autos y camiones responden al nivel de congestión vial que elijas), y al llegar lanzan un pulso de luz en el destino mientras se acumulan estadísticas en tiempo real.

---

# ✨ 2. LAS 2 GRANDES MEJORAS IMPLEMENTADAS (Retroalimentación de la Docente)

En la primera revisión frente a la profesora, nos dio **dos recomendaciones clave**. Implementarlas no solo mejoró el sistema, sino que te da **oro puro para tu defensa**, porque demuestran que la arquitectura que construyeron realmente soporta cambios del mundo real:

## Mejora 1: Control de Volumen ($\text{m}^3$) y el "Caso de las Plumas"
* **¿Qué dijo la profesora?**  
  *"Una moto puede aguantar 15 kg en peso, pero si alguien quiere mandar 15 kg de plumas, el volumen es enorme y no entra en la mochila de la moto. Hay que considerar el volumen para elegir otro vehículo."*
* **¿Cómo lo resolvimos en SIGER?**  
  Cada vehículo ahora tiene **dos límites simultáneos**: **peso máximo (kg)** y **volumen máximo ($\text{m}^3$)**.

| Vehículo | Peso Máx. | Volumen Máx. | Equivalente Real |
|---| :---: | :---: | :--- |
| 🛸 **Dron** | $\le 3.0\text{ kg}$ | $\le 0.008\text{ m}^3$ ($8\text{ L}$) | Compartimento aerodinámico para vacunas / muestras |
| 🏍️ **Moto** | $\le 15.0\text{ kg}$ | $\le 0.040\text{ m}^3$ ($40\text{ L}$) | Mochila térmica estándar de repartidor |
| 🚗 **Auto** | $\le 100.0\text{ kg}$ | $\le 0.400\text{ m}^3$ ($400\text{ L}$) | Maletera y cabina de auto sedán |
| 🚚 **Camión** | $\le 2000.0\text{ kg}$ | $\le 8.000\text{ m}^3$ ($8000\text{ L}$) | Furgón cerrado de carga pesada |

* **¿Qué pasa con el ejemplo de 15 kg de plumas?**
  1. Un paquete de $15.0\text{ kg}$ de plumas ocupa aproximadamente **$0.180\text{ m}^3$** ($180\text{ litros}$).
  2. Aunque por peso cumpliría justo con el tope de la Moto ($15\text{ kg} \le 15\text{ kg}$), por volumen la rebasa más de cuatro veces ($0.180 > 0.040\text{ m}^3$).
  3. El método sobrecargado `Vehiculo::puedeCargar(pesoKg, volumenM3)` lo **rechaza para la Moto**, y `Pedido::getTipoVehiculoRequerido()` lo deriva automáticamente a un **Auto** ($0.180 \le 0.400\text{ m}^3$).
* **Peso Facturable en Tarifas (como DHL / FedEx):**  
  En logística real, si llevas algo muy grande pero liviano, ocupas espacio del vehículo. Por eso en `Pedido` y `FormPedido` calculamos:
  $$\text{pesoFacturable} = \max(\text{pesoKg},\; \text{volumenM3} \times 200.0)$$
  Así se cobra de forma justa al patrón **Strategy**.

## Mejora 2: Extensión a Flota Aérea con Drones (`Dron` y `DronFactory`)
* **¿Qué dijo la profesora?**  
  *"También sería bueno que el sistema pueda extenderse para soportar entregas con Drones."*
* **¿Cómo lo resolvimos demostrando el Principio Open-Closed (OCP)?**  
  1. Creamos la clase [`src/model/Dron.h`](file:///c:/Users/User/German_UNSA/TERCER_ANIO/B/TECNOLOGIA_OBJETOS/TRABAJO_FINAL/SIGER/src/model/Dron.h) / [`Dron.cpp`](file:///c:/Users/User/German_UNSA/TERCER_ANIO/B/TECNOLOGIA_OBJETOS/TRABAJO_FINAL/SIGER/src/model/Dron.cpp) heredando de `Vehiculo` **sin romper ni reescribir** `Moto`, `Auto` ni `Camion`.
  2. Añadimos `DronFactory` al patrón **Factory Method** y lo registramos en `FactoriaVehiculos`.
  3. **Comportamiento propio del Dron:**
     * **Capacidad:** hasta $3.0\text{ kg}$ y $0.008\text{ m}^3$.
     * **Velocidad aérea:** $80\text{ km/h}$ (más rápido que moto, auto y camión).
     * **Telemetría propia:** altitud de crucero (`80.0 m`) y nivel de batería (`0–100%`).
     * **Inmune al tráfico terrestre:** en `SimuladorEntregas.cpp` y `MapaView.cpp`, si el vehículo es `"Dron"`, su factor de tráfico se fija en `1.0` aunque pongas la ciudad en *Hora Punta (1.6x)*.
     * **Visualización en Mapa:** ícono `🛸` y ruta de color **Cyan Neón (`#00E5FF`)**.
     * **Sugerencia inteligente en el formulario:** si registras un paquete **Frágil** ultraligero ($\le 3.0\text{ kg}$ y $\le 0.008\text{ m}^3$), `FormPedido` sugiere automáticamente el **Dron Aéreo**.

---

# 🔄 3. El viaje de un pedido: ¿Cómo funciona todo por dentro?

Para que lo entiendas como una película, este es el viaje de un pedido desde que nace hasta que se entrega:

```
[Usuario / Lote Demo] (Ingresa peso kg + volumen m³)
       │ 
       ▼ (1. Registra pedido)
[PedidoController] ──> Crea Paquete (con volumen) y calcula peso facturable + Strategy
       │
       ▼ (2. Guarda y encola)
[GestorPedidos] ──> Guarda en Repositorio<Pedido> y mete a la Cola<T>
       │
       ▼ (3. Avisa con campanita: notify_all)
[SimuladorEntregas] (Monitor Multihilo: 6 Hilos Activos)
       │
       ├─► [Hilo Dron 1]   (Evalúa <= 3kg, <= 0.008m³; ¡sin tráfico!)
       ├─► [Hilo Moto 1/2] (Evalúa <= 15kg, <= 0.04m³ — rechaza 15kg plumas)
       ├─► [Hilo Auto 1/2] (Evalúa <= 100kg, <= 0.40m³ — ¡acepta 15kg plumas!)
       └─► [Hilo Camión 1] (Evalúa <= 2000kg, <= 8.00m³)
       │
       ▼ (4. Obtiene ruta de Arequipa)
[ServicioRutas (Singleton OSRM)] ──> Da los waypoints (curva por curva)
       │
       ▼ (5. Notifica eventos al Observer)
[MapaView & FlotaView] ──> Pintan ruta (Cyan para Dron, Celeste Moto, Naranja Auto, Púrpura Camión)
       │
       ▼ (6. Llega a destino)
[Efecto Ripple & Estadísticas] ──> Onda expansiva, suma Soles y cede el turno (50 ms)
```

### Paso a paso detallado:
1. **Nacimiento:** Se crea un `Pedido` con ID (ej. `PED-501`), origen, destino, peso y volumen (`m³`).
2. **Cálculo de precio:** Antes de guardarlo, se calcula el **peso facturable** $\max(\text{peso}, \text{volumen} \times 200)$ y el patrón **Strategy** evalúa si corresponde tarifa Estándar, Frágil o Pesada, calculando el precio exacto en Soles.
3. **A la cola de espera:** El pedido entra a nuestra estructura genérica propia: `Cola<std::shared_ptr<Pedido>>`.
4. **Despertar a la flota:** El simulador ejecuta `m_condVar.notify_all()`. Esto despierta a los **6 hilos** de los repartidores que estaban durmiendo sin gastar CPU.
5. **Selección inteligente (Peso + Volumen):** Cada hilo le pregunta a la cola con una función lambda: `p->esCompatibleCon(tipoVehiculo, capVehiculoKg, capVehiculoVol)`. Si es un cargamento de 15 kg de plumas ($0.18\text{ m}^3$), las motos dicen *"no me cabe el volumen"* y lo dejan pasar para que un **Auto** lo tome limpiamente.
6. **En ruta:** El agente ganador consulta al **Singleton `ServicioRutas`** (870 rutas reales precalculadas de Arequipa), pasa a estado `EN_CAMINO` y avanza durante el tiempo correspondiente a su velocidad (si es **Dron**, ignora el multiplicador de tráfico vial).
7. **Reflejo en pantalla:** El modelo grita *"¡El pedido avanzó!"* mediante el patrón **Observer**. La vista de Qt (`MapaView` / `FlotaView` / `DashboardView`) escucha ese aviso y dibuja el vehículo moviéndose y las 11 columnas de la tabla (incluyendo la columna **Volumen**).
8. **Llegada y justicia:** Al llegar, el agente marca `COMPLETADO`, se dispara la onda expansiva en el mapa y hace una pausa cooperativa de **50 ms** para que todos los compañeros de la misma categoría tengan oportunidad justa de tomar el siguiente pedido.

---

# 📁 4. Mapa del tesoro: Archivos más importantes

El proyecto cuenta ahora con **59 archivos fuente/test** (`.h` y `.cpp`, más de **6,200 líneas** de C++17). Estos son los **12 archivos clave** que sostienen todo:

| Archivo | ¿Qué hace en cristiano? | Capa |
|---|---|:---:|
| `src/model/Vehiculo.h/.cpp` | Clase abstracta padre de `Dron`, `Moto`, `Auto` y `Camion`. Define `puedeCargar(peso, volumen)` y virtuales puros. | Modelo |
| `src/model/Dron.h/.cpp` | **NUEVO:** Vehículo aéreo autónomo ($3\text{ kg}$, $0.008\text{ m}^3$, $80\text{ km/h}$, altitud, batería). | Modelo |
| `src/model/VehiculoFactory.h/.cpp` | Patrón **Factory Method** + Registro centralizado `FactoriaVehiculos` (`DronFactory`, `MotoFactory`, `AutoFactory`, `CamionFactory`). | Patrones GoF |
| `src/model/Paquete.h` / `Pedido.h/.cpp` | Guardan peso y **volumen ($\text{m}^3$)**, validan compatibilidad peso+volumen y calculan peso facturable. | Modelo |
| `src/model/Cola.h` | Cola genérica `template <typename T>` protegida con `std::mutex` y búsqueda condicional `extraerSi(predicado)`. | Genéricos / STL |
| `src/model/SimuladorEntregas.cpp` | Cerebro multihilo (6 hilos). Despacha por peso/volumen y exime de congestión vial al `Dron`. | Concurrencia |
| `src/model/ServicioRutas.h/.cpp` | GPS offline (**Singleton**). 30 nodos emblemáticos de Arequipa y 870 rutas reales de OpenStreetMap (OSRM). | Patrones GoF |
| `src/model/Observer.h` | La campanita de notificaciones (`ISubject` e `IObserver` con `std::weak_ptr`). | Patrones GoF |
| `src/controller/PedidoController.cpp` | Intermediario MVC que recibe peso, volumen, origen, destino y registra pedidos. | Controlador |
| `src/view/FormPedido.cpp` | Formulario con SpinBox de **Peso (kg)** y **Volumen ($\text{m}^3$)**; sugiere Dron/Moto/Auto/Camión en vivo. | Vista |
| `src/view/DashboardView.cpp` | Tabla de 11 columnas (incluye **Volumen**) con filtro en tiempo real y exportación CSV para Excel. | Vista |
| `src/view/MapaView.cpp` y `FlotaView.cpp` | Mapa 2D con ruta cyan aérea para Dron `🛸` y panel de 6 tarjetas (`R-101` a `R-106`) mostrando `kg` y `m³`. | Vista |

---

# 🎓 5. Lo referente al curso: Tecnología de Objetos

El jurado evalúa 4 pilares obligatorios. Con las mejoras, tienes **ejemplos reales en vivo** para cada uno:

## Pilar A: POO Avanzada y Principios SOLID
* **Clases Abstractas Puras:** `Vehiculo` y `Paquete` tienen métodos virtuales puros (`= 0`), por lo que está prohibido instanciar un `Vehiculo` genérico; siempre debe ser `Dron`, `Moto`, `Auto` o `Camion`.
* **Polimorfismo Dinámico y Sobrecarga:**
  * *Polimorfismo:* `SimuladorEntregas` trata toda la flota como `Vehiculo`, y en tiempo de ejecución C++ llama a `calcularTiempoEntrega()` o `getTipo()` de `Dron`, `Moto`, `Auto` o `Camion`.
  * *Sobrecarga de métodos:* `puedeCargar(double pesoKg)` convive con `puedeCargar(double pesoKg, double volumenM3)`.
* **Principio Open-Closed (OCP — S**O**LID):**  
  **¡Tu mejor argumento!** Al agregar `Dron`, la clase base `Vehiculo`, `Moto`, `Auto` y `Camion` permanecieron intactas. Solo extendimos la jerarquía y registramos `DronFactory`.
* **Destructores Virtuales y Encapsulamiento:** Destructores `virtual ~Vehiculo() = default;`, atributos `private`/`protected`, getters `const [[nodiscard]]`.

## Pilar B: Los 5 Patrones de Diseño (GoF)
1. **Model-View-Controller (MVC):** Separación estricta entre `model/` (C++ puro sin Qt UI), `view/` (widgets Qt6) y `controller/` (`PedidoController`, `SimulacionController`).
2. **Factory Method + Registry (`VehiculoFactory`):** `FactoriaVehiculos::crear("Dron", ...)` instancia el vehículo sin que `main.cpp` dependa de detalles de ensamblado.
3. **Strategy (`IEstrategiaTarifa`):** Intercambia dinámicamente `TarifaEstandarStrategy`, `TarifaFragilStrategy` y `TarifaPesadaStrategy` usando el **peso facturable** (considerando volumen).
4. **Singleton (`ServicioRutas::instancia()`):** Una única instancia thread-safe (Scott Meyers) en memoria con las 870 rutas de Arequipa.
5. **Observer (`ISubject` / `IObserver`):** Desacopla las notificaciones de los 6 hilos hacia la interfaz mediante `std::weak_ptr` (cero fugas de memoria).

## Pilar C: Programación Genérica y Memoria STL
* **`Cola<T>` y `Repositorio<T, Key>`:** Plantillas propias thread-safe con `std::mutex`, `std::lock_guard`, `std::optional` y predicados lambda (`extraerSi`, `contieneSi`).
* **Punteros Inteligentes:** Cero `new`/`delete` manuales (`std::unique_ptr` en fábricas, `std::shared_ptr` en pedidos/vehículos/hilos, `std::weak_ptr` en observadores).

## Pilar D: Concurrencia y Multihilo
* **Productor-Consumidor con 6 hilos:** `std::condition_variable` para cero consumo ocioso de CPU; `m_condVar.notify_all()` al ingresar un pedido; liberación del `std::unique_lock` antes de viajar; y `hilo.join()` fuera del mutex al detener el simulador para evitar **deadlocks**.

---

# 🌟 6. TU PARTE FUERTE: Lo que tú vas a exponer (German Chipana)

## A. Apertura y Discurso de Mejoras (Slides 1–3)
* **Slide 1 (Portada):** Presenta al equipo y destaca que SIGER está construido en C++17 y Qt6 con 5 patrones GoF, programación genérica, **6 hilos concurrentes** y **119 pruebas unitarias automatizadas (100% exitosas)**.
* **Slide 2 (Problemática y Evolución):** Explica las 2 mejoras tras la retroalimentación:
  > *"Inicialmente evaluábamos solo el peso, pero la logística real también depende del **volumen en $\text{m}^3$** (como transportar 15 kg de plumas, que no entran en una moto aunque el peso sí lo permita) y de nuevas modalidades como **Drones autónomos** para cargas médicas urgentes sin congestión vial. SIGER ahora valida ambas restricciones y despacha flota terrestre y aérea."*
* **Slide 3 (Arquitectura MVC y Métricas):** **59 archivos** C++, **+6,200 líneas**, 30 nodos de Arequipa, 870 rutas OSRM y 119 pruebas en CTest.

## B. TU MOMENTO ESTRELLA: El Live Demo (Slide 10 — Secuencia Exacta)

Sigue esta secuencia paso a paso frente al jurado para lucirte al máximo:

```
[1. Abrir App] ─> [2. Probar Caso "15kg Plumas" en Formulario] ─> [3. Lote Demo (incluye Dron y Plumas)]
                                                                         │
[6. Modo Oscuro Ctrl+D] <─ [5. Cockpit F10 + Hora Punta 1.6x] <─ [4. Iniciar Simulación (Ver Dron vs Tráfico)]
        │
[7. FlotaView (6 tarjetas + m³)] ─> [8. Estadísticas + CSV] ─> [9. Guardar JSON Ctrl+S]
```

### El libreto exacto mientras operas la aplicación:

1. **Presentar la interfaz y el formulario con Volumen:**
   > *"Como ven en pantalla, tenemos el mapa real de Arequipa con 30 puntos clave. En el panel izquierdo de Nuevo Pedido ahora contamos con **Peso (kg)** y **Volumen ($\text{m}^3$)**."*

2. **Demostrar EN VIVO la recomendación de la profesora (15 kg de plumas):**
   * Pon **Peso = `15.0` kg** y **Volumen = `0.010` m³** $\rightarrow$ Muestra que sugiere **Moto**.
   * Ahora cambia **Volumen = `0.180` m³** (sin tocar el peso de 15 kg) $\rightarrow$ **¡Magia! El combo cambia solito a `Auto (hasta 100kg / 0.40m³)`** y la tarifa se recalcula con peso facturable.
   * También prueba poner **Tipo = Frágil**, **Peso = `1.5` kg**, **Volumen = `0.004` m³** $\rightarrow$ Muestra que sugiere automáticamente **`Dron Aéreo (hasta 3kg / 0.008m³)`**.
   > *"Observen esto: con 15 kg y poco volumen sugiere Moto; pero si subo el volumen a 0.18 m³ simulando 15 kg de plumas, automáticamente cambia a Auto y ajusta la tarifa logística por peso facturable. Y si es un paquete frágil ultraligero de 1.5 kg, sugiere el Dron Aéreo."*

3. **Presionar `🎲 Lote Demo...` (elige 15 pedidos para que salgan todos los tipos):**
   > *"Generamos un lote automático que incluye entregas médicas para Dron, motos, autos —incluyendo el cargamento de plumas de alto volumen— y camiones. En la tabla inferior ya pueden ver la nueva columna **Volumen** en $\text{m}^3$."*

4. **Poner Tráfico en `"Hora Punta (1.6x)"` y pulsar `▶ Iniciar Simulación`:**
   > *"Pongo Arequipa en Hora Punta (60% más lento para tierra) e inicio la simulación. Observen dos cosas increíbles en el mapa: primero, el pedido de 15 kg de plumas lo toma un **Auto** naranja, nunca una moto; y segundo, vean el ícono del **Dron 🛸** trazando su ruta en **Cyan brillante** a $80\text{ km/h}$ sin verse frenado por la congestión vehicular."*

5. **Presionar `F10` (Cockpit Unificado) y `Ctrl+D` (Modo Oscuro):**
   > *"Con `F10` dividimos mapa y tabla en simultáneo, y con `Ctrl+D` activamos el modo oscuro para turno nocturno."*

6. **Ir a `"Monitoreo de Flota"`:**
   > *"Ahora supervisamos 6 hilos activos en tiempo real: Carlos y Lucía en Motos (`15 kg | 0.04 m³`), María y Jorge en Autos (`100 kg | 0.40 m³`), Pedro en Camión (`2000 kg | 8.00 m³`) y nuestra nueva tarjeta **🛸 Dron Autónomo (AirExpress)** (`3 kg | 0.008 m³`)."*

7. **Ir a `"Estadísticas"`, mostrar `"Exportar CSV"` y `"Ctrl+S"` (JSON):**
   > *"Podemos exportar el reporte completo a Excel (CSV con la columna Volumen incluida) o guardar toda la sesión en JSON con `Ctrl+S`."*

---

# 🛡️ 7. Banco de Preguntas del Jurado (Incluye Volumen y Drones)

### 1. ¿Cómo implementaron el Dron sin romper lo que ya funcionaba?
* **Tu respuesta:**  
  > *"Aplicando el **Principio Open-Closed (OCP)** y el patrón **Factory Method**. Creamos la clase `Dron` heredando de la clase abstracta `Vehiculo` y su fábrica `DronFactory`, registrándola en `FactoriaVehiculos`. No modificamos ni una línea de `Moto`, `Auto` ni `Camion`. Además, al heredar de `Vehiculo`, el simulador multihilo trató al Dron polimórficamente desde el primer segundo."*

### 2. ¿Cómo aseguran que 15 kg de plumas nunca terminen en una Moto durante la simulación concurrente?
* **Tu respuesta:**  
  > *"La validación es doble: primero en `Pedido::getTipoVehiculoRequerido()`, si el peso supera 15 kg **o** el volumen supera $0.04\text{ m}^3$, requiere `'Auto'`. Segundo, incluso si el pedido fuera flexible, cada hilo en `SimuladorEntregas` llama a `esCompatibleCon(tipoVehiculo, capVehiculoKg, capVehiculoVol)` antes de extraerlo de la cola. Como la moto tiene tope $0.04\text{ m}^3$ y las plumas $0.18\text{ m}^3$, el hilo de la moto devuelve `false` y deja el paquete intacto en la cola hasta que el hilo del Auto lo recoge."*

### 3. ¿Qué pasa si alguien pide un envío grande pero liviano? ¿Le cobran baratísimo?
* **Tu respuesta:**  
  > *"No, implementamos el estándar real de mensajería aérea y courier: el **peso facturable**, tomando el máximo entre el peso físico y el peso volumétrico ($\text{volumen m}^3 \times 200\text{ kg/m}^3$). Así, el patrón Strategy cobra de acuerdo al espacio real que ocupa la carga en el vehículo."*

### 4. ¿Por qué crearon su propia clase `Cola<T>` en vez de usar `std::queue`?
* **Tu respuesta:**  
  > *"Porque `std::queue` no es thread-safe. Nuestra plantilla `Cola<T>` protege todas sus operaciones con `std::mutex` y `std::lock_guard`, y además incorpora `extraerSi(predicado)`, permitiendo que cada hilo tome únicamente el primer pedido compatible con su vehículo (peso y volumen) sin corromper la cola."*

### 5. ¿Por qué usaron `weak_ptr` en el Observer y cómo evitan Deadlocks?
* **Tu respuesta:**  
  > *"`std::weak_ptr` evita ciclos de referencia con las vistas Qt al cerrar ventanas. Y evitamos deadlocks soltando el `std::unique_lock` antes de simular el recorrido del vehículo y ejecutando `hilo.join()` estrictamente fuera del mutex al detener el simulador."*

### 6. ¿Cuántas pruebas automatizadas tienen ahora?
* **Tu respuesta:**  
  > *"Tenemos **119 aserciones unitarias en 3 suites de CTest** que pasan al 100%: `test_dominio` (66 pruebas, incluyendo 9 del caso plumas/volumen y 16 de extensibilidad OCP del Dron), `test_generico` (39 pruebas de `Cola`, `Repositorio`, `Ruta` y Singleton) y `test_threading` (14 pruebas de estrés multihilo)."*

---

# 🚀 8. Comandos rápidos para el Día D

```powershell
# 1. Compilar todo
cmake --build build

# 2. Correr todas las pruebas (¡Muestra las 119 aserciones pasando al 100%!)
.\build\test_dominio.exe
ctest --test-dir build --output-on-failure

# 3. Ejecutar la aplicación SIGER
.\build\SIGER.exe

# 4. Abrir diapositivas y Paper IEEE
Start-Process "docs/presentacion/presentacion_siger.html"
Start-Process "docs/ieee/SIGER_Paper_IEEE.pdf"
```

---

### 💡 Consejo final para German:
Ahora no solo tienes un proyecto sólido en C++17/Qt6; tienes **la historia perfecta de ingeniería de software**: recibiste retroalimentación real (volumen y drones), y gracias al diseño OO con abstracción, polimorfismo y Factory Method pudiste extender el sistema limpiamente y validarlo con pruebas automatizadas. **¡Ese 20 es tuyo!** 🎓
