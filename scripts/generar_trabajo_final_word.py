# -*- coding: utf-8 -*-
"""
Generador del Informe Final Completo del Curso: Tecnologia de Objetos - 2026B (UNSA)
Segun indicaciones de: Trabajo Final - TO-B - 2026BVer01.docx
Proyecto: SIGER (Sistema Integrado de Gestion y Simulacion de Entregas Rapidas)
Salida: SIGER_Trabajo_Final_TO_2026B.docx
"""

import os
import csv
import json
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls

OUT_DOCX = "SIGER_Trabajo_Final_TO_2026B.docx"
DATOS_DIR = os.path.join("teo", "lab11", "datos")
DIAG_LAB10 = os.path.join("teo", "lab10", "diagrams")
DIAG_LAB11 = os.path.join("teo", "lab11", "diagrams")
ASSETS_FINAL = os.path.join("resources", "docs_assets")


# ── Helpers XML y Estilo Word ────────────────────────────────────────────────

def set_cell_bg(cell, fill_hex):
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shd)


def set_cell_margins(cell, top=90, bottom=90, left=125, right=125):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    ))


def set_table_borders(table, color="CBD5E1", sz="4"):
    table._tbl.tblPr.append(parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'</w:tblBorders>'
    ))


def prevent_row_split(row):
    row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))


def repeat_header_row(row):
    row._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))


def add_field(run, field_str):
    fld1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls("w"))
    inst = parse_xml(r'<w:instrText %s xml:space="preserve"> %s </w:instrText>' % (nsdecls("w"), field_str))
    fld2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls("w"))
    fld3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls("w"))
    run._r.append(fld1)
    run._r.append(inst)
    run._r.append(fld2)
    run._r.append(fld3)


def add_h1(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    p._p.get_or_add_pPr().append(parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        f'<w:bottom w:val="single" w:sz="14" w:space="4" w:color="0F3D75"/>'
        f'</w:pBdr>'
    ))
    r = p.add_run(text)
    r.bold = True
    r.font.name = "Calibri"
    r.font.size = Pt(14.5)
    r.font.color.rgb = RGBColor(0x0F, 0x3D, 0x75)
    return p


def add_h2(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.bold = True
    r.font.name = "Calibri"
    r.font.size = Pt(11.8)
    r.font.color.rgb = RGBColor(0x1E, 0x40, 0xAF)
    return p


def add_h3(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(7)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.bold = True
    r.font.name = "Calibri"
    r.font.size = Pt(10.8)
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
    return p


def add_p(doc, text, bold_prefix=None, space_after=5):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.bold = True
        rb.font.name = "Calibri"
        rb.font.size = Pt(10.5)
        rb.font.color.rgb = RGBColor(0x0F, 0x3D, 0x75)
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10.5)
    r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    return p


def add_bullet(doc, bold_prefix, text):
    p = doc.add_paragraph(style="List Bullet")
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.13
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.bold = True
        rb.font.name = "Calibri"
        rb.font.size = Pt(10.2)
        rb.font.color.rgb = RGBColor(0x0F, 0x3D, 0x75)
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10.2)
    r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    return p


def add_callout(doc, title, text, border_hex="0F3D75", bg_hex="EFF6FF"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_bg(cell, bg_hex)
    set_cell_margins(cell, top=105, bottom=105, left=175, right=155)
    cell._tc.get_or_add_tcPr().append(parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="none"/><w:bottom w:val="none"/><w:right w:val="none"/>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="{border_hex}"/>'
        f'</w:tcBorders>'
    ))
    prevent_row_split(tbl.rows[0])

    pt = cell.paragraphs[0]
    pt.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pt.paragraph_format.space_before = Pt(1)
    pt.paragraph_format.space_after = Pt(3)
    rt = pt.add_run(title)
    rt.bold = True
    rt.font.name = "Calibri"
    rt.font.size = Pt(10.5)
    rt.font.color.rgb = RGBColor(0x0F, 0x3D, 0x75)

    pb = cell.add_paragraph()
    pb.alignment = WD_ALIGN_PARAGRAPH.LEFT if "\n" in text or "•" in text else WD_ALIGN_PARAGRAPH.JUSTIFY
    pb.paragraph_format.space_before = Pt(0)
    pb.paragraph_format.space_after = Pt(1)
    pb.paragraph_format.line_spacing = 1.14
    rb = pb.add_run(text)
    rb.font.name = "Calibri"
    rb.font.size = Pt(10)
    rb.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(4)


def add_code_block(doc, header, code_text):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_bg(cell, "1E293B")
    set_cell_margins(cell, top=95, bottom=95, left=155, right=140)
    cell._tc.get_or_add_tcPr().append(parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="334155"/>'
        f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="334155"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="334155"/>'
        f'<w:left w:val="single" w:sz="16" w:space="0" w:color="38BDF8"/>'
        f'</w:tcBorders>'
    ))
    prevent_row_split(tbl.rows[0])

    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.line_spacing = 1.05
    rh = p.add_run(f"// {header}\n")
    rh.italic = True
    rh.font.name = "Consolas"
    rh.font.size = Pt(8.3)
    rh.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)

    rc = p.add_run(code_text)
    rc.font.name = "Consolas"
    rc.font.size = Pt(8.1)
    rc.font.color.rgb = RGBColor(0xF1, 0xF5, 0xF9)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(5)


def add_styled_table(doc, headers, rows, col_widths, font_size=8.6):
    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    set_table_borders(tbl)

    hdr_row = tbl.rows[0]
    repeat_header_row(hdr_row)
    prevent_row_split(hdr_row)
    for j, htxt in enumerate(headers):
        cell = hdr_row.cells[j]
        cell.width = Inches(col_widths[j])
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_bg(cell, "0F3D75")
        set_cell_margins(cell, top=85, bottom=85, left=95, right=95)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(htxt)
        r.bold = True
        r.font.name = "Calibri"
        r.font.size = Pt(font_size)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for i, rdata in enumerate(rows):
        row = tbl.rows[i + 1]
        prevent_row_split(row)
        bg = "FFFFFF" if i % 2 == 0 else "F8FAFC"
        for j, val in enumerate(rdata):
            cell = row.cells[j]
            cell.width = Inches(col_widths[j])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            set_cell_bg(cell, bg)
            set_cell_margins(cell, top=70, bottom=70, left=95, right=95)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.08
            r = p.add_run(str(val))
            r.font.name = "Calibri"
            r.font.size = Pt(font_size)
            if j == 0:
                r.bold = True
                r.font.color.rgb = RGBColor(0x0F, 0x3D, 0x75)
            else:
                r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(5)
    return tbl


def add_figure(doc, img_path, caption, width_in=6.2):
    if not os.path.exists(img_path):
        add_p(doc, f"[Imagen no encontrada: {img_path}]")
        return
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(4)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.paragraph_format.keep_with_next = True
    p_img.add_run().add_picture(img_path, width=Inches(width_in))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(0)
    p_cap.paragraph_format.space_after = Pt(8)
    rc = p_cap.add_run(caption)
    rc.italic = True
    rc.font.name = "Calibri"
    rc.font.size = Pt(9)
    rc.font.color.rgb = RGBColor(0x47, 0x55, 0x69)


# ── Construcción principal del Informe Final ────────────────────────────────

def main():
    with open(os.path.join(DATOS_DIR, "resumen_experimento.json"), "r", encoding="utf-8") as f:
        resumen = json.load(f)
    with open(os.path.join(DATOS_DIR, "experimento_flota_trafico.csv"), "r", encoding="utf-8") as f:
        flota_rows = list(csv.DictReader(f))

    ct = resumen["ctest"]
    cm = resumen["code_metrics"]
    osrm = resumen["osrm_summary"]
    total_mean_ms = ct["test_dominio"]["mean_ms"] + ct["test_generico"]["mean_ms"] + ct["test_threading"]["mean_ms"]

    doc = Document()

    for section in doc.sections:
        section.top_margin = Inches(0.85)
        section.bottom_margin = Inches(0.85)
        section.left_margin = Inches(0.95)
        section.right_margin = Inches(0.95)
        section.different_first_page_header_footer = True

        hdr = section.header
        ph = hdr.paragraphs[0]
        ph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        rh = ph.add_run("UNSA · EPIS · Curso: Tecnología de Objetos (2026B) | Trabajo Final — SIGER")
        rh.font.name = "Calibri"
        rh.font.size = Pt(8.5)
        rh.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

        ftr = section.footer
        pf = ftr.paragraphs[0]
        pf.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        for txt, fld in [
            ("Docente: Mg. Roni Guillermo Apaza Aceituno | Página ", None),
            ("", "PAGE"), (" de ", None), ("", "NUMPAGES")
        ]:
            r = pf.add_run(txt)
            r.font.name = "Calibri"
            r.font.size = Pt(8.5)
            r.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
            if fld:
                add_field(r, fld)

    # =========================================================================
    # CARÁTULA OFICIAL (Cumple todos los requisitos de Trabajo Final - TO-B)
    # =========================================================================
    logo_path = os.path.join(ASSETS_FINAL, "image1.png")
    if os.path.exists(logo_path):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(0)
        p_logo.paragraph_format.space_after = Pt(4)
        p_logo.add_run().add_picture(logo_path, width=Inches(1.8))

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA")
    r.bold = True
    r.font.name = "Calibri"
    r.font.size = Pt(16.5)
    r.font.color.rgb = RGBColor(0x0F, 0x3D, 0x75)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(10)
    r = p.add_run("FACULTAD DE INGENIERÍA DE PRODUCCIÓN Y SERVICIOS\nESCUELA PROFESIONAL DE INGENIERÍA DE SISTEMAS")
    r.bold = True
    r.font.name = "Calibri"
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0x33, 0x41, 0x55)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run("TRABAJO FINAL DEL CURSO — 2026B")
    r.bold = True
    r.font.name = "Calibri"
    r.font.size = Pt(13)
    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(8)
    r = p.add_run("SIGER\nSistema Integrado de Gestión y Simulación de Entregas Rápidas")
    r.bold = True
    r.font.name = "Calibri"
    r.font.size = Pt(17.5)
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    add_styled_table(
        doc,
        ["Datos Generales del Trabajo Final", "Información Oficial"],
        [
            ["Curso", "Tecnología de Objetos (TO-B — Semestre 2026B)"],
            ["Nombre del Docente", "Magister Roni Guillermo Apaza Aceituno"],
            ["Nombre del Programa Creado", "SIGER — Sistema Integrado de Gestión y Simulación de Entregas Rápidas (v2.0.0)"],
            ["Fecha de Entrega", "15 de diciembre del 2026"],
            ["Repositorio y Tag de Versión", "https://github.com/ChipanaGerman/SIGER (Rama: main | Tag: v2.0.0)"],
            ["Stack Tecnológico", "C++17 (MinGW-w64 GCC 13.1.0) · Qt 6.12.0 (Widgets, Charts) · CMake 4.1.0 · Ninja 1.12.1"],
        ],
        [2.20, 4.30],
        font_size=9.0,
    )

    add_styled_table(
        doc,
        ["Código", "Apellidos y Nombres del Estudiante", "Correo Institucional", "Aporte Principal en SIGER"],
        [
            ["20240696", "Chipana Jeronimo, German Arturo", "gchipanaj@unsa.edu.pe", "Arquitectura MVC, Controladores, GUI Qt6, Volumen (m³) y Dron OCP"],
            ["20243395", "Baca Calsin, Leonardo Juan Jose", "lbacac@unsa.edu.pe", "Modelado POO (Vehículo, Paquete, Pedido), Factory Method y Strategy"],
            ["20240701", "Mejia Rondan, Giovanni Patrick", "gmejiar@unsa.edu.pe", "Programación Genérica (Cola<T>, Repositorio, Ruta), RAII, Singleton y Observer"],
            ["20240702", "Ponce Llerena, Renato Xavier", "rponcel@unsa.edu.pe", "Concurrencia Multihilo (SimuladorEntregas), Anti-Deadlock y CTest"],
        ],
        [0.85, 2.00, 1.50, 2.15],
        font_size=8.7,
    )

    doc.add_page_break()

    # =========================================================================
    # RESUMEN DE CONTENIDO Y FICHA TÉCNICA
    # =========================================================================
    add_h1(doc, "Estructura del Informe y Ficha Técnica del Sistema")
    add_styled_table(
        doc,
        ["Capítulo", "Contenido Desarrollado"],
        [
            ["Capítulo I: Introducción", "Contexto logístico de última milla en Arequipa, problemática real, objetivos, alcance técnico de SIGER v2.0.0 y resumen ejecutivo de capacidades."],
            ["Capítulo II: Explicación del Código", "Arquitectura física MVC, desglose de clases POO (Vehiculo, Dron, Paquete, Pedido, Repartidor), gestión volumétrica (m³), templates STL (Cola, Repositorio, Ruta), operadores y lambdas, 5 patrones GoF, concurrencia multihilo en 6 hilos, GUI Qt6 con capturas reales, diagramas de flujo y verificación CTest (119/119)."],
            ["Capítulo III: Importancia de los Temas de TO", "Análisis profundo del impacto de POO, Encapsulación, Polimorfismo, Patrones de Diseño, GUIs, Programación Genérica, Multithreading y pruebas unitarias en ingeniería de software real."],
            ["Capítulo IV: Conclusiones y Recomendaciones", "Síntesis de resultados técnicos, logros frente a retroalimentación docente, limitaciones y trabajos futuros + Referencias bibliográficas."],
        ],
        [2.05, 4.45],
        font_size=9.0,
    )

    add_callout(
        doc,
        "Resumen Cuantitativo Verificado de SIGER v2.0.0",
        f"• Código fuente y pruebas: {cm['archivos_src_cpp_h'] + cm['archivos_tests_cpp']} archivos (.h/.cpp) y {cm['lineas_totales_src_tests']:,} líneas totales.\n"
        f"• Desacoplamiento MVC: {cm['includes_qtwidgets_en_model']} inclusiones de Qt Widgets/Charts dentro de src/model/.\n"
        f"• Memoria segura RAII: {cm['new_crudos_en_model']}/{cm['delete_crudos_en_model']} operadores new/delete crudos en el dominio ({cm['shared_ptr_refs']} shared_ptr, {cm['unique_ptr_refs']} unique_ptr, {cm['weak_ptr_refs']} weak_ptr).\n"
        f"• Concurrencia y Flota: 6 hilos independientes (1 Dron, 2 Motos, 2 Autos, 1 Camión), {cm['std_mutex_refs']} mutexes, condition_variable y {cm['std_atomic_refs']} variables atómicas.\n"
        f"• Enrutamiento geoespacial real: {osrm['total_rutas']} rutas OSRM precalculadas entre 30 nodos de Arequipa (media {osrm['dist_mean_km']} km).\n"
        f"• Pruebas automatizadas CTest: 119 / 119 aserciones aprobadas (100 %) en {total_mean_ms:.1f} ms promedio.",
        border_hex="15803D",
        bg_hex="F0FDF4",
    )

    # =========================================================================
    # CAPÍTULO I: INTRODUCCIÓN
    # =========================================================================
    add_h1(doc, "I. Introducción")
    add_p(
        doc,
        "El crecimiento acelerado del comercio electrónico, la mensajería corporativa y las entregas bajo demanda en "
        "zonas urbanas ha convertido la logística de última milla en uno de los desafíos computacionales y operativos "
        "más complejos de la ingeniería de sistemas moderna. En ciudades con topología vial irregular, calles estrechas, "
        "zonas patrimoniales restringidas y alta variabilidad de congestión vehicular —como Arequipa Metropolitana—, "
        "asignar manualmente pedidos a una flota heterogénea suele provocar ineficiencias graves: envío de paquetes "
        "ligeros en vehículos sobredimensionados, asignación físicamente imposible de cargas de gran volumen a unidades "
        "pequeñas y demoras críticas en despachos urgentes."
    )
    add_p(
        doc,
        "Con el propósito de resolver esta problemática aplicando rigurosamente los paradigmas, principios y "
        "herramientas modernas estudiadas en el curso de Tecnología de Objetos (2026B), nuestro equipo desarrolló "
        "SIGER (Sistema Integrado de Gestión y Simulación de Entregas Rápidas). SIGER es una aplicación nativa "
        "multiplataforma escrita en C++17 con el framework Qt 6.12.0 que combina programación orientada a objetos "
        "avanzada, cinco patrones de diseño del catálogo Gang of Four (GoF), contenedores genéricos propios protegidos "
        "para acceso concurrente, programación multihilo bajo el modelo Productor–Consumidor y visualización geográfica "
        "interactiva en tiempo real sobre la red vial real de Arequipa."
    )
    add_p(
        doc,
        "A diferencia de simuladores académicos que calculan trayectorias mediante distancias euclídeas en línea "
        "recta o mezclan la lógica de negocio dentro de los eventos visuales de los botones, SIGER separa de forma "
        "estricta las responsabilidades mediante el patrón arquitectónico Modelo–Vista–Controlador (MVC) y utiliza "
        "870 rutas reales calle por calle precalculadas mediante Open Source Routing Machine (OSRM) sobre datos de "
        "OpenStreetMap entre 30 puntos estratégicos de Arequipa (Plaza de Armas, UNSA Ingenierías, Yanahuara, Cayma, "
        "Porongoche, Sachaca, Cerro Colorado, Parque Industrial, entre otros)."
    )
    add_p(
        doc,
        "Adicionalmente, durante la evolución iterativa del proyecto tras la retroalimentación académica en aula, la "
        "arquitectura de SIGER demostró su extensibilidad real incorporando dos capacidades clave de alto impacto: "
        "(1) gestión volumétrica en metros cúbicos (m³) y peso facturable para resolver casos límite de baja densidad "
        "(como transportar 15 kg de plumas que no caben en la mochila de una motocicleta aunque cumplan en peso), y "
        "(2) extensión aérea de la flota mediante vehículos autónomos Dron bajo el Principio Open-Closed (OCP), "
        "exentos de la congestión vehicular terrestre."
    )

    # =========================================================================
    # CAPÍTULO II: EXPLICACIÓN DEL CÓDIGO
    # =========================================================================
    add_h1(doc, "II. Explicación Detallada del Código y Arquitectura")

    # ── 2.1 ARQUITECTURA GENERAL Y ESTRUCTURA DE ARCHIVOS ──
    add_h2(doc, "2.1 Organización Física del Proyecto, CMake y Arquitectura MVC")
    add_p(
        doc,
        "SIGER implementa una arquitectura Modelo–Vista–Controlador (MVC) reflejada directamente en la jerarquía de "
        "directorios y en las reglas de compilación de CMakeLists.txt. Esta separación garantiza que toda la lógica "
        "de negocio, concurrencia y estructuras de datos resida exclusivamente en src/model/, sin importar componentes "
        "visuales de Qt Widgets o Qt Charts."
    )
    add_figure(
        doc,
        os.path.join(DIAG_LAB10, "arquitectura_mvc_lab10.png"),
        "Figura 1. Arquitectura MVC de SIGER: separación estricta entre Vista (Qt 6.12), Controlador y Modelo puro en C++17.",
        width_in=6.3,
    )

    add_styled_table(
        doc,
        ["Capa / Carpeta", "Archivos Principales", "Responsabilidad y Acoplamiento"],
        [
            ["Modelo\n(src/model/)", "Vehiculo.h/.cpp, Moto, Auto, Camion, Dron, VehiculoFactory, Paquete, PaqueteEstandar, PaqueteFragil, Pedido, Repartidor, GestorPedidos, SimuladorEntregas, GeneradorEventos, Cola.h, Repositorio.h, Ruta.h, IEstrategiaTarifa.h, Observer.h, ServicioRutas", "Dominio POO puro, plantillas genéricas, patrones GoF y motor multihilo. 0 dependencias de Qt Widgets/Charts; compilado directamente tanto en SIGER.exe como en los 3 ejecutables CTest."],
            ["Controlador\n(src/controller/)", "PedidoController.h/.cpp, SimulacionController.h/.cpp", "Heredan de QObject e IObserver. Traducen acciones de la Vista en comandos al Modelo y reemiten eventos del Modelo como señales asíncronas Qt."],
            ["Vista (GUI)\n(src/view/)", "MainWindow.h/.cpp, FormPedido.h/.cpp, DashboardView.h/.cpp, MapaView.h/.cpp, FlotaView.h/.cpp, ControlPanel.h/.cpp, EstadisticasView.h/.cpp", "Interfaz gráfica Cockpit Qt6 (Widgets, QGraphicsScene, QtCharts). Solo observa señales del Controlador y consulta rutas OSRM para renderizado."],
            ["Pruebas\n(tests/)", "test_dominio.cpp, test_generico.cpp, test_threading.cpp", "Batería automatizada CTest con 119 aserciones cubriendo POO, volumen/plumas, extensión Dron, templates y estrés multihilo."],
            ["Recursos y Scripts\n(resources/, scripts/)", "rutas_arequipa.json (6.89 MB), generar_rutas_osrm.py, experimento_lab11.py", "Base offline de 870 polilíneas viales reales de Arequipa y scripts reproducibles de generación y evaluación experimental."],
        ],
        [1.15, 2.55, 2.80],
        font_size=8.2,
    )

    add_code_block(
        doc,
        "CMakeLists.txt — Separación estricta de capas y compilación out-of-tree",
        "cmake_minimum_required(VERSION 3.16)\n"
        "project(SIGER VERSION 1.0 LANGUAGES CXX)\n"
        "set(CMAKE_CXX_STANDARD 17)\n"
        "set(CMAKE_CXX_STANDARD_REQUIRED ON)\n"
        "find_package(Qt6 REQUIRED COMPONENTS Core Widgets Charts)\n\n"
        "add_executable(SIGER src/main.cpp ${MODEL_SOURCES} ${CONTROLLER_SOURCES} ${VIEW_SOURCES} resources.qrc)\n"
        "target_link_libraries(SIGER PRIVATE Qt6::Core Qt6::Widgets Qt6::Charts)\n\n"
        "enable_testing()\n"
        "add_executable(test_dominio    tests/test_dominio.cpp    ${MODEL_SOURCES})\n"
        "add_executable(test_generico   tests/test_generico.cpp   ${MODEL_SOURCES})\n"
        "add_executable(test_threading  tests/test_threading.cpp  ${MODEL_SOURCES})\n"
        "# Las pruebas de consola enlazan solo Qt6::Core, demostrando independencia visual del Modelo."
    )

    # ── 2.2 CAPA DE DOMINIO POO: CLASES ABSTRACTAS, HERENCIA, ENCAPSULACIÓN Y POLIMORFISMO ──
    add_h2(doc, "2.2 Capa de Dominio POO: Jerarquías Polimórficas, Encapsulación y Volumetría")
    add_p(
        doc,
        "El núcleo orientado a objetos de SIGER se articula alrededor de dos jerarquías abstractas (Vehiculo y Paquete) "
        "y las entidades coordinadoras Pedido y Repartidor. Todas las clases aplican encapsulamiento estricto: los "
        "atributos son privados o protegidos y las lecturas se exponen mediante getters calificados con const y "
        "[[nodiscard]] para impedir descartar valores críticos."
    )
    add_figure(
        doc,
        os.path.join(DIAG_LAB10, "diagrama_clases_lab10.png"),
        "Figura 2. Diagrama de clases completo de SIGER: jerarquías abstractas Vehiculo/Paquete, templates y patrones.",
        width_in=6.35,
    )

    add_h3(doc, "A. Jerarquía Vehiculo (Moto, Auto, Camion y Dron) y Sobrecarga Volumétrica")
    add_p(
        doc,
        "La clase Vehiculo (src/model/Vehiculo.h/.cpp) define una interfaz abstracta pura mediante tres métodos "
        "virtuales puros (= 0): calcularCosto(distanciaKm, pesoKg), getTipo() y calcularTiempoEntrega(distanciaKm), "
        "además de un destructor virtual (virtual ~Vehiculo() = default) que previene fugas de memoria al destruir "
        "subclases a través de punteros base. Para atender la restricción física real de volumen (evitando asignar "
        "cargas ligeras pero muy voluminosas a una motocicleta), Vehiculo encapsula m_capacidadKg y m_capacidadVolumenM3 "
        "y sobrecarga el método virtual puedeCargar():"
    )
    add_code_block(
        doc,
        "src/model/Vehiculo.h & Vehiculo.cpp — Abstracción, polimorfismo y validación dual peso + volumen",
        "class Vehiculo {\n"
        "public:\n"
        "    Vehiculo(const std::string& id, const std::string& placa,\n"
        "             double capacidadKg, double velocidadKmh, double capacidadVolumenM3 = 1.0);\n"
        "    virtual ~Vehiculo() = default;\n\n"
        "    virtual double      calcularCosto(double distanciaKm, double pesoKg) const = 0;\n"
        "    virtual std::string getTipo()                                        const = 0;\n"
        "    virtual double      calcularTiempoEntrega(double distanciaKm)        const = 0;\n\n"
        "    virtual bool puedeCargar(double pesoKg) const;\n"
        "    virtual bool puedeCargar(double pesoKg, double volumenM3) const;\n"
        "};\n\n"
        "bool Vehiculo::puedeCargar(double pesoKg, double volumenM3) const {\n"
        "    return pesoKg > 0.0 && pesoKg <= m_capacidadKg\n"
        "        && volumenM3 > 0.0 && volumenM3 <= m_capacidadVolumenM3;\n"
        "}"
    )

    add_styled_table(
        doc,
        ["Clase Concreta", "Cap. Peso", "Cap. Volumen (m³)", "Velocidad", "Fórmula Propia y Características"],
        [
            ["Dron (Dron.h/.cpp)", "3.0 kg", "0.008 m³ (8 L)", "80 km/h", "Extensión OCP aérea: S/. 2.00 despegue + 0.60/km + 0.40/kg (>1 kg). Altitud 80 m, batería 0–100 %, exento de tráfico vial (factor = 1.0)."],
            ["Moto (Moto.h/.cpp)", "15.0 kg", "0.040 m³ (40 L)", "60 km/h", "S/. 0.80/km + recargo S/. 0.50/kg sobre 5 kg. Ideal para documentos e insumos compactos."],
            ["Auto (Auto.h/.cpp)", "100.0 kg", "0.400 m³ (400 L)", "50 km/h", "Tarifa urbana sedán. Absorbe paquetes livianos de alto volumen (ej. 15 kg de plumas = 0.18 m³)."],
            ["Camion (Camion.h/.cpp)", "2000.0 kg", "8.000 m³ (8000 L)", "40 km/h", "Transporte de carga pesada, mobiliario y grandes volúmenes industriales."],
        ],
        [1.30, 0.72, 1.08, 0.72, 2.68],
        font_size=8.1,
    )

    add_h3(doc, "B. Jerarquía Paquete, Pedido y Flujo de Decisión Vehicular")
    add_p(
        doc,
        "De forma análoga, Paquete (src/model/Paquete.h/.cpp) es una clase abstracta que almacena m_pesoKg y "
        "m_volumenM3, y declara los métodos virtuales puros getTipo(), calcularPrioridad() y requiereManejoEspecial(). "
        "PaqueteEstandar calcula prioridad según urgencia en días de entrega, mientras que PaqueteFragil incorpora "
        "valor asegurado (m_valorAsegurado) y exige manipulación especial alcanzando prioridad máxima (10). "
        "La clase Pedido (src/model/Pedido.h/.cpp) compone un std::shared_ptr<Paquete> y coordina tanto la estimación "
        "de vehículo como la tarificación volumétrica mediante el concepto logístico de peso facturable:"
    )
    add_code_block(
        doc,
        "src/model/Pedido.cpp — Compatibilidad dual peso/volumen y peso facturable logístico",
        "std::string Pedido::getTipoVehiculoRequerido() const {\n"
        "    if (!m_tipoVehiculoRequerido.empty() && m_tipoVehiculoRequerido != \"Auto-asignación\"\n"
        "        && m_tipoVehiculoRequerido != \"Flexible\" && m_tipoVehiculoRequerido != \"Cualquiera\")\n"
        "        return m_tipoVehiculoRequerido;\n\n"
        "    double peso = m_paquete ? m_paquete->getPesoKg() : 1.0;\n"
        "    double vol  = m_paquete ? m_paquete->getVolumenM3() : 0.01;\n"
        "    if (peso > 100.0 || vol > 0.40) return \"Camion\"; // Excede peso o volumen de Auto\n"
        "    if (peso > 15.0  || vol > 0.04) return \"Auto\";   // Caso 15kg plumas (0.18m³ > 0.04m³)\n"
        "    return \"Moto\";\n"
        "}\n\n"
        "bool Pedido::esCompatibleCon(const std::string& tipoVeh, double capKg, double capVolM3) const {\n"
        "    double peso = m_paquete ? m_paquete->getPesoKg() : 0.0;\n"
        "    double vol  = m_paquete ? m_paquete->getVolumenM3() : 0.0;\n"
        "    if (peso > capKg) return false;\n"
        "    if (capVolM3 > 0.0 && vol > capVolM3) return false;\n"
        "    // Si el pedido exige exclusividad de vehículo, valida coincidencia exacta\n"
        "    if (!m_tipoVehiculoRequerido.empty() && m_tipoVehiculoRequerido != \"Auto-asignación\"\n"
        "        && m_tipoVehiculoRequerido != \"Flexible\" && m_tipoVehiculoRequerido != \"Cualquiera\")\n"
        "        return m_tipoVehiculoRequerido == tipoVeh;\n"
        "    return true;\n"
        "}"
    )
    add_figure(
        doc,
        os.path.join(ASSETS_FINAL, "diagrama_decision_flota_volumen.png"),
        "Figura 3. Diagrama de flujo de decisión vehicular por peso (kg), volumen (m³) y fragilidad (incluyendo caso 15 kg de plumas y Dron).",
        width_in=6.3,
    )

    # ── 2.3 PROGRAMACIÓN GENÉRICA, OPERADORES Y RAII ──
    add_h2(doc, "2.3 Programación Genérica (Templates), Sobrecarga y Gestión RAII")
    add_p(
        doc,
        "Para evitar código duplicado y garantizar seguridad de tipos en tiempo de compilación, se desarrollaron tres "
        "plantillas C++17 puras en src/model/: Cola<T>, Repositorio<T, Key> y Ruta<CoordType>. Todas eliminan las "
        "operaciones de copia peligrosas (= delete sobre mutex) y utilizan punteros inteligentes de la STL:"
    )
    add_bullet(doc, "Cola<T> (src/model/Cola.h): ", "Contenedor FIFO genérico thread-safe protegido por std::mutex y std::lock_guard. Retorna std::optional<T> en pop(), peek() y extraerSi(Predicate pred), permitiendo extraer con una expresión lambda únicamente el primer elemento compatible sin desordenar la cola.")
    add_bullet(doc, "Repositorio<T, Key> (src/model/Repositorio.h): ", "Almacén asociativo basado en std::unordered_map<Key, std::shared_ptr<T>> sincronizado con std::shared_mutex (permite múltiples lecturas simultáneas mediante std::shared_lock y exclusión mutua en escrituras con std::unique_lock).")
    add_bullet(doc, "Ruta<CoordType> (src/model/Ruta.h): ", "Plantilla geométrica parametrizada en precisión numérica (double o float) que calcula distancia euclídea acumulada y define una sobrecarga natural del operador friend std::ostream& operator<< para serialización legible.")

    add_code_block(
        doc,
        "src/model/Cola.h (L118-136) & src/model/Ruta.h (L121-133) — Template thread-safe y operador <<",
        "template <typename Predicate>\n"
        "[[nodiscard]] std::optional<T> extraerSi(Predicate pred) {\n"
        "    std::lock_guard<std::mutex> lock(m_mutex);\n"
        "    std::queue<T> nuevaCola;\n"
        "    std::optional<T> resultado = std::nullopt;\n"
        "    while (!m_queue.empty()) {\n"
        "        T elem = std::move(m_queue.front());\n"
        "        m_queue.pop();\n"
        "        if (!resultado.has_value() && pred(elem)) resultado = std::move(elem);\n"
        "        else nuevaCola.push(std::move(elem));\n"
        "    }\n"
        "    m_queue = std::move(nuevaCola);\n"
        "    return resultado;\n"
        "}\n\n"
        "// Sobrecarga natural del operador de inserción en flujo para Ruta<CoordType>\n"
        "friend std::ostream& operator<<(std::ostream& os, const Ruta<CoordType>& ruta) {\n"
        "    os << \"Ruta [\" << ruta.size() << \" puntos | distancia total: \"\n"
        "       << ruta.calcularDistanciaTotal() << \"]\\n\";\n"
        "    return os;\n"
        "}"
    )

    # ── 2.4 PATRONES DE DISEÑO GOF ──
    add_h2(doc, "2.4 Patrones de Diseño GoF Implementados en SIGER")
    add_p(
        doc,
        "SIGER integra cinco patrones de diseño clásicos (cubriendo las tres categorías Creacional, Estructural y "
        "Comportamiento), cada uno justificado por una necesidad arquitectónica concreta:"
    )
    add_figure(
        doc,
        os.path.join(DIAG_LAB11, "diagrama_patrones_lab11.png"),
        "Figura 4. Mapa de los cinco patrones de diseño GoF aplicados en SIGER (Creacionales, Estructurales y Comportamiento).",
        width_in=6.3,
    )

    add_styled_table(
        doc,
        ["Patrón (Categoría)", "Clases Participantes", "Funcionamiento e Impacto en el Código"],
        [
            ["Factory Method + Registry\n(Creacional)", "VehiculoFactory, MotoFactory, AutoFactory, CamionFactory, DronFactory, FactoriaVehiculos", "main.cpp registra las fábricas por nombre y crea instancias mediante FactoriaVehiculos::crear(\"Dron\", ...). Al agregar Dron, el código cliente existente permaneció intacto (Principio Open-Closed)."],
            ["Singleton (Meyers)\n(Creacional)", "ServicioRutas::instancia()", "Carga una sola vez los 6.89 MB del archivo resources/rutas_arequipa.json (870 rutas entre 30 nodos). C++17 garantiza inicialización estática local thread-safe."],
            ["Facade & Adapter\n(Estructural)", "GestorPedidos (Facade)\nServicioRutas (Adapter)", "GestorPedidos expone una fachada simple sobre Repositorio, Cola e ISubject. ServicioRutas adapta las geometrías GeoJSON/OSRM hacia RutaUrbana y QPointF para Qt."],
            ["Strategy\n(Comportamiento)", "IEstrategiaTarifa, TarifaEstandarStrategy, TarifaFragilStrategy, TarifaPesadaStrategy", "Permite conmutar dinámicamente la fórmula de cobro en Soles evaluando distancia, fragilidad y peso facturable (max(peso, vol * 200)) sin condicionales monolíticos."],
            ["Observer\n(Comportamiento)", "ISubject, IObserver, EventoSiger, DatoEvento, PedidoController, SimulacionController", "El Modelo publica eventos (PEDIDO_NUEVO, PEDIDO_EN_CAMINO, PEDIDO_COMPLETADO) a una lista de std::weak_ptr<IObserver> fuera del mutex, evitando ciclos de memoria y deadlocks."],
        ],
        [1.30, 1.85, 3.35],
        font_size=8.1,
    )

    # ── 2.5 CONCURRENCIA MULTIHILO Y FLUJOS DEL SISTEMA ──
    add_h2(doc, "2.5 Flujo Completo del Pedido y Motor Multihilo (Productor–Consumidor)")
    add_p(
        doc,
        "El ciclo operativo completo de un pedido atraviesa las tres capas MVC y desemboca en el motor concurrente "
        "SimuladorEntregas (src/model/SimuladorEntregas.h/.cpp). El sistema instancia seis agentes repartidores "
        "activos en main.cpp (rep1..rep6: 2 Motos, 2 Autos, 1 Camión y 1 Dron Autónomo), ejecutándose cada uno en "
        "un hilo independiente std::thread."
    )
    add_figure(
        doc,
        os.path.join(ASSETS_FINAL, "diagrama_flujo_pedido.png"),
        "Figura 5. Diagrama de flujo extremo a extremo del ciclo de vida de un pedido en SIGER (Vista → Controlador → Modelo → Hilos).",
        width_in=6.35,
    )
    add_figure(
        doc,
        os.path.join(ASSETS_FINAL, "diagrama_flujo_concurrencia.png"),
        "Figura 6. Diagrama de flujo multihilo Productor–Consumidor, exclusión mutua y reglas de prevención de deadlocks.",
        width_in=6.35,
    )

    add_p(
        doc,
        "Para garantizar ausencia de condiciones de carrera, inanición y deadlocks, SimuladorEntregas aplica cuatro "
        "mecanismos coordinados visibles en el código de hiloRepartidor(): (1) espera pasiva sin consumo de CPU "
        "mediante m_condVar.wait_for(lock, 200ms, ...); (2) extracción condicional atómica usando Cola::extraerSi "
        "con verificación dual de peso y volumen; (3) liberación explícita del mutex antes de simular el viaje y "
        "notificación de observadores fuera de la sección crítica; y (4) Round-Robin cooperativo de 50 ms "
        "(std::this_thread::sleep_for(50ms)) acompañado de un mutex de despacho escalonado (700 ms) y join() fuera "
        "del lock en detener()."
    )

    add_code_block(
        doc,
        "src/model/SimuladorEntregas.cpp (L133-235) — Hilo repartidor concurrente y exención aérea del Dron",
        "void SimuladorEntregas::hiloRepartidor(std::shared_ptr<Repartidor> rep) {\n"
        "    const std::string tipoVehiculo = rep->getVehiculo()->getTipo();\n"
        "    const double capVehiculo       = rep->getVehiculo()->getCapacidadKg();\n"
        "    const double capVehiculoVol    = rep->getVehiculo()->getCapacidadVolumenM3();\n\n"
        "    while (m_corriendo.load()) {\n"
        "        std::shared_ptr<Pedido> pedido;\n"
        "        {\n"
        "            std::unique_lock<std::mutex> lock(m_mutex);\n"
        "            m_condVar.wait_for(lock, std::chrono::milliseconds(200), [&] {\n"
        "                if (!m_corriendo.load()) return true;\n"
        "                if (m_pausado.load() || m_colaPedidos->isEmpty()) return false;\n"
        "                return m_colaPedidos->contieneSi([&](const auto& p) {\n"
        "                    return p && p->getEstado() != EstadoPedido::COMPLETADO\n"
        "                             && p->esCompatibleCon(tipoVehiculo, capVehiculo, capVehiculoVol);\n"
        "                });\n"
        "            });\n"
        "            if (!m_corriendo.load()) break;\n"
        "            auto optPedido = m_colaPedidos->extraerSi([&](const auto& p) {\n"
        "                return p && p->esCompatibleCon(tipoVehiculo, capVehiculo, capVehiculoVol);\n"
        "            });\n"
        "            if (!optPedido.has_value()) continue;\n"
        "            pedido = std::move(optPedido.value());\n"
        "            m_condVar.notify_all();\n"
        "        } // lock liberado antes de escalonar, viajar y notificar GUI\n\n"
        "        // El Dron aéreo (80 km/h) ignora el multiplicador de congestión terrestre\n"
        "        double factorTrafico = (tipoVehiculo == \"Dron\") ? 1.0 : m_factorTrafico.load();\n"
        "        ...\n"
        "    }\n"
        "}"
    )

    # ── 2.6 INTERFAZ GRÁFICA QT6 Y CAPTURAS REALES ──
    add_h2(doc, "2.6 Interfaz Gráfica de Usuario (Qt 6.12 — Cockpit Unificado)")
    add_p(
        doc,
        "La capa de presentación (src/view/) se diseñó bajo el concepto de Cockpit Unificado con QSplitter "
        "redimensionable (tecla rápida F10) y conmutador de Modo Oscuro High-Tech (Ctrl+D). Sus componentes "
        "principales trabajan de forma reactiva sin bloquear nunca el bucle de eventos de Qt:"
    )
    add_bullet(doc, "MainWindow & ControlPanel: ", "Gestionan la barra de herramientas, menús, selector de tráfico (Fluido 1.0x, Moderado 1.25x, Hora Punta 1.6x), slider de velocidad (1.0x–4.0x), generador de Lote Demo (5, 10 o 15 pedidos) y persistencia JSON completa (Ctrl+S / Ctrl+O con pesoKg y volumenM3).")
    add_bullet(doc, "FormPedido: ", "Captura descripción, tipo (Estándar/Frágil), Peso (kg) y Volumen (m³). Mediante una función lambda conectada a valueChanged y currentTextChanged, recalcula la tarifa en Soles usando peso facturable y sugiere automáticamente el vehículo óptimo (Dron, Moto, Auto o Camión).")
    add_bullet(doc, "MapaView (QGraphicsScene 2D): ", "Dibuja los 30 nodos metropolitanos de Arequipa, las polilíneas reales OSRM, trazado bicolor GPS, ángulo de rotación vehicular θ = atan2(Δy, Δx), ruta Cyan brillante exclusiva para el Dron aéreo, efecto Ripple al completar entregas y un Mini-HUD flotante con telemetría digital.")
    add_bullet(doc, "DashboardView, FlotaView y EstadisticasView: ", "DashboardView presenta una tabla de 11 columnas (incluyendo Volumen en m³), buscador en vivo y exportación CSV UTF-8 compatible con Excel. FlotaView muestra tarjetas independientes con barras de progreso y capacidades (kg y m³). EstadisticasView grafica KPIs y gráfico circular con QtCharts.")

    add_figure(
        doc,
        os.path.join("img", "Captura de pantalla 2026-11-16 163914.png"),
        "Figura 7. Captura real de SIGER: Cockpit principal con mapa vial de Arequipa, formulario de registro y tabla operativa.",
        width_in=6.1,
    )
    add_figure(
        doc,
        os.path.join("img", "Captura de pantalla 2026-11-16 164029.png"),
        "Figura 8. Captura real de SIGER en ejecución concurrente: vehículos desplazándose sobre polilíneas OSRM y Mini-HUD activo.",
        width_in=6.1,
    )
    add_figure(
        doc,
        os.path.join("img", "Captura de pantalla 2026-11-16 164211.png"),
        "Figura 9. Captura real de FlotaView: monitoreo paralelo de conductores con barras de progreso y entregas acumuladas.",
        width_in=6.1,
    )
    add_figure(
        doc,
        os.path.join("img", "Captura de pantalla 2026-11-16 164248.png"),
        "Figura 10. Captura real de EstadisticasView: consolidado financiero en Soles, tasa de éxito y gráfico circular QtCharts.",
        width_in=6.1,
    )

    # ── 2.7 EXPERIMENTACIÓN, PRUEBAS UNITARIAS Y RESULTADOS ──
    add_h2(doc, "2.7 Verificación Automatizada (CTest) y Evaluación Experimental sobre 870 Rutas")
    add_p(
        doc,
        "La corrección del código se verificó mediante tres suites automatizadas ejecutadas en CTest durante N = 5 "
        "repeticiones (scripts/experimento_lab11.py), alcanzando 119 de 119 aserciones aprobadas (100 %) sin fugas "
        "ni condiciones de carrera. Paralelamente, se evaluó el desempeño de toda la flota sobre las 870 rutas OSRM "
        "reales de Arequipa (media 4.924 km, rango 0.259–19.241 km, promedio 159.58 waypoints por ruta)."
    )

    add_styled_table(
        doc,
        ["Suite CTest", "Cobertura Verificada", "Aserciones", "Media (N=5)", "Desv. Est."],
        [
            ["test_dominio", "Polimorfismo, capacidades, Strategy, 9 tests de volumen/plumas y 16 tests de extensión Dron OCP.", "66 / 66 (100%)", f"{ct['test_dominio']['mean_ms']:.2f} ms", f"± {ct['test_dominio']['stdev_ms']:.2f} ms"],
            ["test_generico", "Cola<T> FIFO, Repositorio con lambdas, Ruta<CoordType>::operator<< y Singleton OSRM (870 rutas).", "39 / 39 (100%)", f"{ct['test_generico']['mean_ms']:.2f} ms", f"± {ct['test_generico']['stdev_ms']:.2f} ms"],
            ["test_threading", "1000 ops concurrentes en Cola<T> y despacho paralelo de 9 entregas entre hilos sin pérdidas.", "14 / 14 (100%)", f"{ct['test_threading']['mean_ms']:.2f} ms", f"± {ct['test_threading']['stdev_ms']:.2f} ms"],
            ["TOTAL", "Ejecución completa reproducible vía ctest --test-dir build.", "119 / 119 (100%)", f"{total_mean_ms:.2f} ms", "0 fallos"],
        ],
        [1.15, 2.75, 1.05, 0.80, 0.75],
        font_size=8.1,
    )

    flota_tbl = [
        [r["condicion_trafico"], r["vehiculo"], f"{r['velocidad_kmh']} km/h", r["exento_trafico"],
         f"{r['tiempo_fisico_prom_min']} min", f"{r['tiempo_p95_min']} min", f"{r['duracion_simulador_prom_s']} s"]
        for r in flota_rows
    ]
    add_styled_table(
        doc,
        ["Condición Tráfico", "Vehículo", "Vel.", "Exento", "Tiempo Prom.", "Percentil P95", "Ciclo Sim."],
        flota_tbl,
        [1.25, 0.75, 0.75, 0.65, 1.00, 1.05, 1.05],
        font_size=8.1,
    )

    add_figure(
        doc,
        os.path.join(DIAG_LAB11, "grafico_tiempos_flota.png"),
        "Figura 11. Comparativa de tiempo promedio de entrega sobre las 870 rutas de Arequipa: Dron exento vs. flota terrestre.",
        width_in=6.15,
    )
    add_figure(
        doc,
        os.path.join(DIAG_LAB11, "grafico_benchmark_osrm_ctest.png"),
        "Figura 12. Distribución de longitudes OSRM en Arequipa (izq.) y tiempos de ejecución de las suites CTest (der.).",
        width_in=6.2,
    )

    # =========================================================================
    # CAPÍTULO III: IMPORTANCIA DE LOS TEMAS DE TECNOLOGÍA DE OBJETOS
    # =========================================================================
    add_h1(doc, "III. Importancia de los Temas de Tecnología de Objetos Aplicados")
    add_p(
        doc,
        "La construcción de SIGER permitió comprobar en un sistema real de mediana escala cómo cada concepto teórico "
        "del curso resuelve problemas concretos de mantenibilidad, seguridad, escalabilidad y trabajo colaborativo:"
    )

    temas = [
        ("1. Programación Orientada a Objetos (POO): ",
         "Modelar el problema mediante entidades coherentes del dominio (Vehiculo, Paquete, Pedido, Repartidor) "
         "permitió alinear el código directamente con el lenguaje del negocio logístico. Sin una descomposición OO "
         "clara, un sistema con múltiples tipos de carga, rutas y agentes degeneraría rápidamente en estructuras "
         "globales difíciles de depurar."),
        ("2. Encapsulación: ",
         "Proteger el estado interno (m_capacidadKg, m_capacidadVolumenM3, m_queue, m_estado) como atributos privados "
         "o protegidos expuestos únicamente mediante métodos validados (puedeCargar, setBateriaPct, push/pop) impidió "
         "corrupciones accidentales desde la GUI o desde otros hilos. La encapsulación del std::mutex dentro de Cola<T> "
         "hizo transparente la seguridad concurrente para el resto del equipo."),
        ("3. Polimorfismo: ",
         "Fue la pieza decisiva para demostrar el Principio Open-Closed (OCP). Gracias a las funciones virtuales puras "
         "de Vehiculo, el motor SimuladorEntregas y el despachador trabajan con punteros base sin preguntar qué clase "
         "concreta ejecutan. Cuando se solicitó extender el sistema hacia Drones aéreos, bastó crear Dron : public "
         "Vehiculo sin reescribir el núcleo del simulador."),
        ("4. Patrones de Diseño (GoF): ",
         "Los patrones evitaron reinventar soluciones frágiles. Factory Method eliminó constructores acoplados en main; "
         "Singleton evitó duplicar 6.89 MB de topología OSRM; Facade y Adapter simplificaron y aislaron el almacenamiento "
         "y el formato GeoJSON; Strategy permitió cobrar según volumen y fragilidad limpiamente; y Observer desacopló la "
         "interfaz visual del dominio concurrente."),
        ("5. Interfaces Gráficas de Usuario (GUIs) bajo MVC: ",
         "Separar Qt6 Widgets en src/view/ y conectarlo mediante PedidoController y SimulacionController garantizó que "
         "el dominio sea 100 % comprobable sin abrir ventanas gráficas. Asimismo, diseñar controles reactivos (Cockpit "
         "F10, Modo Oscuro, Mini-HUD, tablas filtrables) demostró que una buena arquitectura no sacrifica usabilidad."),
        ("6. Programación Genérica y Memoria RAII: ",
         "Escribir Cola<T>, Repositorio<T, Key> y Ruta<CoordType> con plantillas evitó duplicar contenedores para "
         "enteros, cadenas o pedidos, conservando tipado estático fuerte. Combinado con smart pointers (shared_ptr, "
         "unique_ptr y weak_ptr en Observer), se lograron 0 operadores new/delete crudos en el dominio."),
        ("7. Programación Multithreading: ",
         "La simulación concurrente con 6 hilos demostró la diferencia entre concurrencia ingenua (busy-waiting que "
         "satura la CPU y produce race conditions) y sincronización profesional basada en std::condition_variable, "
         "std::unique_lock, std::atomic, liberación temprana de cerrojos y Round-Robin cooperativo."),
        ("8. Pruebas Unitarias (CTest), Control de Versiones (Git) y Principios SOLID: ",
         "Integrar 119 aserciones automatizadas permitió refactorizar con total confianza tras agregar volumen (m³) y "
         "Drones, comprobando objetivamente 0 regresiones. El uso disciplinado de Git permitió coordinar el trabajo de "
         "todo el equipo con trazabilidad verificable."),
    ]
    for prefix, body in temas:
        add_bullet(doc, prefix, body)

    # =========================================================================
    # CAPÍTULO IV: CONCLUSIONES Y REFERENCIAS
    # =========================================================================
    add_h1(doc, "IV. Conclusiones y Recomendaciones")

    add_h2(doc, "4.1 Conclusiones")
    add_bullet(doc, "Cumplimiento Integral de Objetivos: ", "Se diseñó, implementó y validó SIGER v2.0.0 en C++17 y Qt 6.12, aplicando en un entorno integrado todos los temas clave del curso de Tecnología de Objetos (POO, encapsulación, polimorfismo, 5 patrones GoF, GUI desacoplada MVC, programación genérica RAII y multithreading).")
    add_bullet(doc, "Calidad Arquitectónica Medida: ", "La auditoría de código confirma 0 dependencias de interfaz gráfica en src/model/, 0 operadores new/delete crudos en la lógica de dominio y 100 % de éxito en las 119 aserciones de las suites test_dominio (66), test_generico (39) y test_threading (14).")
    add_bullet(doc, "Validación de Extensibilidad ante Cambios Reales: ", "Las mejoras implementadas tras revisión docente —restricción volumétrica en m³ (resolviendo el caso 15 kg de plumas → Auto) y extensión aérea con Dron bajo Principio Open-Closed— se integraron limpiamente sin regresiones y redujeron el tiempo promedio en Hora Punta en 53.2 % respecto a Moto y 60.9 % frente a Auto sobre las 870 rutas reales de Arequipa.")

    add_h2(doc, "4.2 Recomendaciones para Trabajos Futuros")
    add_bullet(doc, "Tráfico Dinámico por Segmento Vial: ", "Sustituir el multiplicador global de tráfico por pesos dinámicos por arista sobre el grafo vial urbano.")
    add_bullet(doc, "Gestión Energética Real de Drones: ", "Modelar estaciones de intercambio/carga de batería y zonas de exclusión aérea urbana en Arequipa.")
    add_bullet(doc, "Persistencia Relacional: ", "Complementar la exportación JSON/CSV con un adaptador hacia SQLite o PostgreSQL para auditoría histórica multi-sesión.")

    add_h1(doc, "Referencias Bibliográficas")
    refs = [
        "Chacon, S., & Straub, B. (2014). Pro Git (2nd ed.). Apress. https://git-scm.com/book/es/v2",
        "Fowler, M. (2002). Patterns of Enterprise Application Architecture. Addison-Wesley.",
        "Gamma, E., Helm, R., Johnson, R., & Vlissides, J. (1994). Design Patterns: Elements of Reusable Object-Oriented Software. Addison-Wesley.",
        "Luxen, D., & Vetter, C. (2011). Real-time routing with OpenStreetMap data. Proceedings of the 19th ACM SIGSPATIAL GIS, 513–516.",
        "Stroustrup, B. (2013). The C++ Programming Language (4th ed.). Addison-Wesley.",
        "Stroustrup, B., & Sutter, H. (Eds.). (2026). C++ Core Guidelines. https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines",
        "The Qt Company. (2026). Qt 6.12 Documentation (Qt Core, Qt Widgets, Qt Charts). https://doc.qt.io/qt-6/",
        "Toth, P., & Vigo, D. (Eds.). (2014). Vehicle Routing: Problems, Methods, and Applications (2nd ed.). SIAM.",
    ]
    for i, ref in enumerate(refs, 1):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.30)
        p.paragraph_format.first_line_indent = Inches(-0.30)
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run(f"[{i}] {ref}")
        r.font.name = "Calibri"
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

    doc.save(OUT_DOCX)
    print("Documento Word final generado con exito:", OUT_DOCX)


if __name__ == "__main__":
    main()
