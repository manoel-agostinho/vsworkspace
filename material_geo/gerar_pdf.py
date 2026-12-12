#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Caderno de revisão de Geografia do 6º ano."""

import html
import os
import sys

sys.path.insert(0, "/workspace/material_geo")

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm, cm
from reportlab.lib.colors import white, black, HexColor
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Image, KeepTogether,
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

OUT = "/workspace/Revisao_Geografia_6ano.pdf"
IMGDIR = "/workspace/material_geo"


def styles():
    ss = getSampleStyleSheet()
    ss.add(ParagraphStyle(name="H1", fontName="Sans-Bold", fontSize=14, leading=18, textColor=black, spaceBefore=2, spaceAfter=6))
    ss.add(ParagraphStyle(name="H2", fontName="Sans-Bold", fontSize=11.5, leading=14, textColor=black, spaceBefore=7, spaceAfter=3))
    ss.add(ParagraphStyle(name="Corpo", fontName="Serif", fontSize=10.5, leading=14, textColor=black, alignment=TA_JUSTIFY, spaceAfter=5))
    ss.add(ParagraphStyle(name="Questao", fontName="Sans", fontSize=10, leading=13, textColor=black, spaceBefore=3, spaceAfter=2))
    ss.add(ParagraphStyle(name="Alt", fontName="Sans", fontSize=9.5, leading=12.2, textColor=black, leftIndent=12, spaceAfter=1))
    ss.add(ParagraphStyle(name="Gabarito", fontName="Sans", fontSize=9, leading=12, textColor=black, spaceAfter=3))
    ss.add(ParagraphStyle(name="Sumario", fontName="Sans", fontSize=10, leading=13.5, textColor=black, leftIndent=4, spaceAfter=1))
    ss.add(ParagraphStyle(name="Legenda", fontName="Sans", fontSize=8.5, leading=11, textColor=HexColor("#333333"), spaceBefore=1, spaceAfter=6))
    return ss


S = styles()


def esc(text):
    return html.escape(text or "", quote=False).replace("\n", "<br/>")


def P(text, style="Corpo"):
    return Paragraph(text, S[style])


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(white)
    canvas.rect(0, A4[1] - 12 * mm, A4[0], 12 * mm, fill=1, stroke=0)
    canvas.setStrokeColor(black)
    canvas.setLineWidth(0.4)
    canvas.line(16 * mm, A4[1] - 12 * mm, A4[0] - 16 * mm, A4[1] - 12 * mm)
    canvas.setFillColor(black)
    canvas.setFont("Sans", 8)
    canvas.drawString(16 * mm, A4[1] - 7.5 * mm, "Geografia  ·  6º ano  ·  Avaliação final")
    canvas.line(16 * mm, 10 * mm, A4[0] - 16 * mm, 10 * mm)
    canvas.setFont("Sans", 8)
    canvas.drawString(16 * mm, 4 * mm, "Material de estudo para impressão")
    canvas.drawRightString(A4[0] - 16 * mm, 4 * mm, f"Página {doc.page}")
    canvas.restoreState()


def cover_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(white)
    canvas.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
    canvas.setFillColor(black)
    canvas.setFont("Sans", 10)
    canvas.drawCentredString(A4[0] / 2, A4[1] - 28 * mm, "ENSINO FUNDAMENTAL  ·  GEOGRAFIA")
    canvas.setFont("Serif-Bold", 28)
    canvas.drawCentredString(A4[0] / 2, A4[1] - 70 * mm, "Revisão final")
    canvas.drawCentredString(A4[0] / 2, A4[1] - 84 * mm, "Geografia")
    canvas.setFont("Sans", 13)
    canvas.drawCentredString(A4[0] / 2, A4[1] - 102 * mm, "6º ano  ·  Avaliação final")
    canvas.setStrokeColor(black)
    canvas.setLineWidth(0.6)
    canvas.line(55 * mm, A4[1] - 112 * mm, A4[0] - 55 * mm, A4[1] - 112 * mm)
    canvas.setFont("Sans", 11)
    y = A4[1] - 128 * mm
    for line in [
        "Teoria em linguagem simples",
        "10 exercícios em cada assunto",
        "Gabarito comentado",
        "Simulado com 100 questões",
        "Folha de respostas",
    ]:
        canvas.drawCentredString(A4[0] / 2, y, line)
        y -= 8 * mm
    canvas.setFont("Sans", 9)
    canvas.drawCentredString(A4[0] / 2, 28 * mm, "Biosfera, espaço, cartografia, movimentos da Terra e dinâmicas do espaço.")
    canvas.restoreState()


def questao_flow(numero, item):
    bits = [P(f"<b>{numero}.</b> {esc(item['enunciado'])}", "Questao")]
    if item["tipo"] == "mc":
        for i, alt in enumerate(item["alts"]):
            bits.append(P(f"<b>{'ABCD'[i]})</b>  {esc(alt)}", "Alt"))
    else:
        bits.append(Spacer(1, 2 * mm))
        for _ in range(3):
            bits.append(HRFlowable(width="100%", thickness=0.3, color=black, spaceBefore=4, spaceAfter=2))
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
        title="Revisão de Geografia — 6º ano — Avaliação final",
        author="Material de revisão escolar",
    )
    story = [Spacer(1, 1), PageBreak()]
    story.append(P("Como usar este caderno", "H1"))
    story.append(P(
        "Este material prepara a avaliação final de Geografia do 6º ano. "
        "Cada assunto traz uma explicação curta, dez exercícios e, no fim, o gabarito comentado. "
        "Depois há um simulado com 100 questões e a folha de respostas."
    ))
    story.append(P(
        "Sugestão: leia a teoria, olhe o desenho quando houver, resolva sem olhar o gabarito e só então confira. "
        "No simulado, marque as respostas na folha final."
    ))
    story.append(P("Assuntos", "H2"))
    for assunto in ASSUNTOS:
        story.append(P(esc(assunto["titulo"]) + " — 10 exercícios", "Sumario"))
    story.append(P("Simulado — 100 questões", "Sumario"))
    story.append(P("Gabaritos e folha de respostas", "Sumario"))
    story.append(P("O que a prova pode pedir", "H2"))
    for dica in [
        "Relacionar clima, solo, relevo e vegetação, e reconhecer os biomas e o modo de preservá-los.",
        "Diferenciar espaço natural, espaço geográfico, paisagem e lugar, inclusive as mudanças feitas por povos originários, agropecuária e indústria.",
        "Usar nascente, pontos cardeais, rosa dos ventos, escala, latitude, longitude e projeções.",
        "Explicar rotação, translação, estações, fusos e a relação com o clima.",
        "Analisar o trabalho no campo e na cidade, os impactos ambientais e soluções de sustentabilidade.",
    ]:
        story.append(P("•  " + esc(dica), "Sumario"))

    gabaritos = []
    for assunto in ASSUNTOS:
        story.append(PageBreak())
        story.append(P(esc(assunto["titulo"]), "H1"))
        story.append(P("Teoria", "H2"))
        for paragrafo in assunto["teoria"]:
            story.append(P(esc(paragrafo)))
        imagem = assunto.get("imagem")
        if imagem:
            caminho = os.path.join(IMGDIR, imagem)
            if os.path.exists(caminho):
                from PIL import Image as PILImage
                with PILImage.open(caminho) as figura:
                    largura, altura = figura.size
                story.append(Spacer(1, 2 * mm))
                story.append(Image(caminho, width=17.2 * cm, height=17.2 * cm * altura / largura))
                story.append(P("Desenho para observar junto com a teoria.", "Legenda"))
        story.append(P("Exercícios", "H2"))
        story.append(P("Resolva sem olhar o gabarito. Nas questões abertas, escreva nas linhas."))
        local = 1
        for bloco in assunto["blocos"]:
            for item in bloco["questoes"]:
                story.append(questao_flow(local, item))
                gabaritos.append((assunto["titulo"], local, item))
                local += 1
        if local - 1 != 10:
            raise SystemExit(f"{assunto['id']} tem {local - 1}")

    story.append(PageBreak())
    story.append(P("Simulado — 100 questões", "H1"))
    story.append(P("Marque só uma resposta. Use a folha do fim. Não olhe o gabarito antes de terminar."))
    atual = None
    for i, item in enumerate(SIMULADO, 1):
        if item["assunto"] != atual:
            atual = item["assunto"]
            story.append(P(esc(atual), "H2"))
        fake = {"tipo": "mc", "enunciado": item["enunciado"], "alts": item["alts"]}
        story.append(questao_flow(i, fake))

    story.append(PageBreak())
    story.append(P("Gabarito comentado", "H1"))
    story.append(P("Confira depois de resolver. O comentário mostra a pista da resposta."))
    atual = None
    for titulo, local, item in gabaritos:
        if titulo != atual:
            atual = titulo
            story.append(P(esc(titulo), "H2"))
        story.append(P(f"<b>{local}.</b> {esc(item['gab'])}<br/>{esc(item['com'])}", "Gabarito"))

    story.append(PageBreak())
    story.append(P("Gabarito do simulado", "H1"))
    linha = []
    for i, item in enumerate(SIMULADO, 1):
        linha.append(f"{i}-{item['gab']}")
        if len(linha) == 10:
            story.append(P("    ".join(linha), "Gabarito"))
            linha = []
    if linha:
        story.append(P("    ".join(linha), "Gabarito"))

    story.append(PageBreak())
    story.append(P("Folha de respostas", "H1"))
    story.append(P("Nome: ________________________________    Turma: __________    Data: ____/____/________"))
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
        header.extend(["Nº", "A", "B", "C", "D"])
    tabela = Table([header] + rows, colWidths=[10 * mm, 7 * mm, 7 * mm, 7 * mm, 7 * mm] * 4, repeatRows=1)
    tabela.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, 0), "Sans-Bold"),
        ("FONTNAME", (0, 1), (-1, -1), "Sans"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("GRID", (0, 0), (-1, -1), 0.3, black),
        ("BACKGROUND", (0, 0), (-1, 0), white),
        ("TEXTCOLOR", (0, 0), (-1, 0), black),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(tabela)
    story.append(Spacer(1, 4 * mm))
    story.append(P("Nota: __________ / 100", "Sumario"))

    doc.build(story, onFirstPage=cover_page, onLaterPages=header_footer)
    print(OUT)


if __name__ == "__main__":
    build()
