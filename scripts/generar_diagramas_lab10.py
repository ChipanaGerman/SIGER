# -*- coding: utf-8 -*-
"""
Genera los diagramas PNG de alta resolucion para el Informe de Laboratorio 10 (SIGER):
1. diagrama_clases_lab10.png
2. arquitectura_mvc_lab10.png
3. cronograma_lab10.png
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Polygon

OUT_DIR = os.path.join("teo", "lab10", "diagrams")
os.makedirs(OUT_DIR, exist_ok=True)


def draw_uml_box(ax, x, y, w, h, title, stereotype="", attrs=None, methods=None,
                 header_bg="#1E3A8A", body_bg="#FFFFFF", border="#1E40AF", title_color="#FFFFFF"):
    attrs = attrs or []
    methods = methods or []
    # Contenedor principal
    box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                         facecolor=body_bg, edgecolor=border, linewidth=1.6, zorder=2)
    ax.add_patch(box)

    # Cabecera
    hh = 0.58 if stereotype else 0.42
    hdr = FancyBboxPatch((x, y + h - hh), w, hh, boxstyle="round,pad=0.02,rounding_size=0.08",
                         facecolor=header_bg, edgecolor=border, linewidth=1.4, zorder=3)
    ax.add_patch(hdr)
    # Cubrir esquinas inferiores redondeadas del header
    ax.add_patch(patches.Rectangle((x - 0.02, y + h - hh), w + 0.04, 0.14,
                                   facecolor=header_bg, edgecolor="none", zorder=3))

    if stereotype:
        ax.text(x + w / 2, y + h - 0.17, stereotype, ha="center", va="center",
                fontsize=7.2, color="#DBEAFE", style="italic", family="DejaVu Sans", zorder=4)
        ax.text(x + w / 2, y + h - 0.41, title, ha="center", va="center",
                fontsize=9.2, fontweight="bold", color=title_color, family="DejaVu Sans", zorder=4)
    else:
        ax.text(x + w / 2, y + h - hh / 2, title, ha="center", va="center",
                fontsize=9.2, fontweight="bold", color=title_color, family="DejaVu Sans", zorder=4)

    cur_y = y + h - hh - 0.14
    for a in attrs:
        ax.text(x + 0.10, cur_y, a, ha="left", va="top",
                fontsize=7.1, color="#334155", family="DejaVu Sans Mono", zorder=4)
        cur_y -= 0.19

    if attrs and methods:
        sep_y = cur_y + 0.05
        ax.plot([x + 0.04, x + w - 0.04], [sep_y, sep_y], color="#CBD5E1", lw=1.0, zorder=4)
        cur_y -= 0.10

    for m in methods:
        ax.text(x + 0.10, cur_y, m, ha="left", va="top",
                fontsize=7.1, color="#0F172A", family="DejaVu Sans Mono", zorder=4)
        cur_y -= 0.19


def draw_inheritance_arrow(ax, x1, y1, x2, y2):
    ax.plot([x1, x2], [y1, y2], color="#475569", lw=1.4, zorder=1)
    # Triangulo blanco apuntando a (x2, y2) arriba
    tri = Polygon([[x2, y2], [x2 - 0.12, y2 - 0.20], [x2 + 0.12, y2 - 0.20]],
                  closed=True, facecolor="#FFFFFF", edgecolor="#475569", lw=1.4, zorder=5)
    ax.add_patch(tri)


def draw_arrow(ax, x1, y1, x2, y2, label="", color="#2563EB", ls="-", lw=1.5, rad=0.0):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, linestyle=ls,
                                connectionstyle=f"arc3,rad={rad}", shrinkA=2, shrinkB=2),
                zorder=5)
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mx, my + 0.10, label, ha="center", va="bottom", fontsize=7.5,
                fontweight="bold", color=color,
                bbox=dict(boxstyle="round,pad=0.18", facecolor="#FFFFFF", edgecolor="none", alpha=0.9),
                zorder=6)


def make_class_diagram():
    fig, ax = plt.subplots(figsize=(14, 9.2), dpi=220)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 9.2)
    ax.axis("off")
    fig.patch.set_facecolor("#F8FAFC")

    ax.text(7, 8.92, "SIGER — Diagrama de Clases del Dominio POO y Patrones (Lab 10)",
            ha="center", va="center", fontsize=13.5, fontweight="bold", color="#0F172A")
    ax.text(7, 8.64, "Jerarquías Abstractas, Gestión de Memoria RAII (smart pointers), Templates y Patrones GoF",
            ha="center", va="center", fontsize=9, color="#475569")

    # 1. Vehiculo (Abstracta)
    draw_uml_box(ax, 0.35, 6.05, 4.1, 2.25, "Vehiculo", "<<abstracta>>",
                 attrs=["# m_id, m_placa : string", "# m_capacidadKg, m_velocidadKmh", "# m_capacidadVolumenM3 : double"],
                 methods=["+ calcularCosto(km, kg)* = 0", "+ getTipo()* = 0", "+ calcularTiempoEntrega(km)* = 0", "+ puedeCargar(kg, volM3) : bool"],
                 header_bg="#B45309", border="#B45309")

    # Subclases de Vehiculo (altura suficiente 1.55)
    draw_uml_box(ax, 0.25, 3.60, 1.25, 1.58, "Moto", "",
                 attrs=["15kg / 0.04m³", "60 km/h"],
                 methods=["+ getTipo()", "+ calcCosto()"],
                 header_bg="#1D4ED8", border="#1D4ED8")
    draw_uml_box(ax, 1.62, 3.60, 1.25, 1.58, "Auto", "",
                 attrs=["100kg / 0.40m³", "50 km/h"],
                 methods=["+ getTipo()", "+ calcCosto()"],
                 header_bg="#1D4ED8", border="#1D4ED8")
    draw_uml_box(ax, 2.99, 3.60, 1.32, 1.58, "Camion", "",
                 attrs=["2000kg / 8.0m³", "40 km/h"],
                 methods=["+ getTipo()", "+ calcCosto()"],
                 header_bg="#1D4ED8", border="#1D4ED8")

    # Dron (extensión OCP)
    draw_uml_box(ax, 4.43, 3.60, 1.48, 1.58, "Dron", "<<OCP / Aéreo>>",
                 attrs=["3kg / 0.008m³", "80 km/h · 80m"],
                 methods=["+ getTipo()", "+ calcCosto()"],
                 header_bg="#6D28D9", border="#6D28D9")

    # Herencias a Vehiculo
    for cx in [0.87, 2.24, 3.65, 5.17]:
        ax.plot([cx, cx], [5.18, 5.62], color="#475569", lw=1.3, zorder=1)
    ax.plot([0.87, 5.17], [5.62, 5.62], color="#475569", lw=1.3, zorder=1)
    draw_inheritance_arrow(ax, 2.40, 5.62, 2.40, 6.05)

    # 2. Paquete (Abstracta) y subclases
    draw_uml_box(ax, 6.25, 6.10, 3.35, 2.20, "Paquete", "<<abstracta>>",
                 attrs=["# m_id, m_descripcion", "# m_pesoKg : double", "# m_volumenM3 : double"],
                 methods=["+ getTipo()* = 0", "+ calcularPrioridad()* = 0", "+ requiereManejoEsp()* = 0"],
                 header_bg="#B45309", border="#B45309")
    draw_uml_box(ax, 6.15, 3.85, 1.70, 1.35, "PaqueteEstandar", "",
                 attrs=["- diasEntrega : int"],
                 methods=["+ calcPrioridad()"],
                 header_bg="#0369A1", border="#0369A1")
    draw_uml_box(ax, 8.05, 3.85, 1.70, 1.35, "PaqueteFragil", "",
                 attrs=["- valorAsegurado"],
                 methods=["+ calcPrioridad()"],
                 header_bg="#0369A1", border="#0369A1")

    for cx in [7.00, 8.90]:
        ax.plot([cx, cx], [5.20, 5.65], color="#475569", lw=1.3, zorder=1)
    ax.plot([7.00, 8.90], [5.65, 5.65], color="#475569", lw=1.3, zorder=1)
    draw_inheritance_arrow(ax, 7.95, 5.65, 7.95, 6.10)

    # 3. Pedido & Repartidor
    draw_uml_box(ax, 10.1, 5.85, 3.55, 2.45, "Pedido", "",
                 attrs=["- m_id, m_origen, m_destino", "- m_paquete : shared_ptr<Paquete>", "- m_distanciaKm, m_costoEnvio", "- m_estado : EstadoPedido"],
                 methods=["+ getTipoVehiculoRequerido()", "+ esCompatibleCon(t, kg, m³)", "+ getPrioridad() : int"],
                 header_bg="#0F766E", border="#0F766E")

    draw_uml_box(ax, 0.35, 0.65, 3.55, 2.15, "Repartidor", "",
                 attrs=["- m_id, m_nombre : string", "- m_vehiculo : shared_ptr<Vehiculo>", "- m_estado : EstadoRepartidor"],
                 methods=["+ asignarPedido(ped) : bool", "+ completarPedidoActual()", "+ getTotalCompletadas() : int"],
                 header_bg="#0F766E", border="#0F766E")

    # 4. Templates & Patrones
    draw_uml_box(ax, 4.35, 0.65, 2.95, 2.15, "Cola<T>", "<<Template / Thread-Safe>>",
                 attrs=["- m_mutex : std::mutex", "- m_queue : std::queue<T>"],
                 methods=["+ push(T) / pop()", "+ extraerSi(pred)", "+ contieneSi(pred)"],
                 header_bg="#047857", border="#047857")

    draw_uml_box(ax, 7.70, 0.65, 3.10, 2.15, "GestorPedidos", "<<Facade / ISubject>>",
                 attrs=["- m_repo : Repositorio<Pedido>", "- m_cola : shared_ptr<Cola>", "- m_observers : vector<weak_ptr>"],
                 methods=["+ registrarPedido(ped)", "+ cancelarPedido(id)", "+ notificarObservers()"],
                 header_bg="#1E293B", border="#1E293B")

    draw_uml_box(ax, 11.15, 0.65, 2.50, 2.15, "ServicioRutas", "<<Singleton / Adapter>>",
                 attrs=["- m_rutas : QMap<RutaUrb>", "870 rutas OSRM AQP"],
                 methods=["+ instancia()&", "+ obtenerRuta(o, d)", "+ calcularDistanciaKm()"],
                 header_bg="#991B1B", border="#991B1B")

    draw_uml_box(ax, 11.15, 3.50, 2.50, 1.75, "FactoriaVehiculos", "<<Factory Method>>",
                 attrs=["- s_registro : map<Factory>"],
                 methods=["+ registrar(tipo, fab)", "+ crear(tipo, id, ...)"],
                 header_bg="#B45309", border="#B45309")

    # Relaciones limpias sin cruzar textos
    draw_arrow(ax, 10.1, 7.20, 9.60, 7.20, "usa", color="#0F766E")
    draw_arrow(ax, 2.10, 2.80, 2.10, 3.60, "posee", color="#0F766E")
    draw_arrow(ax, 9.25, 2.80, 10.85, 5.85, "gestiona", color="#1E293B")
    draw_arrow(ax, 7.70, 1.70, 7.30, 1.70, "encola", color="#047857")
    # Curva/ruta ortogonal limpia por el corredor libre y=3.20 hacia Vehiculo
    ax.plot([11.15, 10.95, 10.95, 6.02, 6.02, 4.47], [4.10, 4.10, 3.20, 3.20, 6.45, 6.45],
            color="#B45309", lw=1.6, linestyle="--", zorder=5)
    ax.annotate("", xy=(4.47, 6.45), xytext=(4.70, 6.45),
                arrowprops=dict(arrowstyle="-|>", color="#B45309", lw=1.6), zorder=6)
    ax.text(8.45, 3.23, "instancia Vehiculo", ha="center", va="bottom", fontsize=7.6,
            fontweight="bold", color="#B45309",
            bbox=dict(boxstyle="round,pad=0.18", facecolor="#F8FAFC", edgecolor="none"), zorder=6)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "diagrama_clases_lab10.png"), dpi=220, facecolor="#F8FAFC")
    plt.close(fig)


def make_mvc_diagram():
    fig, ax = plt.subplots(figsize=(13.5, 7.5), dpi=220)
    ax.set_xlim(0, 13.5)
    ax.set_ylim(0, 7.5)
    ax.axis("off")
    fig.patch.set_facecolor("#F8FAFC")

    ax.text(6.75, 7.15, "SIGER — Arquitectura MVC e Incremento Funcional (Lab 10)",
            ha="center", va="center", fontsize=13.5, fontweight="bold", color="#0F172A")
    ax.text(6.75, 6.84, "Flujo desacoplado: Vista (Qt6) ↔ Controlador (Signals/Slots + IObserver) ↔ Modelo (C++17 Puro)",
            ha="center", va="center", fontsize=9.2, color="#475569")

    # Contenedores de capa
    layers = [
        (0.4, 0.7, 3.8, 5.7, "CAPA VISTA (Qt 6.12)", "#EFF6FF", "#2563EB"),
        (4.85, 0.7, 3.8, 5.7, "CAPA CONTROLADOR", "#FFFBEB", "#D97706"),
        (9.3, 0.7, 3.8, 5.7, "CAPA MODELO (C++17 Puro)", "#F0FDF4", "#16A34A"),
    ]
    for lx, ly, lw, lh, ltitle, lbg, lbd in layers:
        panel = FancyBboxPatch((lx, ly), lw, lh, boxstyle="round,pad=0.05,rounding_size=0.15",
                               facecolor=lbg, edgecolor=lbd, linewidth=1.8, zorder=1)
        ax.add_patch(panel)
        ax.text(lx + lw / 2, ly + lh - 0.28, ltitle, ha="center", va="center",
                fontsize=10.5, fontweight="bold", color=lbd, zorder=2)

    # Cajas Vista
    v_items = [
        (0.7, 5.05, 3.2, 0.80, "MainWindow (Cockpit)", "QSplitter F10 · Tema Ctrl+D · JSON", "#1D4ED8"),
        (0.7, 4.00, 3.2, 0.80, "FormPedido", "Registro origen/destino/peso/m³", "#1D4ED8"),
        (0.7, 2.95, 3.2, 0.80, "DashboardView", "Tabla 11 cols · Filtro · CSV", "#1D4ED8"),
        (0.7, 1.90, 3.2, 0.80, "MapaView (2D QGraphics)", "30 nodos AQP · 870 rutas · HUD", "#1D4ED8"),
        (0.7, 0.85, 3.2, 0.80, "FlotaView & Estadisticas", "Tarjetas agentes · QtCharts KPIs", "#1D4ED8"),
    ]
    for x, y, w, h, t, sub, c in v_items:
        draw_uml_box(ax, x, y, w, h, t, attrs=[sub], header_bg=c, border=c)

    # Cajas Controlador
    c_items = [
        (5.15, 4.45, 3.2, 1.25, "PedidoController", "QObject + IObserver",
         ["slotAgregarPedido(...)", "onEvento(PEDIDO_NUEVO)", "sig: pedidoAgregado(...)"], "#B45309"),
        (5.15, 2.65, 3.2, 1.25, "SimulacionController", "QObject + IObserver",
         ["slotIniciar / Pausar", "slotCambiarTrafico()", "sig: simulacionEstado(...)"], "#B45309"),
        (5.15, 0.95, 3.2, 1.15, "Contrato Desacoplado", "<<Patrón Observer>>",
         ["weak_ptr<IObserver>", "0 dependencias UI en Modelo"], "#92400E"),
    ]
    for x, y, w, h, t, st, att, c in c_items:
        draw_uml_box(ax, x, y, w, h, t, st, attrs=att, header_bg=c, border=c)

    # Cajas Modelo
    m_items = [
        (9.6, 4.60, 3.2, 1.15, "GestorPedidos", "<<Facade / ISubject>>",
         ["Repositorio<Pedido, str>", "notificarObservers()"], "#15803D"),
        (9.6, 3.20, 3.2, 1.10, "Cola<shared_ptr<Pedido>>", "<<Template Thread-Safe>>",
         ["mutex + extraerSi(pred)"], "#15803D"),
        (9.6, 1.95, 3.2, 1.00, "SimuladorEntregas", "<<Hilos / Dominio>>",
         ["Vehiculo · Pedido · Estrategia"], "#15803D"),
        (9.6, 0.85, 3.2, 0.88, "ServicioRutas", "<<Singleton OSRM>>",
         ["870 rutas reales AQP"], "#991B1B"),
    ]
    for x, y, w, h, t, st, att, c in m_items:
        draw_uml_box(ax, x, y, w, h, t, st, attrs=att, header_bg=c, border=c)

    # Flechas de flujo
    draw_arrow(ax, 3.9, 4.45, 5.15, 5.15, "1. sigNuevoPedido", color="#2563EB")
    draw_arrow(ax, 8.35, 5.20, 9.6, 5.20, "2. registrarPedido()", color="#D97706")
    draw_arrow(ax, 9.6, 4.75, 8.35, 4.75, "3. onEvento()", color="#16A34A", ls="--")
    draw_arrow(ax, 5.15, 4.70, 3.9, 3.40, "4. pedidoAgregado", color="#7C3AED")
    draw_arrow(ax, 3.9, 5.30, 5.15, 3.55, "Controles Simulación", color="#2563EB")
    draw_arrow(ax, 8.35, 3.10, 9.6, 2.45, "iniciar/pausar()", color="#D97706")
    # Ruta ortogonal por el borde inferior y=0.36 y corredor x=4.48 hacia MapaView sin cruzar FlotaView
    ax.plot([11.2, 11.2, 4.48, 4.48, 3.90], [0.85, 0.36, 0.36, 2.25, 2.25],
            color="#991B1B", lw=1.6, linestyle=":", zorder=5)
    ax.annotate("", xy=(3.90, 2.25), xytext=(4.12, 2.25),
                arrowprops=dict(arrowstyle="-|>", color="#991B1B", lw=1.6), zorder=6)
    ax.text(7.80, 0.39, "waypoints OSRM (solo lectura desde caché)", ha="center", va="bottom",
            fontsize=7.6, fontweight="bold", color="#991B1B",
            bbox=dict(boxstyle="round,pad=0.18", facecolor="#F8FAFC", edgecolor="none"), zorder=6)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "arquitectura_mvc_lab10.png"), dpi=220, facecolor="#F8FAFC")
    plt.close(fig)


def make_gantt():
    fig, ax = plt.subplots(figsize=(12.5, 5.2), dpi=220)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#F8FAFC")

    tasks = [
        ("Fase 5: Pruebas CTest, Docs, Lab 10 & Lab 11", 5.5, 2.5, "Sem 6–8", "#7C3AED"),
        ("Fase 4: GUI Qt6 (Mapa OSRM, Cockpit, Flota)", 3.5, 2.5, "Sem 4–6", "#0288D1"),
        ("Fase 3: Concurrencia, Strategy & Observer", 2.0, 2.0, "Sem 3–4", "#16A34A"),
        ("Fase 2: POO, Templates STL & Factory Method", 1.0, 1.8, "Sem 2–3", "#D97706"),
        ("Fase 1: Formulación, Antecedentes, CMake & Git", 0.0, 1.5, "Sem 1–2", "#1E3A8A"),
    ]

    for idx, (label, start, dur, span_lbl, color) in enumerate(tasks):
        ax.barh(idx, dur, left=start, height=0.55, color=color, edgecolor="#0F172A", linewidth=0.8, alpha=0.92)
        ax.text(start + dur / 2, idx, span_lbl,
                ha="center", va="center", color="#FFFFFF", fontsize=8.5, fontweight="bold")

    ax.set_yticks(range(len(tasks)))
    ax.set_yticklabels([t[0] for t in tasks], fontsize=9.5, fontweight="bold", color="#1E293B")
    ax.set_xticks(range(0, 9))
    ax.set_xticklabels([f"Sem {i}" for i in range(1, 10)], fontsize=9, color="#334155")
    ax.set_xlim(0, 8.2)
    ax.grid(axis="x", linestyle="--", alpha=0.5, color="#CBD5E1")
    ax.axvline(5.5, color="#DC2626", linestyle="--", linewidth=1.6)
    ax.text(5.55, 4.45, "Hito Lab 10 (Prototipo MVC)", color="#DC2626", fontsize=8.5, fontweight="bold")

    ax.set_title("SIGER — Cronograma de Desarrollo Iterativo e Incremental (Semanas 1–8)",
                 fontsize=12.5, fontweight="bold", color="#0F172A", pad=12)

    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "cronograma_lab10.png"), dpi=220, facecolor="#FFFFFF")
    plt.close(fig)


if __name__ == "__main__":
    make_class_diagram()
    make_mvc_diagram()
    make_gantt()
    print("Diagramas generados correctamente en", OUT_DIR)
