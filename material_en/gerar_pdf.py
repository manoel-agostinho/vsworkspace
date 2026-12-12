#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Caderno de revisão de Inglês do 6º ano."""

import html
import sys

sys.path.insert(0, "/workspace/material_en")

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white, black
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, KeepTogether,
    Table, TableStyle, HRFlowable,
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

from banco import ASSUNTOS
from simulado import SIMULADO

pdfmetrics.registerFont(TTFont("Sans", "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Sans-Bold", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Serif", "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Serif-Bold", "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Serif-Italic", "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"))

NAVY = HexColor("#1B3A4B")
CLAY = HexColor("#9C4328")
CREAM = HexColor("#F7F3EB")
LINE = HexColor("#D9D1C3")
RULE = HexColor("#C8BBA8")
OUT = "/workspace/Revisao_Ingles_6ano.pdf"


def styles():
    ss = getSampleStyleSheet()
    ss.add(ParagraphStyle(name="H1", fontName="Sans-Bold", fontSize=14, leading=18, textColor=NAVY, spaceBefore=2, spaceAfter=6))
    ss.add(ParagraphStyle(name="H2", fontName="Sans-Bold", fontSize=11.5, leading=14, textColor=CLAY, spaceBefore=7, spaceAfter=3))
    ss.add(ParagraphStyle(name="Corpo", fontName="Serif", fontSize=10.5, leading=14, textColor=black, alignment=TA_JUSTIFY, spaceAfter=5))
    ss.add(ParagraphStyle(name="Vocab", fontName="Sans", fontSize=9.5, leading=12.5, textColor=NAVY, spaceAfter=4))
    ss.add(ParagraphStyle(name="Questao", fontName="Sans", fontSize=10, leading=13, textColor=black, spaceBefore=3, spaceAfter=2))
    ss.add(ParagraphStyle(name="Alt", fontName="Sans", fontSize=9.5, leading=12.2, textColor=black, leftIndent=12, spaceAfter=1))
    ss.add(ParagraphStyle(name="Gabarito", fontName="Sans", fontSize=9, leading=12, textColor=black, spaceAfter=3))
    ss.add(ParagraphStyle(name="Sumario", fontName="Sans", fontSize=10, leading=13.5, textColor=black, leftIndent=4, spaceAfter=1))
    return ss


S = styles()


def esc(text):
    return html.escape(text or "", quote=False).replace("\n", "<br/>")


def P(text, style="Corpo"):
    return Paragraph(text, S[style])


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(NAVY)
    canvas.rect(0, A4[1] - 12 * mm, A4[0], 12 * mm, fill=1, stroke=0)
    canvas.setFillColor(white)
    canvas.setFont("Sans", 8)
    canvas.drawString(16 * mm, A4[1] - 7.5 * mm, "English  ·  6º ano  ·  Avaliação final")
    canvas.setFillColor(NAVY)
    canvas.rect(0, 0, A4[0], 10 * mm, fill=1, stroke=0)
    canvas.setFillColor(white)
    canvas.setFont("Sans", 8)
    canvas.drawString(16 * mm, 4 * mm, "Material de estudo para impressão")
    canvas.drawRightString(A4[0] - 16 * mm, 4 * mm, f"Página {doc.page}")
    canvas.restoreState()


def cover_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(NAVY)
    canvas.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
    canvas.setFillColor(CLAY)
    canvas.rect(0, A4[1] - 28 * mm, A4[0], 8 * mm, fill=1, stroke=0)
    canvas.setFillColor(white)
    canvas.setFont("Sans", 10)
    canvas.drawCentredString(A4[0] / 2, A4[1] - 23 * mm, "ENSINO FUNDAMENTAL  ·  LÍNGUA INGLESA")
    canvas.setFont("Serif-Bold", 28)
    canvas.drawCentredString(A4[0] / 2, A4[1] - 68 * mm, "Final review")
    canvas.drawCentredString(A4[0] / 2, A4[1] - 82 * mm, "English")
    canvas.setFont("Sans", 13)
    canvas.drawCentredString(A4[0] / 2, A4[1] - 100 * mm, "6º ano  ·  Avaliação final")
    canvas.setStrokeColor(CLAY)
    canvas.setLineWidth(1.2)
    canvas.line(55 * mm, A4[1] - 110 * mm, A4[0] - 55 * mm, A4[1] - 110 * mm)
    canvas.setFont("Sans", 11)
    y = A4[1] - 126 * mm
    for line in [
        "Theory in simple Portuguese",
        "10 exercises in each topic",
        "Commented answer key",
        "Simulation with 100 questions",
        "Answer sheet",
    ]:
        canvas.drawCentredString(A4[0] / 2, y, line)
        y -= 8 * mm
    canvas.setFont("Sans", 9)
    canvas.drawCentredString(A4[0] / 2, 22 * mm, "Units: sports, houses, food, animals, places, time and space.")
    canvas.restoreState()


def questao_flow(numero, item):
    bits = [P(f"<b>{numero}.</b> {esc(item['enunciado'])}", "Questao")]
    if item["tipo"] == "mc":
        for i, alt in enumerate(item["alts"]):
            bits.append(P(f"<b>{'ABCD'[i]})</b>  {esc(alt)}", "Alt"))
    else:
        bits.append(Spacer(1, 2 * mm))
        for _ in range(3):
            bits.append(HRFlowable(width="100%", thickness=0.3, color=RULE, spaceBefore=4, spaceAfter=2))
        bits.append(Spacer(1, 2 * mm))
    bits.append(Spacer(1, 1.2 * mm))
    return KeepTogether(bits)


def build():
    if len(SIMULADO) != 100:
        raise SystemExit(f"simulado tem {len(SIMULADO)}")
    doc = SimpleDocTemplate(
        OUT, pagesize=A4,
        leftMargin=16 * mm, rightMargin=16 * mm,
        topMargin=18 * mm, bottomMargin=16 * mm,
        title="Revisão de Inglês — 6º ano — Avaliação final",
        author="Material de revisão escolar",
    )
    story = [Spacer(1, 1), PageBreak()]
    story.append(P("Como usar este caderno", "H1"))
    story.append(P(
        "Este material prepara a avaliação final de Inglês do 6º ano. "
        "A explicação está em português simples. As palavras e muitas questões estão em inglês, "
        "porque a prova cobra vocabulário e compreensão nessa língua."
    ))
    story.append(P(
        "Cada assunto tem teoria, vocabulário e dez exercícios. No fim, há o gabarito comentado, "
        "um simulado com 100 questões e a folha de respostas."
    ))
    story.append(P("Assuntos", "H2"))
    for assunto in ASSUNTOS:
        story.append(P(esc(assunto["titulo"]) + " — 10 exercícios", "Sumario"))
    story.append(P("Simulado — 100 questões", "Sumario"))
    story.append(P("Gabaritos e folha de respostas", "Sumario"))
    story.append(P("Habilidades da avaliação", "H2"))
    for hab in [
        "EF06LI01 a EF06LI05: falar de si, da rotina, da família e pedir esclarecimento em inglês.",
        "EF06LI11, EF06LI12 e EF06LI17: ampliar vocabulário e comentar o que um texto informa.",
        "EF06LI15: produzir textos curtos sobre si, gostos, rotina, escola e comunidade.",
    ]:
        story.append(P("•  " + esc(hab), "Sumario"))

    gabaritos = []
    for assunto in ASSUNTOS:
        story.append(PageBreak())
        story.append(P(esc(assunto["titulo"]), "H1"))
        story.append(P("Theory", "H2"))
        for paragrafo in assunto["teoria"]:
            story.append(P(esc(paragrafo)))
        story.append(P("<b>Vocabulary:</b> " + esc(assunto["vocab"]), "Vocab"))
        story.append(P("Exercises", "H2"))
        story.append(P("Resolve sem olhar o gabarito. Nas questões abertas, escreva nas linhas."))
        local = 1
        for bloco in assunto["blocos"]:
            for item in bloco["questoes"]:
                story.append(questao_flow(local, item))
                gabaritos.append((assunto["titulo"], local, item))
                local += 1
        if local - 1 != 10:
            raise SystemExit(f"{assunto['id']} tem {local-1}")

    story.append(PageBreak())
    story.append(P("Simulation — 100 questions", "H1"))
    story.append(P(
        "Choose only one answer. Mark it on the answer sheet. Do not look at the key before you finish."
    ))
    atual = None
    for i, item in enumerate(SIMULADO, 1):
        if item["assunto"] != atual:
            atual = item["assunto"]
            story.append(P(esc(atual), "H2"))
        fake = {"tipo": "mc", "enunciado": item["enunciado"], "alts": item["alts"]}
        story.append(questao_flow(i, fake))

    story.append(PageBreak())
    story.append(P("Commented answer key", "H1"))
    story.append(P("Confira depois de resolver. O comentário mostra a pista da resposta."))
    atual = None
    for titulo, local, item in gabaritos:
        if titulo != atual:
            atual = titulo
            story.append(P(esc(titulo), "H2"))
        story.append(P(f"<b>{local}.</b> {esc(item['gab'])}<br/>{esc(item['com'])}", "Gabarito"))

    story.append(PageBreak())
    story.append(P("Simulation answer key", "H1"))
    linha = []
    for i, item in enumerate(SIMULADO, 1):
        linha.append(f"{i}-{item['gab']}")
        if len(linha) == 10:
            story.append(P("    ".join(linha), "Gabarito"))
            linha = []
    if linha:
        story.append(P("    ".join(linha), "Gabarito"))

    story.append(PageBreak())
    story.append(P("Answer sheet", "H1"))
    story.append(P("Name: ________________________________    Class: __________    Date: ____/____/________"))
    story.append(Spacer(1, 3 * mm))
    rows = []
    for r in range(25):
        row = []
        for col in range(4):
            n = r + 1 + col * 25
            row.append(str(n))
            row.extend([" ", " ", " ", " "])
        rows.append(row)
    header = []
    for _ in range(4):
        header.extend(["No.", "A", "B", "C", "D"])
    tabela = Table([header] + rows, colWidths=[10 * mm, 7 * mm, 7 * mm, 7 * mm, 7 * mm] * 4, repeatRows=1)
    tabela.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, 0), "Sans-Bold"),
        ("FONTNAME", (0, 1), (-1, -1), "Sans"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("GRID", (0, 0), (-1, -1), 0.3, LINE),
        ("BACKGROUND", (0, 0), (-1, 0), CREAM),
        ("TEXTCOLOR", (0, 0), (-1, 0), NAVY),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(tabela)
    story.append(Spacer(1, 4 * mm))
    story.append(P("Score: __________ / 100", "Sumario"))

    doc.build(story, onFirstPage=cover_page, onLaterPages=header_footer)
    print(OUT)


if __name__ == "__main__":
    build()
