# -*- coding: utf-8 -*-
"""
Genera 3 diagramas de flujo PNG de alta resolucion para el Informe Final (Trabajo Final TO-B 2026B):
1. diagrama_flujo_pedido.png
2. diagrama_flujo_concurrencia.png
3. diagrama_decision_flota_volumen.png
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon

OUT_DIR = os.path.join("resources", "docs_assets")
os.makedirs(OUT_DIR, exist_ok=True)


def draw_box(ax, cx, cy, w, h, text, bg="#EFF6FF", bd="#1D4ED8", tc="#0F172A", fs=8.5, bold=False, round_r=0.14):
    box = FancyBboxPatch((cx - w / 2, cy - h / 2), w, h,
                         boxstyle=f"round,pad=0.03,rounding_size={round_r}",
                         facecolor=bg, edgecolor=bd, linewidth=1.6, zorder=2)
    ax.add_patch(box)
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs,
            fontweight="bold" if bold else "normal", color=tc, family="DejaVu Sans", zorder=3)


def draw_oval(ax, cx, cy, w, h, text, bg="#0F3D75", tc="#FFFFFF", fs=9):
    box = FancyBboxPatch((cx - w / 2, cy - h / 2), w, h,
                         boxstyle="round,pad=0.02,rounding_size=0.22",
                         facecolor=bg, edgecolor="#0F172A", linewidth=1.4, zorder=2)
    ax.add_patch(box)
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs, fontweight="bold", color=tc, zorder=3)


def draw_diamond(ax, cx, cy, w, h, text, bg="#FFFBEB", bd="#B45309", tc="#0F172A", fs=8.0):
    pts = [[cx, cy + h / 2], [cx + w / 2, cy], [cx, cy - h / 2], [cx - w / 2, cy]]
    poly = Polygon(pts, closed=True, facecolor=bg, edgecolor=bd, linewidth=1.6, zorder=2)
    ax.add_patch(poly)
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs, fontweight="bold", color=tc, zorder=3)


def draw_arrow(ax, x1, y1, x2, y2, label="", color="#334155", lx_off=0.0, ly_off=0.0, ls="-"):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=1.5, linestyle=ls, shrinkA=1, shrinkB=1),
                zorder=4)
    if label:
        mx, my = (x1 + x2) / 2 + lx_off, (y1 + y2) / 2 + ly_off
        ax.text(mx, my, label, ha="center", va="center", fontsize=7.6, fontweight="bold", color=color,
                bbox=dict(boxstyle="round,pad=0.16", facecolor="#FFFFFF", edgecolor="none", alpha=0.92), zorder=5)


def make_flujo_pedido():
    fig, ax = plt.subplots(figsize=(13.2, 8.2), dpi=220)
    ax.set_xlim(0, 13.2)
    ax.set_ylim(0, 8.2)
    ax.axis("off")
    fig.patch.set_facecolor("#FFFFFF")

    ax.text(6.6, 7.90, "SIGER — Diagrama de Flujo Completo del Ciclo de Vida de un Pedido",
            ha="center", va="center", fontsize=13.5, fontweight="bold", color="#0F172A")
    ax.text(6.6, 7.60, "Recorrido extremo a extremo a través de Vista (Qt 6.12) → Controlador → Modelo (C++17) → Retorno Reactivo",
            ha="center", va="center", fontsize=8.8, color="#475569")

    # Columna izquierda: Registro y Validacion
    draw_oval(ax, 2.3, 6.95, 2.7, 0.55, "INICIO (Operador / Demo)", bg="#0F3D75")
    draw_box(ax, 2.3, 5.95, 3.8, 0.85, "1. Entrada en FormPedido (Vista)\nOrigen, Destino, Tipo, Peso (kg), Volumen (m³)", bg="#EFF6FF", bd="#1D4ED8", bold=True)
    draw_box(ax, 2.3, 4.75, 3.8, 0.85, "2. Cálculo Logístico (Strategy)\npesoFact = max(kg, vol * 200)\nTarifa (Estándar / Frágil / Pesada)", bg="#EFF6FF", bd="#1D4ED8")
    draw_box(ax, 2.3, 3.55, 3.8, 0.85, "3. Controlador (PedidoController)\nsigNuevoPedido → slotAgregarPedido()\nInstancia Paquete + Pedido", bg="#FFFBEB", bd="#D97706", bold=True)
    draw_box(ax, 2.3, 2.30, 3.8, 0.90, "4. Facade GestorPedidos (Modelo)\nGuarda en Repositorio<Pedido>\nInserta en Cola<T> y notify(PEDIDO_NUEVO)", bg="#F0FDF4", bd="#15803D", bold=True)
    draw_box(ax, 2.3, 1.00, 3.8, 0.85, "5. Actualización Reactiva (Vista)\nDashboardView agrega fila (11 cols)\nEstadisticasView actualiza KPIs", bg="#F5F3FF", bd="#6D28D9")

    draw_arrow(ax, 2.3, 6.67, 2.3, 6.40)
    draw_arrow(ax, 2.3, 5.52, 2.3, 5.20)
    draw_arrow(ax, 2.3, 4.32, 2.3, 4.00)
    draw_arrow(ax, 2.3, 3.12, 2.3, 2.77)
    draw_arrow(ax, 2.3, 1.85, 2.3, 1.45, "Observer → Signal", color="#6D28D9", lx_off=0.85)

    # Columna derecha: Despacho Concurrente y Entrega
    draw_box(ax, 9.2, 6.85, 4.6, 0.80, "6. Despertar Flota (SimuladorEntregas)\nm_condVar.notify_all() despierta 6 hilos\n(1 Dron, 2 Motos, 2 Autos, 1 Camión)", bg="#F5F3FF", bd="#6D28D9", bold=True)
    draw_diamond(ax, 9.2, 5.55, 4.4, 1.15, "¿esCompatibleCon(tipo,\ncapKg, capVolM3)?", bg="#FFFBEB", bd="#B45309")
    draw_box(ax, 9.2, 4.10, 4.4, 0.85, "7. Consulta OSRM (ServicioRutas)\nSingleton retorna RutaUrbana (waypoints\ncalle por calle de Arequipa + distancia)", bg="#FEF2F2", bd="#991B1B")
    draw_box(ax, 9.2, 2.85, 4.4, 0.85, "8. Simulación de Viaje (Sin Mutex)\nDron: 80 km/h (tráfico=1.0, ruta Cyan)\nTierra: velocidad × factorTráfico (1.0–1.6x)", bg="#ECFEFF", bd="#0E7490", bold=True)
    draw_box(ax, 9.2, 1.65, 4.4, 0.80, "9. Finalización y Cierre de Ciclo\nEstado COMPLETADO + Pulso Ripple en Mapa\nSuma facturación + sleep_for(50ms) turno", bg="#F0FDF4", bd="#15803D")
    draw_oval(ax, 9.2, 0.65, 2.7, 0.52, "FIN (Entrega Auditada)", bg="#15803D")

    # Conexion entre columnas
    ax.plot([4.2, 5.6, 5.6, 6.9], [2.30, 2.30, 6.85, 6.85], color="#0F3D75", lw=1.6, zorder=4)
    ax.annotate("", xy=(6.9, 6.85), xytext=(6.6, 6.85),
                arrowprops=dict(arrowstyle="-|>", color="#0F3D75", lw=1.6), zorder=5)
    ax.text(5.6, 4.65, "Cola<Pedido>\nThread-Safe", ha="center", va="center", fontsize=8.0, fontweight="bold",
            color="#0F3D75", bbox=dict(boxstyle="round,pad=0.22", facecolor="#EFF6FF", edgecolor="#1D4ED8"))

    draw_arrow(ax, 9.2, 6.45, 9.2, 6.13)
    draw_arrow(ax, 9.2, 4.97, 9.2, 4.55, "Sí (extraerSi)", color="#15803D", lx_off=0.65)
    # Loop No vuelve a esperar
    ax.plot([11.4, 12.2, 12.2, 11.5], [5.55, 5.55, 6.85, 6.85], color="#B91C1C", lw=1.3, ls="--", zorder=4)
    ax.annotate("", xy=(11.5, 6.85), xytext=(11.75, 6.85),
                arrowprops=dict(arrowstyle="-|>", color="#B91C1C", lw=1.3), zorder=5)
    ax.text(12.2, 6.20, "No\n(espera otro\nhilo apto)", ha="center", va="center", fontsize=7.2, fontweight="bold",
            color="#B91C1C", bbox=dict(boxstyle="round,pad=0.16", facecolor="#FEF2F2", edgecolor="none"))

    draw_arrow(ax, 9.2, 3.67, 9.2, 3.30)
    draw_arrow(ax, 9.2, 2.42, 9.2, 2.07)
    draw_arrow(ax, 9.2, 1.25, 9.2, 0.92)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "diagrama_flujo_pedido.png"), dpi=220)
    plt.close(fig)


def make_flujo_concurrencia():
    fig, ax = plt.subplots(figsize=(13.0, 7.6), dpi=220)
    ax.set_xlim(0, 13.0)
    ax.set_ylim(0, 7.6)
    ax.axis("off")
    fig.patch.set_facecolor("#FFFFFF")

    ax.text(6.5, 7.30, "SIGER — Flujo Multihilo Productor–Consumidor y Prevención de Deadlocks",
            ha="center", va="center", fontsize=13.2, fontweight="bold", color="#0F172A")
    ax.text(6.5, 7.00, "Sincronización con std::mutex, std::condition_variable, std::atomic y liberación explícita de locks",
            ha="center", va="center", fontsize=8.8, color="#475569")

    # Zona Productor
    ax.add_patch(FancyBboxPatch((0.35, 0.65), 3.3, 5.95, boxstyle="round,pad=0.05,rounding_size=0.15",
                                facecolor="#FFFBEB", edgecolor="#D97706", lw=1.6, zorder=1))
    ax.text(2.0, 6.35, "HILO UI / PRODUCTOR", ha="center", va="center", fontsize=9.8, fontweight="bold", color="#B45309")

    draw_box(ax, 2.0, 5.45, 2.8, 0.85, "Registro Manual o Lote Demo\n(FormPedido / MainWindow)", bg="#FFFFFF", bd="#D97706")
    draw_box(ax, 2.0, 4.15, 2.8, 0.90, "GestorPedidos::registrarPedido()\nstd::lock_guard(m_mutex) en Cola<T>\npush(std::move(pedido))", bg="#FFFFFF", bd="#D97706")
    draw_box(ax, 2.0, 2.85, 2.8, 0.85, "SimuladorEntregas::despertar()\nm_condVar.notify_all()\n(despierta hilos dormidos)", bg="#FFFFFF", bd="#D97706", bold=True)
    draw_box(ax, 2.0, 1.40, 2.8, 0.95, "Detención Segura (detener())\nm_corriendo = false\nnotify_all()\nhilo.join() FUERA DEL MUTEX", bg="#FEF2F2", bd="#B91C1C", bold=True)

    draw_arrow(ax, 2.0, 5.00, 2.0, 4.62)
    draw_arrow(ax, 2.0, 3.68, 2.0, 3.30)

    # Zona Cola / Sincronizacion Central
    ax.add_patch(FancyBboxPatch((4.05, 0.65), 3.2, 5.95, boxstyle="round,pad=0.05,rounding_size=0.15",
                                facecolor="#EFF6FF", edgecolor="#1D4ED8", lw=1.6, zorder=1))
    ax.text(5.65, 6.35, "ZONA CRÍTICA PROTEGIDA", ha="center", va="center", fontsize=9.8, fontweight="bold", color="#1D4ED8")

    draw_box(ax, 5.65, 5.15, 2.75, 1.10, "Cola<shared_ptr<Pedido>>\n• m_mutex exclusivo\n• extraerSi(lambda)\n• contieneSi(lambda)\n• Cero condiciones de carrera", bg="#FFFFFF", bd="#1D4ED8", bold=True)
    draw_box(ax, 5.65, 3.45, 2.75, 1.15, "std::unique_lock<mutex>\nm_condVar.wait_for(200ms)\nDuerme con ~0% uso CPU\nhasta pedido compatible", bg="#FFFFFF", bd="#1D4ED8")
    draw_box(ax, 5.65, 1.65, 2.75, 1.15, "m_despachoMutex\nEscalonamiento 700 ms\nentre salidas visuales\n+ Contadores std::atomic<int>", bg="#FFFFFF", bd="#0F3D75")

    draw_arrow(ax, 3.42, 4.15, 4.25, 4.95, "push()", color="#D97706")
    draw_arrow(ax, 3.42, 2.85, 4.25, 3.35, "notify_all()", color="#B45309")

    # Zona 6 Hilos Consumidores
    ax.add_patch(FancyBboxPatch((7.65, 0.65), 5.0, 5.95, boxstyle="round,pad=0.05,rounding_size=0.15",
                                facecolor="#F0FDF4", edgecolor="#15803D", lw=1.6, zorder=1))
    ax.text(10.15, 6.35, "6 HILOS CONSUMIDORES (std::thread)", ha="center", va="center", fontsize=9.8, fontweight="bold", color="#15803D")

    draw_box(ax, 10.15, 5.45, 4.4, 0.75, "1. Adquirir lock → extraerSi(esCompatibleCon)\n2. m_condVar.notify_all() → lock.unlock() INMEDIATO", bg="#FFFFFF", bd="#15803D", bold=True)
    draw_diamond(ax, 10.15, 4.25, 3.6, 0.95, "¿Vehículo ==\n\"Dron\"?", bg="#ECFEFF", bd="#0E7490")
    draw_box(ax, 8.75, 2.95, 2.0, 0.85, "Vuelo Aéreo\ntrafico = 1.0\n(80 km/h libre)", bg="#ECFEFF", bd="#0E7490", bold=True, fs=7.8)
    draw_box(ax, 11.45, 2.95, 2.2, 0.85, "Ruta Terrestre\ntrafico = 1.0x–1.6x\n(Moto/Auto/Camión)", bg="#FFFFFF", bd="#334155", fs=7.8)
    draw_box(ax, 10.15, 1.55, 4.4, 1.00, "notificarObservers() FUERA DEL LOCK\n(PedidoCompletado → MapaView & FlotaView)\nsleep_for(50ms) → Round-Robin Cooperativo", bg="#F5F3FF", bd="#6D28D9", bold=True)

    draw_arrow(ax, 7.05, 5.15, 7.92, 5.45, "extrae 1 pedido", color="#15803D")
    draw_arrow(ax, 10.15, 5.05, 10.15, 4.74)
    draw_arrow(ax, 9.25, 3.90, 8.75, 3.40, "Sí", color="#0E7490")
    draw_arrow(ax, 11.05, 3.90, 11.45, 3.40, "No", color="#334155")
    draw_arrow(ax, 8.75, 2.50, 9.45, 2.07)
    draw_arrow(ax, 11.45, 2.50, 10.85, 2.07)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "diagrama_flujo_concurrencia.png"), dpi=220)
    plt.close(fig)


def make_decision_flota_volumen():
    fig, ax = plt.subplots(figsize=(12.6, 6.8), dpi=220)
    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 6.8)
    ax.axis("off")
    fig.patch.set_facecolor("#FFFFFF")

    ax.text(6.3, 6.50, "SIGER — Flujo de Decisión Vehicular por Peso (kg), Volumen (m³) y Fragilidad",
            ha="center", va="center", fontsize=13.0, fontweight="bold", color="#0F172A")
    ax.text(6.3, 6.20, "Resolución del caso límite de baja densidad (15 kg de plumas = 0.180 m³ → Auto) y prioridad aérea Dron",
            ha="center", va="center", fontsize=8.8, color="#475569")

    draw_oval(ax, 2.1, 5.40, 3.0, 0.55, "Paquete (pesoKg, volM3, esFragil)", bg="#0F3D75", fs=8.4)
    draw_diamond(ax, 2.1, 4.10, 3.2, 1.05, "peso > 100 kg\nO vol > 0.40 m³?", bg="#FFFBEB", bd="#B45309")
    draw_box(ax, 6.2, 4.10, 3.4, 0.85, "CAMIÓN (Camion.h)\nCap: 2000 kg / 8.00 m³\nVel: 40 km/h · Carga Pesada", bg="#F5F3FF", bd="#6D28D9", bold=True)

    draw_diamond(ax, 2.1, 2.55, 3.2, 1.05, "peso > 15 kg\nO vol > 0.04 m³?", bg="#FFFBEB", bd="#B45309")
    draw_box(ax, 6.2, 2.55, 3.9, 0.95, "AUTO (Auto.h) — ¡Caso Plumas!\nCap: 100 kg / 0.40 m³ · Vel: 50 km/h\nEj: 15 kg plumas (0.18 m³ > 0.04 m³)", bg="#FFFBEB", bd="#D97706", bold=True)

    draw_diamond(ax, 2.1, 1.00, 3.2, 1.05, "peso <= 3 kg Y\nvol <= 0.008 Y Frágil?", bg="#ECFEFF", bd="#0E7490")
    draw_box(ax, 6.2, 1.00, 3.4, 0.85, "DRON AÉREO (Dron.h — OCP)\nCap: 3.0 kg / 0.008 m³ · Vel: 80 km/h\nExento tráfico vial · Ruta Cyan", bg="#ECFEFF", bd="#0E7490", bold=True)
    draw_box(ax, 10.4, 1.00, 3.4, 0.85, "MOTO (Moto.h)\nCap: 15 kg / 0.04 m³ · Vel: 60 km/h\nEntregas urbanas rápidas estándar", bg="#EFF6FF", bd="#1D4ED8", bold=True)

    # Cuadro explicativo de Tarificacion Volumetrica arriba derecha
    draw_box(ax, 10.4, 4.95, 3.7, 1.30,
             "Tarifación Logística (Strategy)\npesoFact = max(pesoKg, volM3 × 200)\n\nEj. Plumas (15 kg, 0.18 m³):\n15 vs (0.18 × 200 = 36 kg)\n→ Se cobra sobre 36 kg reales",
             bg="#F0FDF4", bd="#15803D", fs=8.0)

    draw_arrow(ax, 2.1, 5.11, 2.1, 4.65)
    draw_arrow(ax, 3.72, 4.10, 4.48, 4.10, "Sí", color="#6D28D9")
    draw_arrow(ax, 2.1, 3.56, 2.1, 3.10, "No", color="#334155", lx_off=0.25)
    draw_arrow(ax, 3.72, 2.55, 4.22, 2.55, "Sí", color="#D97706")
    draw_arrow(ax, 2.1, 2.01, 2.1, 1.55, "No", color="#334155", lx_off=0.25)
    draw_arrow(ax, 3.72, 1.00, 4.48, 1.00, "Sí", color="#0E7490")

    # Flecha No desde Dron diamond a Moto
    ax.plot([2.1, 2.1, 10.4, 10.4], [0.46, 0.25, 0.25, 0.56], color="#1D4ED8", lw=1.5, zorder=4)
    ax.annotate("", xy=(10.4, 0.56), xytext=(10.4, 0.36),
                arrowprops=dict(arrowstyle="-|>", color="#1D4ED8", lw=1.5), zorder=5)
    ax.text(6.2, 0.28, "No (Estándar o > 3 kg / > 0.008 m³)", ha="center", va="bottom",
            fontsize=7.6, fontweight="bold", color="#1D4ED8",
            bbox=dict(boxstyle="round,pad=0.14", facecolor="#FFFFFF", edgecolor="none"))

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "diagrama_decision_flota_volumen.png"), dpi=220)
    plt.close(fig)


if __name__ == "__main__":
    make_flujo_pedido()
    make_flujo_concurrencia()
    make_decision_flota_volumen()
    print("3 diagramas de flujo generados en", OUT_DIR)
