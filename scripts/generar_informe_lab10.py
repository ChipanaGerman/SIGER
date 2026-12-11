# -*- coding: utf-8 -*-
"""
Generador del Informe Tecnico Completo para Laboratorio N.o 10 (TEO - UNSA)
Proyecto: SIGER (Sistema Integrado de Gestion y Simulacion de Entregas Rapidas)
Salida: teo/lab10/SIGER_Lab10_Informe.docx
"""

import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

OUT_DOCX = os.path.join("teo", "lab10", "SIGER_Lab10_Informe.docx")


# ── Helpers XML para Word profesional ────────────────────────────────────────

def set_cell_bg(cell, fill_hex):
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shd)


def set_cell_margins(cell, top=100, bottom=100, left=130, right=130):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)


def set_table_borders(table, color="CBD5E1", sz="4"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)


def prevent_row_split(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))


def repeat_header_row(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))


def add_page_number_to_run(run):
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls("w"))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls("w"))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls("w"))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls("w"))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)


def add_numpages_to_run(run):
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls("w"))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> NUMPAGES </w:instrText>' % nsdecls("w"))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls("w"))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls("w"))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)


# ── Helpers de contenido ─────────────────────────────────────────────────────

def add_h1(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.keep_with_next = True
    # Borde inferior sutil azul
    pPr = p._p.get_or_add_pPr()
    pBdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        f'<w:bottom w:val="single" w:sz="12" w:space="4" w:color="1E3A8A"/>'
        f'</w:pBdr>'
    )
    pPr.append(pBdr)
    r = p.add_run(text)
    r.bold = True
    r.font.name = "Calibri"
    r.font.size = Pt(14)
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
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0x1E, 0x40, 0xAF)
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
        rb.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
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
    p.paragraph_format.line_spacing = 1.12
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.bold = True
        rb.font.name = "Calibri"
        rb.font.size = Pt(10)
        rb.font.color.rgb = RGBColor(0x0F, 0x3D, 0x75)
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10)
    r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    return p


def add_callout(doc, title, text, border_hex="1E40AF", bg_hex="EFF6FF"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_bg(cell, bg_hex)
    set_cell_margins(cell, top=110, bottom=110, left=180, right=160)
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="none"/><w:bottom w:val="none"/><w:right w:val="none"/>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="{border_hex}"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(borders)
    prevent_row_split(tbl.rows[0])

    p_title = cell.paragraphs[0]
    p_title.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_title.paragraph_format.space_before = Pt(1)
    p_title.paragraph_format.space_after = Pt(3)
    rt = p_title.add_run(title)
    rt.bold = True
    rt.font.name = "Calibri"
    rt.font.size = Pt(10.5)
    rt.font.color.rgb = RGBColor(0x0F, 0x3D, 0x75)

    p_body = cell.add_paragraph()
    p_body.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_body.paragraph_format.space_before = Pt(0)
    p_body.paragraph_format.space_after = Pt(1)
    p_body.paragraph_format.line_spacing = 1.15
    rb = p_body.add_run(text)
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
    set_cell_margins(cell, top=100, bottom=100, left=160, right=140)
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="334155"/>'
        f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="334155"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="334155"/>'
        f'<w:left w:val="single" w:sz="16" w:space="0" w:color="38BDF8"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(borders)
    prevent_row_split(tbl.rows[0])

    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.line_spacing = 1.05
    rh = p.add_run(f"// {header}\n")
    rh.italic = True
    rh.font.name = "Consolas"
    rh.font.size = Pt(8.5)
    rh.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)

    rc = p.add_run(code_text)
    rc.font.name = "Consolas"
    rc.font.size = Pt(8.2)
    rc.font.color.rgb = RGBColor(0xF1, 0xF5, 0xF9)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(5)


def add_styled_table(doc, headers, rows, col_widths, font_size=8.8):
    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    set_table_borders(tbl)

    # Cabecera
    hdr_row = tbl.rows[0]
    repeat_header_row(hdr_row)
    prevent_row_split(hdr_row)
    for j, htxt in enumerate(headers):
        cell = hdr_row.cells[j]
        cell.width = Inches(col_widths[j])
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_bg(cell, "0F3D75")
        set_cell_margins(cell, top=90, bottom=90, left=100, right=100)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(htxt)
        r.bold = True
        r.font.name = "Calibri"
        r.font.size = Pt(font_size)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    # Filas de datos
    for i, rdata in enumerate(rows):
        row = tbl.rows[i + 1]
        prevent_row_split(row)
        bg = "FFFFFF" if i % 2 == 0 else "F8FAFC"
        for j, val in enumerate(rdata):
            cell = row.cells[j]
            cell.width = Inches(col_widths[j])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            set_cell_bg(cell, bg)
            set_cell_margins(cell, top=75, bottom=75, left=100, right=100)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.08
            r = p.add_run(val)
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


def add_figure(doc, img_path, caption, width_in=6.3):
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


# ── Construcción principal del documento ─────────────────────────────────────

def main():
    doc = Document()

    # Márgenes y encabezados/pies
    for section in doc.sections:
        section.top_margin = Inches(0.85)
        section.bottom_margin = Inches(0.85)
        section.left_margin = Inches(0.95)
        section.right_margin = Inches(0.95)
        section.different_first_page_header_footer = True

        # Header interior
        hdr = section.header
        ph = hdr.paragraphs[0]
        ph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        rh = ph.add_run("UNSA · EPIS · Tecnología de Objetos | Práctica de Laboratorio N.° 10 — SIGER")
        rh.font.name = "Calibri"
        rh.font.size = Pt(8.5)
        rh.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

        # Footer interior con número de página
        ftr = section.footer
        pf = ftr.paragraphs[0]
        pf.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r1 = pf.add_run("teo/lab10/ | Página ")
        r1.font.name = "Calibri"
        r1.font.size = Pt(8.5)
        r1.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
        r_pg = pf.add_run()
        r_pg.font.name = "Calibri"
        r_pg.font.size = Pt(8.5)
        r_pg.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
        add_page_number_to_run(r_pg)
        r2 = pf.add_run(" de ")
        r2.font.name = "Calibri"
        r2.font.size = Pt(8.5)
        r2.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
        r_np = pf.add_run()
        r_np.font.name = "Calibri"
        r_np.font.size = Pt(8.5)
        r_np.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
        add_numpages_to_run(r_np)

    # =========================================================================
    # PORTADA ACADÉMICA FORMAL
    # =========================================================================
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA")
    r.bold = True
    r.font.name = "Calibri"
    r.font.size = Pt(16)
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
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run("PRÁCTICA DE LABORATORIO N.° 10")
    r.bold = True
    r.font.name = "Calibri"
    r.font.size = Pt(13)
    r.font.color.rgb = RGBColor(0xB9, 0x1C, 0x1C)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(8)
    r = p.add_run("Proyecto de Investigación Formativa I:\nFormulación, Diseño Orientado a Objetos y Prototipo MVC")
    r.bold = True
    r.font.name = "Calibri"
    r.font.size = Pt(17)
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    add_callout(
        doc,
        "PROYECTO: SIGER — Sistema Integrado de Gestión y Simulación de Entregas Rápidas",
        "Plataforma de escritorio en C++17 y Qt 6.12 para la gestión logística de última milla en Arequipa Metropolitana "
        "con jerarquías polimórficas, estructuras genéricas thread-safe, arquitectura MVC y enrutamiento vial OSRM.",
        border_hex="0F3D75",
        bg_hex="EFF6FF",
    )

    # Tabla de Integrantes y Ficha Técnica
    add_styled_table(
        doc,
        ["Integrantes del Equipo", "Correo Institucional", "Rol en Diseño e Incremento (Lab 10)"],
        [
            ["German Arturo Chipana Jeronimo", "gchipanaj@unsa.edu.pe", "Arquitectura MVC, Controladores, GUI Qt6, Integración Git"],
            ["Leonardo Juan Jose Baca Calsin", "lbacac@unsa.edu.pe", "Modelado de Dominio POO (Vehículo, Paquete, Pedido) y Tarifas"],
            ["Giovanni Patrick Mejia Rondan", "gmejiar@unsa.edu.pe", "Templates Genéricos (Cola<T>, Repositorio, Ruta), Singleton OSRM"],
            ["Renato Xavier Ponce Llerena", "rponcel@unsa.edu.pe", "Prototipo de Flujo Concurrente, Pruebas de Integridad y Trazabilidad"],
        ],
        [2.25, 1.75, 2.50],
        font_size=9.0,
    )

    add_styled_table(
        doc,
        ["Atributo de Identificación", "Valor Verificado del Entregable"],
        [
            ["Asignatura / Unidad", "Tecnología de Objetos — Unidad III, Capítulo III (Tema 18)"],
            ["Fecha de Presentación", "10 de diciembre de 2026"],
            ["Convención de Repositorio", "teo/lab10/ (Rama principal: main)"],
            ["URL del Repositorio", "https://github.com/ChipanaGerman/SIGER"],
            ["URL del Commit Base Evaluado", "https://github.com/ChipanaGerman/SIGER/commit/947eef8"],
            ["Estándar C++ (Justificado)", "C++17 (CMAKE_CXX_STANDARD 17) — compatible ABI con Qt 6.12.0 MinGW-w64"],
            ["Versiones de Software", "MinGW-w64 GCC 13.1.0 | Qt 6.12.0 (Core, Widgets, Charts) | CMake 4.1.0 | Ninja 1.12.1 | Git 2.49.0"],
            ["Licenciamiento", "Código propio: Licencia MIT (LICENSE) | Qt6: LGPLv3 | Datos OSRM/OSM: ODbL 1.0"],
        ],
        [2.10, 4.40],
        font_size=9.0,
    )

    doc.add_page_break()

    # =========================================================================
    # 1. PROTOCOLO BREVE DE INVESTIGACIÓN FORMATIVA
    # =========================================================================
    add_h1(doc, "1. Protocolo Breve de Investigación Formativa")

    add_h2(doc, "1.1 Selección de Necesidad Real y Delimitación")
    add_p(
        doc,
        "El crecimiento del comercio electrónico y el reparto de última milla en ciudades con topología vial compleja, "
        "como Arequipa Metropolitana, genera cuellos de botella en pequeñas y medianas empresas de mensajería y reparto "
        "urbano. En operaciones cotidianas, la asignación de pedidos a repartidores suele realizarse de forma manual, "
        "considerando únicamente intuición geográfica o solo el peso en kilogramos, lo cual provoca subutilización de "
        "flota, incompatibilidad física de carga y ausencia de trazabilidad entre recepción, enrutamiento y despacho."
    )
    add_styled_table(
        doc,
        ["Dimensión", "Delimitación Precisa del Estudio (SIGER — Arequipa)"],
        [
            ["Necesidad Productiva / Urbana", "Optimización del despacho, asignación compatible de vehículos y cálculo tarifario en entregas urbanas de última milla."],
            ["Población y Contexto", "Operadores de despacho y flota heterogénea (moto, automóvil, camión y dron) operando sobre 30 nodos representativos de Arequipa Metropolitana."],
            ["Variables e Indicadores", "Independiente: arquitectura OO/MVC con asignación por capacidad dual y ruteo OSRM. Dependientes: exactitud de asignación (%), latencia de flujo MVC (ms), separación de capas (dependencias UI en Modelo) y cobertura vial (%)."],
            ["Alcance del Prototipo (Lab 10)", "Aplicación de escritorio C++17/Qt6 con compilación out-of-tree en build/, incremento funcional Vista–Controlador–Modelo, matriz de trazabilidad y plan de pruebas verificable."],
        ],
        [2.0, 4.5],
    )

    add_h2(doc, "1.2 Pregunta de Investigación")
    add_callout(
        doc,
        "Pregunta de Investigación (P-1)",
        "¿En qué medida una arquitectura orientada a objetos en C++17 bajo el patrón MVC, con jerarquías polimórficas "
        "de flota, estructuras genéricas thread-safe y enrutamiento vial real precalculado (OSRM), garantiza la "
        "asignación exacta por capacidad, la trazabilidad operativa y la baja latencia de respuesta en la gestión de "
        "pedidos urbanos de última milla en Arequipa Metropolitana?",
    )

    add_h2(doc, "1.3 Planteamiento, Justificación, Objetivos e Hipótesis")
    add_p(
        doc,
        "Las soluciones comerciales de logística suelen operar como cajas negras acopladas a servicios en la nube de alto "
        "costo, mientras que los prototipos académicos básicos frecuentemente mezclan la lógica de dominio dentro de "
        "formularios gráficos y calculan distancias euclídeas irreales (línea recta). Esta carencia de separación "
        "arquitectónica eleva el costo de cambio al incorporar nuevas reglas tarifarias, restricciones de carga o nuevos "
        "tipos de vehículos.",
        bold_prefix="Planteamiento del Problema: "
    )
    add_p(
        doc,
        "El proyecto SIGER se justifica técnica y académicamente porque aplica los principios de programación orientada "
        "a objetos (abstracción, encapsulamiento, polimorfismo), gestión segura de memoria mediante RAII y diseño "
        "desacoplado MVC sobre un escenario real de Arequipa con 870 rutas precalculadas desde OpenStreetMap (OSRM), "
        "permitiendo simular escenarios controlados sin depender de conectividad continua ni costos por API.",
        bold_prefix="Justificación: "
    )
    add_p(
        doc,
        "Formular, diseñar e implementar el prototipo arquitectónico MVC de SIGER en C++17 y Qt 6.12 para gestionar "
        "pedidos urbanos de última milla en Arequipa con validación de capacidades, cálculo tarifario modular y "
        "trazabilidad verificable en Git.",
        bold_prefix="Objetivo General (OG): "
    )
    add_bullet(doc, "OE-1 (Formulación y Requisitos): ", "Delimitar el problema logístico, sistematizar al menos cinco antecedentes y especificar requerimientos funcionales/no funcionales con criterios de aceptación y trazabilidad.")
    add_bullet(doc, "OE-2 (Modelado POO): ", "Diseñar las jerarquías abstractas Vehiculo y Paquete, junto con Pedido y Repartidor, garantizando polimorfismo, encapsulamiento y gestión segura de memoria.")
    add_bullet(doc, "OE-3 (Arquitectura MVC y Patrones): ", "Estructurar la separación estricta Modelo–Vista–Controlador e identificar patrones creacionales y estructurales pertinentes sin sobreingeniería.")
    add_bullet(doc, "OE-4 (Incremento Funcional y Calidad): ", "Implementar un flujo funcional completo Vista → Controlador → Modelo compilado con CMake fuera del árbol y validado con un plan inicial de pruebas.")
    add_p(
        doc,
        "Si se modela el dominio logístico mediante clases abstractas polimórficas, contenedores genéricos seguros y una "
        "separación estricta MVC conectada a una caché vial OSRM, entonces el prototipo ejecutará el ciclo completo de "
        "registro, asignación válida y visualización con cero acoplamiento visual en el Modelo, latencia de interfaz "
        "inferior a 50 ms y 100 % de exactitud en validaciones de capacidad.",
        bold_prefix="Hipótesis / Proposición de Trabajo: "
    )

    # =========================================================================
    # 2. MATRIZ DE ANTECEDENTES Y REFERENCIAS (6 FUENTES)
    # =========================================================================
    add_h1(doc, "2. Revisión de Antecedentes y Matriz Comparativa")
    add_p(
        doc,
        "Se analizaron seis fuentes científicas y técnicas de referencia en optimización de rutas vehiculares (VRP), "
        "enrutamiento OpenStreetMap, arquitectura orientada a objetos, patrones de diseño e interfaces reactivas en C++/Qt. "
        "La síntesis evidencia la brecha entre algoritmos puramente matemáticos y arquitecturas de software mantenibles."
    )

    add_styled_table(
        doc,
        ["Fuente (Autor, Año)", "Objetivo", "Método", "Tecnología", "Resultado", "Limitación", "Aporte a SIGER"],
        [
            [
                "1. Toth & Vigo (2014). Vehicle Routing: Problems, Methods, and Applications.",
                "Formalizar variantes del VRP capacitado (CVRP) en logística de distribución.",
                "Modelado matemático y análisis de heurísticas constructivas y metaheurísticas.",
                "Modelos de programación entera y grafos viales.",
                "Establece restricciones formales de capacidad y ventanas para flota heterogénea.",
                "Enfoque algorítmico abstracto; no define arquitectura de software ni interfaz.",
                "Fundamenta la restricción dual de capacidad (peso y volumen) al asignar vehículos en SIGER."
            ],
            [
                "2. Luxen & Vetter (2011). Real-time routing with OpenStreetMap data (ACM).",
                "Calcular rutas viales rápidas sobre grafos urbanos reales de gran escala.",
                "Contraction Hierarchies aplicadas a la red vial de OpenStreetMap (OSRM).",
                "C++, OpenStreetMap y motor OSRM.",
                "Consultas punto a punto en milisegundos respetando sentidos y giros reales.",
                "Requiere servidor activo en línea o preprocesamiento previo para uso offline.",
                "Inspira el precalculado offline de 870 rutas reales entre 30 nodos de Arequipa (JSON)."
            ],
            [
                "3. Gamma et al. (1994). Design Patterns: Elements of Reusable OO Software.",
                "Estandarizar soluciones reutilizables para diseño orientado a objetos.",
                "Catálogo clasificado en patrones creacionales, estructurales y de comportamiento.",
                "POO clásica (C++ / Smalltalk).",
                "23 patrones documentados con participantes, consecuencias y compromisos.",
                "La aplicación indiscriminada puede introducir complejidad innecesaria.",
                "Guía la selección mesurada de Factory Method/Singleton (creacionales) y Facade/Adapter (estructurales)."
            ],
            [
                "4. Fowler (2002). Patterns of Enterprise Application Architecture.",
                "Organizar sistemas complejos separando lógica de dominio y presentación.",
                "Análisis comparativo de capas arquitectónicas y patrón MVC.",
                "Arquitecturas empresariales OO.",
                "Demuestra reducción de acoplamiento y mayor testabilidad del Modelo puro.",
                "Exige disciplina estricta para evitar lógica de negocio en controladores o vistas.",
                "Sustenta la separación física en src/model, src/controller y src/view en CMake."
            ],
            [
                "5. Stroustrup & Sutter (2013/2026). The C++ Language & Core Guidelines.",
                "Promover C++ moderno seguro en memoria, genérico y eficiente.",
                "Directrices basadas en RAII, templates y programación de sistemas sin fugas.",
                "C++17/C++20, STL, smart pointers.",
                "Elimina gestión manual cruda (new/delete) conservando alto rendimiento.",
                "Curva de aprendizaje elevada en concurrencia y reglas de propiedad.",
                "Sustenta unique_ptr/shared_ptr/weak_ptr, templates Cola<T>/Repositorio y std::mutex."
            ],
            [
                "6. The Qt Company (2026). Qt 6 Documentation (Widgets, Graphics & Charts).",
                "Proveer un framework multiplataforma para GUI reactivas en C++.",
                "Sistema meta-objeto Signals & Slots y escena gráfica 2D.",
                "Qt 6.12 (Core, Widgets, Charts).",
                "Comunicación asíncrona segura entre hilos/controladores y vista 2D fluida.",
                "Requiere moc (Meta-Object Compiler) y cuidado al cruzar hilos hacia UI.",
                "Sustenta el Cockpit interactivo, MapaView 2D, DashboardView y PedidoController."
            ],
        ],
        [1.00, 0.84, 0.92, 0.88, 0.88, 0.86, 1.12],
        font_size=7.4,
    )

    # =========================================================================
    # 3. MÉTODO, ACTORES, INDICADORES Y ÉTICA
    # =========================================================================
    add_h1(doc, "3. Método de Evaluación, Actores, Indicadores y Ética")

    add_h2(doc, "3.1 Actores del Sistema")
    add_styled_table(
        doc,
        ["Actor", "Tipo", "Responsabilidades e Interacción con SIGER"],
        [
            ["Operador Logístico", "Primario (Humano)", "Registra pedidos (origen, destino, peso, volumen, fragilidad), consulta tarifas estimadas, ejecuta lotes demo y supervisa tablero."],
            ["Agente Repartidor / Flota", "Secundario (Sistema/Entidad)", "Representa vehículos concretos (Moto, Auto, Camión, Dron) que validan compatibilidad de carga y atienden pedidos."],
            ["Motor OSRM Offline", "Externo (Datos)", "Provee la base precalculada de 870 trayectorias viales reales (waypoints, distancia en metros y duración) de Arequipa."],
            ["Auditor / Investigador", "Secundario (Humano)", "Ejecuta la batería CTest, revisa trazabilidad Git y exporta reportes CSV/JSON para validar indicadores."],
        ],
        [1.55, 1.35, 3.60],
    )

    add_h2(doc, "3.2 Procedimiento, Datos e Indicadores de Evaluación")
    add_p(
        doc,
        "El procedimiento de evaluación consiste en: (a) compilar limpiamente el proyecto fuera del árbol en build/ "
        "mediante CMake y Ninja; (b) ejecutar un recorrido de extremo a extremo desde el formulario GUI hasta el modelo "
        "y retorno a tabla/mapa; y (c) ejecutar las suites automatizadas CTest registrando tiempos, aserciones y métricas. "
        "Los datos de entrada combinan 30 nodos reales de Arequipa Metropolitana (Plaza de Armas, UNSA Ingenierías, "
        "Yanahuara, Cayma, Porongoche, Sachaca, Cerro Colorado, entre otros) con cargas sintéticas representativas "
        "(documentos de 1.2 kg hasta mobiliario de 450 kg y casos límite volumétricos)."
    )

    add_styled_table(
        doc,
        ["ID", "Dimensión", "Indicador Definido", "Fórmula / Criterio de Medición", "Meta (Lab 10)"],
        [
            ["IND-01", "Exactitud", "Tasa de asignación válida de vehículo", "(Asignaciones válidas en capacidad / Total pruebas) × 100", "100 %"],
            ["IND-02", "Arquitectura", "Acoplamiento UI en capa Modelo", "Número de includes Qt Widgets/Charts en src/model/", "0 dependencias"],
            ["IND-03", "Tiempo / Respuesta", "Latencia de ciclo Vista→Ctrl→Modelo→Vista", "Tiempo desde sigNuevoPedido hasta fila visible en tabla", "< 50 ms"],
            ["IND-04", "Cobertura Vial", "Disponibilidad de rutas OSRM Arequipa", "Pares origen–destino resueltos offline / 870 pares", "870 / 870 (100 %)"],
            ["IND-05", "Utilidad / Usabilidad", "Tiempo de creación de escenario de prueba", "Tiempo en registrar lote de 10 pedidos vía Lote Demo", "< 10 s (1 clic)"],
        ],
        [0.65, 1.05, 1.75, 2.00, 1.05],
        font_size=8.3,
    )

    add_h2(doc, "3.3 Consideraciones Éticas, Privacidad y Licencias")
    add_bullet(doc, "Privacidad de Datos: ", "Todos los nombres de repartidores, placas vehiculares y descripciones de carga utilizados en las simulaciones y pruebas son 100 % sintéticos. No se almacenan ni procesan datos personales reales de clientes ni direcciones domiciliarias privadas.")
    add_bullet(doc, "Transparencia Metodológica: ", "Las métricas reportadas provienen de ejecuciones reales de compilación y CTest reproducibles desde el repositorio; las limitaciones (p. ej. uso de caché estática OSRM sin tráfico en vivo) se declaran explícitamente.")
    add_bullet(doc, "Cumplimiento de Licencias: ", "El código propio de SIGER se publica bajo licencia MIT (archivo LICENSE). Las bibliotecas Qt 6.12 se enlazan dinámicamente respetando LGPLv3, y la topología derivada de OpenStreetMap/OSRM respeta atribución ODbL 1.0.")

    # =========================================================================
    # 4. REQUERIMIENTOS, CRITERIOS DE ACEPTACIÓN Y TRAZABILIDAD INICIAL
    # =========================================================================
    add_h1(doc, "4. Especificación de Requerimientos y Matriz de Trazabilidad")

    add_h2(doc, "4.1 Requerimientos Funcionales (RF) y No Funcionales (RNF)")
    add_styled_table(
        doc,
        ["ID", "Descripción del Requerimiento", "Criterio de Aceptación Verificable"],
        [
            ["RF-01", "Registro de pedidos con origen, destino, tipo, peso y descripción.", "FormPedido valida peso > 0, asigna descripción por defecto si está vacía y calcula distancia/tarifa al instante."],
            ["RF-02", "Jerarquía polimórfica de vehículos y verificación de capacidad.", "Moto, Auto, Camion (y extensión Dron) sobrescriben calcularCosto(), getTipo(), calcularTiempoEntrega() y puedeCargar()."],
            ["RF-03", "Cálculo dinámico de tarifas según distancia, peso y fragilidad.", "IEstrategiaTarifa permite conmutar entre Estándar, Frágil y Pesada sin modificar la clase Pedido."],
            ["RF-04", "Consulta de rutas viales reales de Arequipa en modo offline.", "ServicioRutas carga 870 rutas de JSON en memoria y retorna waypoints y distancia en km sin conexión a internet."],
            ["RF-05", "Almacenamiento en repositorio y cola genérica segura.", "Cola<T> y Repositorio<T, Key> mantienen integridad FIFO y búsqueda por lambdas sin pérdida de elementos."],
            ["RF-06", "Flujo MVC completo Vista → Controlador → Modelo.", "Al registrar pedido en GUI, PedidoController invoca GestorPedidos::registrarPedido() y actualiza DashboardView por señales."],
            ["RF-07", "Visualización interactiva 2D de nodos, rutas y flota.", "MapaView dibuja los 30 nodos de Arequipa, polilíneas viales y marcadores de estado sin congelar la UI."],
            ["RF-08", "Persistencia y exportación de sesión en JSON y CSV.", "Ctrl+S/Ctrl+O serializa y restaura pedidos en JSON; Exportar CSV genera archivo UTF-8 con BOM."],
            ["RNF-01", "Separación estricta de arquitectura MVC.", "Los archivos en src/model/ compilan como librería pura y el target test_dominio enlaza solo Qt6::Core (0 Widgets)."],
            ["RNF-02", "Gestión segura de memoria (RAII) sin fugas.", "Cero new/delete crudos en lógica de negocio; uso exclusivo de unique_ptr, shared_ptr y weak_ptr."],
            ["RNF-03", "Usabilidad operativa mediante atajos y lote demo.", "Operador alterna Cockpit (F10), Modo Oscuro (Ctrl+D) y genera lote demo de prueba en un clic."],
            ["RNF-04", "Compilación reproducible out-of-tree con CMake.", "cmake -S . -B build -G Ninja && cmake --build build compila sin errores ni advertencias críticas."],
            ["RNF-05", "Gestión de configuración, Git y licencias abiertas.", "Repositorio contiene LICENSE, README, teo/lab10/ y commits granulares con autoría del equipo."],
        ],
        [0.60, 2.75, 3.15],
        font_size=8.2,
    )

    add_h2(doc, "4.2 Matriz de Trazabilidad Inicial")
    add_styled_table(
        doc,
        ["Req.", "Obj./Preg.", "Módulo / Clases Involucradas", "Caso de Prueba / Verificación", "Indicador"],
        [
            ["RF-01", "OE-1 / P-1", "FormPedido, PedidoController, Pedido, Paquete", "Registro manual y Lote Demo en GUI", "IND-03"],
            ["RF-02", "OE-2 / P-1", "Vehiculo, Moto, Auto, Camion, Dron, Repartidor", "test_dominio (Polimorfismo y Capacidad)", "IND-01"],
            ["RF-03", "OE-2 / P-1", "IEstrategiaTarifa y subclases Strategy", "test_dominio (test_estrategias_tarifa)", "IND-01"],
            ["RF-04", "OE-3 / P-1", "ServicioRutas, RutaUrbana, MapaView", "test_generico (ServicioRutas OSRM)", "IND-04"],
            ["RF-05", "OE-3 / P-1", "Cola<T>, Repositorio<T, Key>, GestorPedidos", "test_generico + test_threading", "IND-01"],
            ["RF-06", "OE-4 / P-1", "FormPedido → PedidoController → GestorPedidos → DashboardView", "Prueba funcional de flujo MVC completo", "IND-03"],
            ["RF-07", "OE-4 / P-1", "MapaView, FlotaView, EstadisticasView", "Inspección visual de ejecución SIGER.exe", "IND-05"],
            ["RF-08", "OE-4 / P-1", "MainWindow (JSON), DashboardView (CSV)", "Prueba funcional Ctrl+S / Ctrl+O / CSV", "IND-05"],
            ["RNF-01", "OE-3 / P-1", "CMakeLists.txt (src/model separado de src/view)", "Compilación de targets CTest sin Widgets", "IND-02"],
            ["RNF-02", "OE-2 / P-1", "VehiculoFactory, ISubject, GestorPedidos", "Ejecución CTest completa sin fallos/crashes", "IND-02"],
            ["RNF-03", "OE-4 / P-1", "MainWindow, FormPedido, ControlPanel", "Flujo demo F10 / Ctrl+D / Lote Demo", "IND-05"],
            ["RNF-04", "OE-1 / P-1", "CMakeLists.txt, build/", "cmake --build build && ctest", "IND-02"],
            ["RNF-05", "OE-3 / P-1", "LICENSE, README.md, teo/lab10/", "Auditoría git log y estructura repo", "IND-02"],
        ],
        [0.60, 0.85, 2.25, 2.05, 0.75],
        font_size=8.0,
    )

    # =========================================================================
    # 5. DISEÑO ORIENTADO A OBJETOS, MVC, PATRONES CANDIDATOS Y PROTOTIPOS
    # =========================================================================
    add_h1(doc, "5. Diseño Orientado a Objetos, Arquitectura MVC y Prototipos")

    add_h2(doc, "5.1 Diagrama de Clases del Dominio POO")
    add_p(
        doc,
        "El modelo de dominio se apoya en dos clases base abstractas puras (Vehiculo y Paquete) con destructores "
        "virtuales y métodos puros (= 0) que obligan a cada subclase concreta a implementar su lógica tarifaria, "
        "velocidad y prioridad. Pedido encapsula la composición con std::shared_ptr<Paquete> y valida compatibilidad "
        "con los vehículos disponibles."
    )
    add_figure(
        doc,
        os.path.join("teo", "lab10", "diagrams", "diagrama_clases_lab10.png"),
        "Figura 1. Diagrama de clases de dominio POO, templates propios (Cola<T>, Repositorio) y patrones de SIGER.",
        width_in=6.4,
    )

    add_h2(doc, "5.2 Arquitectura MVC (Modelo–Vista–Controlador)")
    add_p(
        doc,
        "La separación MVC es estricta en código y en CMake: la capa Vista (src/view/) jamás accede ni modifica "
        "directamente repositorios o colas del Modelo (src/model/). Toda mutación ingresa por señales Qt hacia la "
        "capa Controlador (src/controller/), que invoca al Modelo y reemite actualizaciones desacopladas mediante "
        "el contrato IObserver."
    )
    add_figure(
        doc,
        os.path.join("teo", "lab10", "diagrams", "arquitectura_mvc_lab10.png"),
        "Figura 2. Flujo arquitectónico Vista → Controlador → Modelo implementado en el prototipo SIGER.",
        width_in=6.4,
    )

    add_h2(doc, "5.3 Identificación de Patrones Candidatos (Sin Forzar Aplicación)")
    add_styled_table(
        doc,
        ["Categoría", "Patrón Candidato", "Justificación Real en el Dominio SIGER"],
        [
            [
                "Creacional (1)",
                "Factory Method + Registro (VehiculoFactory / FactoriaVehiculos)",
                "Evita que el controlador o inicializador acople new Moto() / new Auto() / new Camion(); centraliza la creación polimórfica y habilita extensibilidad futura (como DronFactory)."
            ],
            [
                "Creacional (2)",
                "Singleton (ServicioRutas::instancia())",
                "Evita duplicar en memoria los ~6.89 MB del JSON de 870 rutas viales OSRM; garantiza instancia única thread-safe mediante inicialización estática local de C++17."
            ],
            [
                "Estructural (1)",
                "Facade (GestorPedidos)",
                "Provee una interfaz unificada sencilla (registrarPedido, cancelarPedido, getEstadisticas) ocultando la coordinación interna entre Repositorio<T, Key>, Cola<T> e ISubject."
            ],
            [
                "Estructural (2)",
                "Adapter (ServicioRutas como adaptador OSRM)",
                "Adapta el formato JSON externo de OpenStreetMap/OSRM (coordenadas lon/lat y geometrías GeoJSON) hacia estructuras propias RutaUrbana y QPointF consumibles por Qt."
            ],
            [
                "Comportamiento (Ref. Lab 11)",
                "Strategy (IEstrategiaTarifa) y Observer (ISubject/IObserver)",
                "Identificados para desacoplar políticas dinámicas de cálculo tarifario y notificación reactiva hacia la GUI sin ciclos de referencia (weak_ptr)."
            ],
        ],
        [1.15, 1.95, 3.40],
        font_size=8.3,
    )

    add_h2(doc, "5.4 Prototipos y Capturas de la Interfaz (Qt 6.12)")
    add_p(
        doc,
        "Se validó el diseño visual con un prototipo funcional en Qt6 compuesto por panel de registro de pedidos, "
        "tabla operativa en tiempo real, mapa 2D con los 30 nodos de Arequipa y vista de monitoreo de flota."
    )
    add_figure(
        doc,
        os.path.join("img", "Captura de pantalla 2026-11-16 163914.png"),
        "Figura 3. Prototipo de interfaz principal de SIGER: formulario de registro, mapa vial de Arequipa y tabla de pedidos.",
        width_in=6.1,
    )
    add_figure(
        doc,
        os.path.join("img", "Captura de pantalla 2026-11-16 164211.png"),
        "Figura 4. Vista de monitoreo de flota con tarjetas individuales por vehículo y estado operativo.",
        width_in=6.1,
    )

    # =========================================================================
    # 6. INCREMENTO FUNCIONAL MVC Y PLAN INICIAL DE PRUEBAS
    # =========================================================================
    add_h1(doc, "6. Incremento Funcional MVC, CMake y Plan Inicial de Pruebas")

    add_h2(doc, "6.1 Recorrido Verificado Vista → Controlador → Modelo")
    add_p(
        doc,
        "El incremento funcional recorre las tres capas sin violar encapsulamiento: (1) FormPedido captura los datos "
        "del operador y emite sigNuevoPedido(...); (2) MainWindow conecta dicha señal con "
        "PedidoController::slotAgregarPedido(...); (3) el controlador instancia Paquete y Pedido y delega a "
        "GestorPedidos::registrarPedido(pedido); (4) GestorPedidos guarda en Repositorio, encola en Cola<T> y "
        "notifica por IObserver::onEvento(PEDIDO_NUEVO); y (5) PedidoController emite pedidoAgregado(...) para "
        "reflejar la nueva fila en DashboardView."
    )

    add_code_block(
        doc,
        "src/view/MainWindow.cpp & src/controller/PedidoController.cpp — Flujo MVC real",
        "// 1. Conexión Vista -> Controlador -> Vista en MainWindow::conectarSignalsSlots()\n"
        "connect(m_formPedido, &FormPedido::sigNuevoPedido,\n"
        "        m_pedidoCtrl.get(), &PedidoController::slotAgregarPedido);\n"
        "connect(m_pedidoCtrl.get(), &PedidoController::pedidoAgregado,\n"
        "        m_dashboardView, &DashboardView::slotAgregarFila);\n\n"
        "// 2. Registro en Modelo desde PedidoController::slotAgregarPedido(...)\n"
        "auto pedido = std::make_shared<Pedido>(id, paquete, origen.toStdString(),\n"
        "                                       destino.toStdString(), distancia, vehiculoReq);\n"
        "m_gestor->registrarPedido(pedido); // Persiste en Repositorio<T> y notifica IObserver"
    )

    add_h2(doc, "6.2 Configuración CMake Out-of-Tree")
    add_code_block(
        doc,
        "CMakeLists.txt — Separación estricta de MODEL_SOURCES y compilación en build/",
        "set(CMAKE_CXX_STANDARD 17)\n"
        "set(CMAKE_CXX_STANDARD_REQUIRED ON)\n"
        "find_package(Qt6 REQUIRED COMPONENTS Core Widgets Charts)\n"
        "add_executable(SIGER src/main.cpp ${MODEL_SOURCES} ${CONTROLLER_SOURCES} ${VIEW_SOURCES} resources.qrc)\n"
        "enable_testing()\n"
        "add_executable(test_dominio tests/test_dominio.cpp ${MODEL_SOURCES})"
    )

    add_h2(doc, "6.3 Plan Inicial de Pruebas y Evidencia de Ejecución")
    add_styled_table(
        doc,
        ["Suite / Prueba", "Objetivo de Validación", "Entradas / Caso", "Resultado Esperado", "Estado Verificado"],
        [
            ["test_dominio", "Polimorfismo Vehiculo/Paquete, capacidades y Strategy.", "Moto/Auto/Camion/Dron, 15 kg plumas vs 0.18 m³.", "100 % aserciones aprobadas.", "PASSED (66/66 aserciones, 0.04 s)"],
            ["test_generico", "Cola<T> FIFO, Repositorio con lambdas, Ruta y Singleton OSRM.", "1000 ops, búsqueda lambda, pares Arequipa.", "Integridad FIFO y rutas > 20 waypoints.", "PASSED (39/39 aserciones, 0.60 s)"],
            ["test_threading", "Concurrencia en Cola<T>, Productor/Consumidor y balanceo.", "9 pedidos simultáneos entre múltiples hilos.", "0 pérdidas, distribución balanceada.", "PASSED (14/14 aserciones, 1.24 s)"],
            ["Flujo Manual MVC", "Registro completo desde FormPedido hasta DashboardView.", "Pedido Plaza de Armas → Yanahuara.", "Fila coloreada, tarifa y ruta en < 50 ms.", "VERIFICADO en SIGER.exe"],
        ],
        [1.05, 1.55, 1.35, 1.30, 1.25],
        font_size=8.1,
    )

    # =========================================================================
    # 7. RESPUESTAS A LAS 5 PREGUNTAS DE ANÁLISIS (SECCIÓN 6 DE LAB 10)
    # =========================================================================
    add_h1(doc, "7. Respuestas a las Preguntas de Análisis (Guía Lab 10)")

    add_p(
        doc,
        "La matriz de antecedentes demuestra que, si bien existen algoritmos teóricos de ruteo capacitado (Toth & Vigo, "
        "2014) y motores de cálculo vial sobre OpenStreetMap (Luxen & Vetter, 2011), persiste una brecha práctica en "
        "aplicaciones de escritorio educativas y para pymes locales: la falta de integración entre restricciones reales "
        "de capacidad física (peso y volumen), rutas urbanas reales de ciudades como Arequipa y una arquitectura OO "
        "desacoplada bajo MVC con garantías de seguridad de memoria en C++.",
        bold_prefix="1. ¿Qué vacío o necesidad demuestra la revisión de antecedentes? "
    )
    add_p(
        doc,
        "Existe una alineación directa uno-a-uno documentada en la Matriz de Trazabilidad (Sección 4.2): la pregunta "
        "central (P-1) se descompone en cuatro objetivos específicos (OE-1 a OE-4); estos derivan en 8 requerimientos "
        "funcionales y 5 no funcionales con criterios de aceptación explícitos, y cada requerimiento se vincula con un "
        "indicador medible (IND-01 a IND-05) que será evaluado empíricamente mediante CTest y escenarios controlados.",
        bold_prefix="2. ¿Cómo se relacionan pregunta, objetivos, requerimientos e indicadores? "
    )
    add_p(
        doc,
        "Con el prototipo se validan cuatro supuestos críticos: (a) que el Modelo puro en C++17 compila y se prueba "
        "de manera autónoma sin depender de Qt Widgets; (b) que la caché JSON offline de 870 rutas OSRM ofrece tiempos "
        "de consulta instantáneos sin requerir acceso a internet en la demostración; (c) que el flujo Signal/Slot + "
        "IObserver mantiene latencia imperceptible para el usuario; y (d) que los criterios de capacidad previenen "
        "asignaciones físicamente inválidas.",
        bold_prefix="3. ¿Qué supuestos deben validarse con el prototipo? "
    )
    add_p(
        doc,
        "En privacidad, el riesgo de exponer direcciones o datos de clientes reales se mitiga utilizando exclusivamente "
        "nodos urbanos públicos de Arequipa y cargas sintéticas. En licencias, existe riesgo de incompatibilidad al "
        "combinar código propio con Qt 6.12 y datos cartográficos OSM: se mitiga declarando licencia MIT para el código "
        "propio (archivo LICENSE), respetando enlace dinámico LGPLv3 para Qt6 y atribución ODbL 1.0 para la topología OSRM.",
        bold_prefix="4. ¿Qué riesgos éticos, de privacidad o licencia existen? "
    )
    add_p(
        doc,
        "El historial del repositorio (https://github.com/ChipanaGerman/SIGER) registra 33 commits progresivos e "
        "incrementales con mensajes semánticos (chore(setup), feat(dominio), feat(generico), feat(threading), "
        "feat(mvc-gui), fix(core), docs), participación documentada de los integrantes del equipo y evolución "
        "verificable desde el esqueleto CMake inicial (commit 1d2ecb5) hasta las mejoras posteriores.",
        bold_prefix="5. ¿Qué evidencia de Git muestra un proceso de desarrollo real? "
    )

    # =========================================================================
    # 8. GESTIÓN DEL PROYECTO: GIT, DECISIONES, RIESGOS Y CRONOGRAMA
    # =========================================================================
    add_h1(doc, "8. Gestión del Proyecto: Evidencia Git, Decisiones, Riesgos y Cronograma")

    add_h2(doc, "8.1 Evidencia Verificada en Git")
    add_styled_table(
        doc,
        ["Commit Hash", "Fecha", "Autor / Responsable", "Hito e Incremento Verificado"],
        [
            ["1d2ecb5", "2026-11-05", "SIGER Team", "chore(setup): inicialización de proyecto CMake, .gitignore y estructura base"],
            ["e6ee1ad", "2026-11-05", "SIGER Team", "feat(dominio): jerarquía de clases Vehiculo y Paquete, encapsulamiento y polimorfismo"],
            ["6a47a91", "2026-11-05", "SIGER Team", "feat(generico): templates Cola<T>, Repositorio<T>, Ruta<CoordType> y RAII"],
            ["3eee1d0", "2026-11-05", "SIGER Team", "feat(threading): concurrencia, mutex, condition_variable y patrones GoF"],
            ["609cacd", "2026-11-05", "SIGER Team", "feat(mvc-gui): controladores MVC, interfaz gráfica en Qt6 y main.cpp"],
            ["1dc5b9a", "2026-11-09", "L. Baca", "feat(sistema): tarifas Strategy, exportación CSV, panel de flota y cinemática"],
            ["cecbea2", "2026-11-16", "German Chipana", "feat: lote demo, persistencia JSON, simulador de tráfico, modo oscuro y Mini-HUD"],
            ["947eef8", "2026-12-06", "German Chipana", "docs(presentacion): estado consolidado con 119 pruebas unitarias CTest aprobadas"],
        ],
        [0.85, 0.90, 1.25, 3.50],
        font_size=8.1,
    )

    add_h2(doc, "8.2 Decisiones Técnicas y Matriz de Riesgos")
    add_styled_table(
        doc,
        ["Decisión / Riesgo", "Categoría", "Justificación / Plan de Mitigación"],
        [
            ["Uso de C++17 en lugar de C++20", "Decisión Técnica", "CMakeLists.txt mantiene CMAKE_CXX_STANDARD 17 por compatibilidad ABI probada con Qt 6.12.0 MinGW-w64 GCC 13.1 y soporte completo de std::optional, [[nodiscard]] y Meyer's Singleton."],
            ["Caché JSON Offline OSRM (6.89 MB)", "Decisión / Riesgo Red", "Mitiga fallos por falta de internet durante la sustentación o bloqueos de tasa en API pública OSRM manteniendo rutas viales reales de Arequipa."],
            ["Condiciones de carrera y deadlocks en GUI", "Riesgo Concurrencia", "Se mitiga encapsulando std::mutex en Cola<T>, emitiendo señales Qt asíncronas y notificando IObserver fuera de secciones críticas."],
            ["Incompatibilidad de licencias", "Riesgo Legal", "Archivo LICENSE (MIT) en raíz para código SIGER + enlace dinámico Qt6 LGPLv3 + atribución ODbL 1.0."],
        ],
        [1.80, 1.25, 3.45],
        font_size=8.3,
    )

    add_h2(doc, "8.3 Cronograma de Desarrollo (Gantt)")
    add_figure(
        doc,
        os.path.join("teo", "lab10", "diagrams", "cronograma_lab10.png"),
        "Figura 5. Cronograma de desarrollo iterativo de SIGER (Fases 1 a 5 e Hito de evaluación Lab 10).",
        width_in=6.2,
    )

    # =========================================================================
    # 9. REFERENCIAS BIBLIOGRÁFICAS
    # =========================================================================
    add_h1(doc, "9. Referencias Bibliográficas")
    refs = [
        "Chacon, S., & Straub, B. (2014). Pro Git (2nd ed.). Apress. https://git-scm.com/book/es/v2",
        "Creswell, J. W., & Creswell, J. D. (2018). Research Design: Qualitative, Quantitative, and Mixed Methods Approaches (5th ed.). SAGE Publications.",
        "Fowler, M. (2002). Patterns of Enterprise Application Architecture. Addison-Wesley.",
        "Gamma, E., Helm, R., Johnson, R., & Vlissides, J. (1994). Design Patterns: Elements of Reusable Object-Oriented Software. Addison-Wesley.",
        "Luxen, D., & Vetter, C. (2011). Real-time routing with OpenStreetMap data. Proceedings of the 19th ACM SIGSPATIAL International Conference on Advances in Geographic Information Systems, 513–516.",
        "Stroustrup, B. (2013). The C++ Programming Language (4th ed.). Addison-Wesley.",
        "Stroustrup, B., & Sutter, H. (Eds.). (2026). C++ Core Guidelines. https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines",
        "The Qt Company. (2026). Qt 6.12 Documentation (Qt Core, Qt Widgets, Qt Charts). https://doc.qt.io/qt-6/",
        "Toth, P., & Vigo, D. (Eds.). (2014). Vehicle Routing: Problems, Methods, and Applications (2nd ed.). SIAM.",
    ]
    for idx, ref in enumerate(refs, 1):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.left_indent = Inches(0.30)
        p.paragraph_format.first_line_indent = Inches(-0.30)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.12
        r = p.add_run(f"[{idx}] {ref}")
        r.font.name = "Calibri"
        r.font.size = Pt(9.8)
        r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

    os.makedirs(os.path.dirname(OUT_DOCX), exist_ok=True)
    doc.save(OUT_DOCX)
    print(f"Documento Word generado con exito: {OUT_DOCX}")


if __name__ == "__main__":
    main()
