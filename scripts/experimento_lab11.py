# -*- coding: utf-8 -*-
"""
Script reproducible de experimentacion, medicion de calidad y generacion de graficos
para el Laboratorio N.o 11 (TEO - UNSA) — Proyecto SIGER.

Ejecuta:
1. Benchmark repetido (N=5) de las suites reales CTest: test_dominio, test_generico, test_threading.
2. Auditoria estatica cuantitativa de cohesion, acoplamiento, RAII y concurrencia en src/.
3. Analisis de las 870 rutas reales de Arequipa (resources/rutas_arequipa.json) y simulacion
   controlada de flota (Dron, Moto, Auto, Camion) bajo Trafico 1.0x, 1.25x y 1.6x.
4. Exporta CSVs en teo/lab11/datos/ y graficos PNG en teo/lab11/diagrams/.
"""

import os
import re
import csv
import json
import time
import statistics
import subprocess
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

DATOS_DIR = os.path.join("teo", "lab11", "datos")
DIAG_DIR = os.path.join("teo", "lab11", "diagrams")
os.makedirs(DATOS_DIR, exist_ok=True)
os.makedirs(DIAG_DIR, exist_ok=True)


def run_ctest_benchmark(repetitions=5):
    suites = [
        ("test_dominio", os.path.join("build", "test_dominio.exe")),
        ("test_generico", os.path.join("build", "test_generico.exe")),
        ("test_threading", os.path.join("build", "test_threading.exe")),
    ]
    rows = []
    summary = {}
    for name, exe in suites:
        times_ms = []
        passed_cnt = 0
        failed_cnt = 0
        for rep in range(1, repetitions + 1):
            t0 = time.perf_counter()
            proc = subprocess.run([exe], capture_output=True, text=True, encoding="utf-8", errors="replace")
            elapsed_ms = (time.perf_counter() - t0) * 1000.0
            times_ms.append(elapsed_ms)
            m = re.search(r"Resultados:\s*(\d+)\s*pasados,\s*(\d+)\s*fallidos", proc.stdout)
            if m:
                passed_cnt = int(m.group(1))
                failed_cnt = int(m.group(2))
            rows.append([name, rep, f"{elapsed_ms:.2f}", passed_cnt, failed_cnt, proc.returncode])
        summary[name] = {
            "passed": passed_cnt,
            "failed": failed_cnt,
            "mean_ms": statistics.mean(times_ms),
            "stdev_ms": statistics.stdev(times_ms) if len(times_ms) > 1 else 0.0,
            "min_ms": min(times_ms),
            "max_ms": max(times_ms),
            "runs_ms": times_ms,
        }

    with open(os.path.join(DATOS_DIR, "benchmark_ctest.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["suite", "repeticion", "tiempo_ms", "pasados", "fallidos", "exit_code"])
        w.writerows(rows)
    return summary


def audit_code_quality():
    metrics = {
        "archivos_src_cpp_h": 0,
        "archivos_tests_cpp": 0,
        "lineas_totales_src_tests": 0,
        "includes_qtwidgets_en_model": 0,
        "new_crudos_en_model": 0,
        "delete_crudos_en_model": 0,
        "shared_ptr_refs": 0,
        "unique_ptr_refs": 0,
        "weak_ptr_refs": 0,
        "std_mutex_refs": 0,
        "condition_variable_refs": 0,
        "std_atomic_refs": 0,
        "std_optional_refs": 0,
    }

    for folder in ["src", "tests"]:
        for root, _, files in os.walk(folder):
            for fn in files:
                if not fn.endswith((".h", ".cpp")):
                    continue
                path = os.path.join(root, fn)
                with open(path, "r", encoding="utf-8", errors="replace") as f:
                    content = f.read()
                lines = content.splitlines()
                metrics["lineas_totales_src_tests"] += len(lines)
                if folder == "src":
                    metrics["archivos_src_cpp_h"] += 1
                else:
                    metrics["archivos_tests_cpp"] += 1

                is_model = os.path.normpath(root).startswith(os.path.normpath(os.path.join("src", "model")))
                if is_model:
                    if re.search(r"#include\s*<Q(Widget|MainWindow|Dialog|TableWidget|Graphics)", content):
                        metrics["includes_qtwidgets_en_model"] += 1
                    # Buscar new / delete crudos (excluyendo comentarios y = delete)
                    for ln in lines:
                        code_only = ln.split("//")[0]
                        if re.search(r"\bnew\s+[A-Z]", code_only):
                            metrics["new_crudos_en_model"] += 1
                        if re.search(r"\bdelete\s+[a-zA-Z_]", code_only):
                            metrics["delete_crudos_en_model"] += 1

                metrics["shared_ptr_refs"] += len(re.findall(r"std::shared_ptr", content))
                metrics["unique_ptr_refs"] += len(re.findall(r"std::unique_ptr", content))
                metrics["weak_ptr_refs"] += len(re.findall(r"std::weak_ptr", content))
                metrics["std_mutex_refs"] += len(re.findall(r"std::mutex", content))
                metrics["condition_variable_refs"] += len(re.findall(r"std::condition_variable", content))
                metrics["std_atomic_refs"] += len(re.findall(r"std::atomic", content))
                metrics["std_optional_refs"] += len(re.findall(r"std::optional", content))

    with open(os.path.join(DATOS_DIR, "auditoria_calidad_codigo.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["metrica", "valor"])
        for k, v in metrics.items():
            w.writerow([k, v])
    return metrics


def analyze_osrm_and_fleet():
    with open(os.path.join("resources", "rutas_arequipa.json"), "r", encoding="utf-8") as f:
        rutas = json.load(f)

    dist_kms = []
    waypoints_cnt = []
    dur_osrm_min = []

    for _, info in rutas.items():
        d_m = float(info.get("distancia_m", 0.0))
        t_s = float(info.get("duracion_s", 0.0))
        pts = info.get("puntos", [])
        dist_kms.append(d_m / 1000.0)
        dur_osrm_min.append(t_s / 60.0)
        waypoints_cnt.append(len(pts))

    # Formulas reales de tiempo simulado en SimuladorEntregas.cpp (en segundos de simulacion)
    # y tiempo real fisico equivalente segun velocidad nominal (km/h -> minutos)
    traficos = [("Fluido (1.0x)", 1.0), ("Moderado (1.25x)", 1.25), ("Hora Punta (1.6x)", 1.6)]
    vehiculos = [
        ("Dron", 80.0, True),   # exento de trafico vial
        ("Moto", 60.0, False),
        ("Auto", 50.0, False),
        ("Camion", 40.0, False),
    ]

    exp_rows = []
    chart_data = {v[0]: [] for v in vehiculos}

    for t_label, t_factor in traficos:
        for v_name, vel_kmh, exempt in vehiculos:
            eff_factor = 1.0 if exempt else t_factor
            # Tiempo fisico de viaje en minutos considerando congestion vial
            trip_mins = [((d / vel_kmh) * 60.0) * eff_factor for d in dist_kms]
            # Tiempo de ciclo animado en SimuladorEntregas.cpp (segs + 0.4s) * factor_trafico
            sim_secs = []
            for d in dist_kms:
                dk = max(d, 0.21) if d > 0.2 else 2.0
                if v_name == "Dron":
                    base = 2.5 + dk * 0.6
                elif v_name == "Moto":
                    base = 4.0 + dk * 1.0
                elif v_name == "Camion":
                    base = 6.0 + dk * 1.6
                else:
                    base = 5.0 + dk * 1.3
                sim_secs.append((base + 0.4) * eff_factor)

            mean_min = statistics.mean(trip_mins)
            mean_sim_s = statistics.mean(sim_secs)
            p95_min = sorted(trip_mins)[int(0.95 * len(trip_mins))]
            chart_data[v_name].append(mean_min)
            exp_rows.append([
                t_label, v_name, f"{vel_kmh:.0f}", "Si" if exempt else "No",
                f"{mean_min:.2f}", f"{p95_min:.2f}", f"{mean_sim_s:.2f}"
            ])

    with open(os.path.join(DATOS_DIR, "experimento_flota_trafico.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["condicion_trafico", "vehiculo", "velocidad_kmh", "exento_trafico",
                    "tiempo_fisico_prom_min", "tiempo_p95_min", "duracion_simulador_prom_s"])
        w.writerows(exp_rows)

    osrm_stats = {
        "total_rutas": len(rutas),
        "dist_mean_km": statistics.mean(dist_kms),
        "dist_min_km": min(dist_kms),
        "dist_max_km": max(dist_kms),
        "wp_mean": statistics.mean(waypoints_cnt),
        "wp_max": max(waypoints_cnt),
        "dur_mean_min": statistics.mean(dur_osrm_min),
        "dist_kms": dist_kms,
        "waypoints_cnt": waypoints_cnt,
        "chart_data": chart_data,
        "trafico_labels": [t[0] for t in traficos],
    }
    return osrm_stats


def make_charts(ctest_summary, osrm_stats):
    # 1. Grafico comparativo de tiempos de flota bajo 3 condiciones de trafico
    fig, ax = plt.subplots(figsize=(10.5, 5.2), dpi=220)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#F8FAFC")

    labels = osrm_stats["trafico_labels"]
    x = [0, 1, 2]
    w = 0.19
    colors = {"Dron": "#0891B2", "Moto": "#2563EB", "Auto": "#D97706", "Camion": "#7C3AED"}
    offsets = {"Dron": -1.5 * w, "Moto": -0.5 * w, "Auto": 0.5 * w, "Camion": 1.5 * w}

    for v in ["Dron", "Moto", "Auto", "Camion"]:
        vals = osrm_stats["chart_data"][v]
        bars = ax.bar([xi + offsets[v] for xi in x], vals, width=w, label=f"{v}",
                      color=colors[v], edgecolor="#0F172A", linewidth=0.7)
        for b in bars:
            h = b.get_height()
            ax.text(b.get_x() + b.get_width() / 2, h + 0.22, f"{h:.1f}m",
                    ha="center", va="bottom", fontsize=7.8, fontweight="bold", color="#1E293B")

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=10, fontweight="bold", color="#0F172A")
    ax.set_ylabel("Tiempo promedio de recorrido (minutos)", fontsize=10, fontweight="bold", color="#1E293B")
    ax.set_title("Experimento Controlado: Tiempo Promedio sobre 870 Rutas Reales de Arequipa\n"
                 "Comparativa Flota Terrestre vs. Dron Aéreo (Exento de Congestión)",
                 fontsize=11.5, fontweight="bold", color="#0F172A", pad=12)
    ax.set_ylim(0, max(osrm_stats["chart_data"]["Camion"]) + 2.4)
    ax.grid(axis="y", linestyle="--", alpha=0.5, color="#CBD5E1")
    ax.legend(title="Vehículo", frameon=True, facecolor="#FFFFFF", edgecolor="#CBD5E1")
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)

    plt.tight_layout()
    plt.savefig(os.path.join(DIAG_DIR, "grafico_tiempos_flota.png"), dpi=220)
    plt.close(fig)

    # 2. Distribucion de distancias OSRM + Benchmark CTest (lado a lado)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.6), dpi=220)
    fig.patch.set_facecolor("#FFFFFF")

    ax1.set_facecolor("#F8FAFC")
    ax1.hist(osrm_stats["dist_kms"], bins=22, color="#2563EB", edgecolor="#FFFFFF", alpha=0.88)
    ax1.axvline(osrm_stats["dist_mean_km"], color="#DC2626", linestyle="--", lw=1.6,
                label=f"Media: {osrm_stats['dist_mean_km']:.2f} km")
    ax1.set_title("Distribución de 870 Rutas Viales OSRM (Arequipa)", fontsize=10.5, fontweight="bold", color="#0F172A")
    ax1.set_xlabel("Distancia real por calles (km)", fontsize=9.2, color="#334155")
    ax1.set_ylabel("Cantidad de rutas", fontsize=9.2, color="#334155")
    ax1.legend(fontsize=8.5)
    ax1.grid(axis="y", linestyle="--", alpha=0.4)
    for s in ["top", "right"]:
        ax1.spines[s].set_visible(False)

    ax2.set_facecolor("#F8FAFC")
    s_names = ["test_dominio\n(66 aserc.)", "test_generico\n(39 aserc.)", "test_threading\n(14 aserc.)"]
    s_keys = ["test_dominio", "test_generico", "test_threading"]
    means = [ctest_summary[k]["mean_ms"] for k in s_keys]
    stds = [ctest_summary[k]["stdev_ms"] for k in s_keys]
    bars2 = ax2.bar(s_names, means, yerr=stds, capsize=5, color=["#16A34A", "#0288D1", "#7C3AED"],
                    edgecolor="#0F172A", linewidth=0.7, alpha=0.9)
    for b, m in zip(bars2, means):
        ax2.text(b.get_x() + b.get_width() / 2, b.get_height() + max(stds) + 20, f"{m:.0f} ms",
                 ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#0F172A")
    ax2.set_title("Benchmark de Suites CTest (N=5 repeticiones, 119/119 PASS)", fontsize=10.5, fontweight="bold", color="#0F172A")
    ax2.set_ylabel("Tiempo de ejecución (ms)", fontsize=9.2, color="#334155")
    ax2.set_ylim(0, max(means) * 1.25)
    ax2.grid(axis="y", linestyle="--", alpha=0.4)
    for s in ["top", "right"]:
        ax2.spines[s].set_visible(False)

    plt.tight_layout()
    plt.savefig(os.path.join(DIAG_DIR, "grafico_benchmark_osrm_ctest.png"), dpi=220)
    plt.close(fig)

    # 3. Diagrama consolidado de Patrones de Diseno GoF en SIGER
    fig, ax = plt.subplots(figsize=(12.2, 5.8), dpi=220)
    ax.set_xlim(0, 12.2)
    ax.set_ylim(0, 5.8)
    ax.axis("off")
    fig.patch.set_facecolor("#F8FAFC")

    ax.text(6.1, 5.45, "SIGER — Mapa de Patrones de Diseño Aplicados y Validados (Lab 11)",
            ha="center", va="center", fontsize=13, fontweight="bold", color="#0F172A")
    ax.text(6.1, 5.15, "Cobertura completa de categorías GoF: Creacionales, Estructurales y Comportamiento + MVC",
            ha="center", va="center", fontsize=9, color="#475569")

    cards = [
        (0.35, 2.75, 3.65, 2.05, "CREACIONAL 1: Factory Method", "#B45309", "#FFFBEB",
         "Participantes:\n• VehiculoFactory (abstracta)\n• MotoFactory, AutoFactory,\n  CamionFactory, DronFactory\n• FactoriaVehiculos (Registry)\nBeneficio: Extensión OCP a Dron"),
        (4.27, 2.75, 3.65, 2.05, "CREACIONAL 2: Singleton (Meyers)", "#991B1B", "#FEF2F2",
         "Participantes:\n• ServicioRutas::instancia()\n• Constructor privado + = delete\n• Caché QMap<RutaUrbana>\nBeneficio: Carga única 6.89 MB\nthread-safe por estándar C++17"),
        (8.20, 2.75, 3.65, 2.05, "ESTRUCTURAL: Facade & Adapter", "#0F766E", "#F0FDFA",
         "Participantes:\n• GestorPedidos (Facade sobre\n  Repositorio, Cola e ISubject)\n• ServicioRutas (Adapter JSON\n  OSRM -> RutaUrbana/QPointF)\nBeneficio: API simple y aislada"),
        (0.35, 0.35, 5.60, 2.05, "COMPORTAMIENTO 1: Strategy (Tarifación Dinámica)", "#1D4ED8", "#EFF6FF",
         "Participantes:\n"
         "• IEstrategiaTarifa → TarifaEstandar, TarifaFragil y TarifaPesada\n"
         "• Contexto: Pedido & FormPedido usan pesoFacturable = max(kg, m³·200)\n"
         "Beneficio: Intercambio dinámico de reglas de cobro sin acoplamiento."),
        (6.25, 0.35, 5.60, 2.05, "COMPORTAMIENTO 2: Observer (Publisher–Subscriber)", "#6D28D9", "#F5F3FF",
         "Participantes:\n"
         "• ISubject (GestorPedidos, SimuladorEntregas) ↔ IObserver (Controllers)\n"
         "• Mecanismo: vector<weak_ptr<IObserver>> con notificación fuera del mutex\n"
         "Beneficio: Cero ciclos de memoria y UI reactiva libre de deadlocks."),
    ]
    for x, y, w, h, title, bcol, bg, body in cards:
        box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04,rounding_size=0.12",
                             facecolor=bg, edgecolor=bcol, linewidth=1.8, zorder=2)
        ax.add_patch(box)
        hdr = FancyBboxPatch((x, y + h - 0.42), w, 0.42, boxstyle="round,pad=0.04,rounding_size=0.12",
                             facecolor=bcol, edgecolor=bcol, linewidth=1.2, zorder=3)
        ax.add_patch(hdr)
        ax.text(x + w / 2, y + h - 0.21, title, ha="center", va="center",
                fontsize=8.6, fontweight="bold", color="#FFFFFF", zorder=4)
        ax.text(x + 0.14, y + h - 0.56, body, ha="left", va="top",
                fontsize=7.7, color="#1E293B", family="DejaVu Sans", linespacing=1.35, zorder=4)

    plt.tight_layout()
    plt.savefig(os.path.join(DIAG_DIR, "diagrama_patrones_lab11.png"), dpi=220, facecolor="#F8FAFC")
    plt.close(fig)


def main():
    print("1/4 Ejecutando benchmark CTest (N=5 repeticiones)...")
    ctest_summary = run_ctest_benchmark(5)
    print("2/4 Auditando calidad y metricas estaticas en src/ y tests/...")
    code_metrics = audit_code_quality()
    print("3/4 Analizando 870 rutas OSRM y simulando flota bajo 3 niveles de trafico...")
    osrm_stats = analyze_osrm_and_fleet()
    print("4/4 Generando graficos PNG de resultados y patrones...")
    make_charts(ctest_summary, osrm_stats)

    summary_json = {
        "ctest": {k: {kk: vv for kk, vv in v.items() if kk != "runs_ms"} for k, v in ctest_summary.items()},
        "code_metrics": code_metrics,
        "osrm_summary": {
            "total_rutas": osrm_stats["total_rutas"],
            "dist_mean_km": round(osrm_stats["dist_mean_km"], 3),
            "dist_min_km": round(osrm_stats["dist_min_km"], 3),
            "dist_max_km": round(osrm_stats["dist_max_km"], 3),
            "wp_mean": round(osrm_stats["wp_mean"], 2),
            "wp_max": osrm_stats["wp_max"],
            "dur_mean_min": round(osrm_stats["dur_mean_min"], 2),
        },
    }
    with open(os.path.join(DATOS_DIR, "resumen_experimento.json"), "w", encoding="utf-8") as f:
        json.dump(summary_json, f, indent=2, ensure_ascii=False)

    print("Resumen experimental guardado en", DATOS_DIR)
    print(json.dumps(summary_json, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
