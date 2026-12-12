#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera o caderno imprimível de revisão de Português do 8º ano."""

import os
import sys

sys.path.insert(0, "/workspace/material")

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm, mm
from reportlab.lib.colors import HexColor, white, black
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Image, KeepTogether,
    ListFlowable, ListItem, Table, TableStyle, CondPageBreak, HRFlowable,
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

from banco_exercicios import ASSUNTOS
from simulado import SIMULADO

pdfmetrics.registerFont(TTFont("Sans", "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Sans-Bold", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Sans-Italic", "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"))
pdfmetrics.registerFont(TTFont("Sans-BoldItalic", "/usr/share/fonts/truetype/liberation/LiberationSans-BoldItalic.ttf"))
pdfmetrics.registerFont(TTFont("Serif", "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Serif-Bold", "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Serif-Italic", "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"))

NAVY = HexColor("#1B3A4B")
CLAY = HexColor("#9C4328")
CREAM = HexColor("#F7F3EB")
LINE = HexColor("#D9D1C3")
RULE = HexColor("#C8BBA8")

OUT = "/workspace/Revisao_Portugues_8ano_Prova_Final.pdf"
IMG = "/workspace/material/tirinhas"


def styles():
    ss = getSampleStyleSheet()
    ss.add(ParagraphStyle(
        name="CapaTitulo", fontName="Serif-Bold", fontSize=26, leading=31,
        textColor=NAVY, alignment=TA_CENTER, spaceAfter=8,
    ))
    ss.add(ParagraphStyle(
        name="CapaSub", fontName="Sans", fontSize=12, leading=16,
        textColor=CLAY, alignment=TA_CENTER, spaceAfter=6,
    ))
    ss.add(ParagraphStyle(
        name="H1", fontName="Sans-Bold", fontSize=15, leading=19,
        textColor=NAVY, spaceBefore=4, spaceAfter=8,
    ))
    ss.add(ParagraphStyle(
        name="H2", fontName="Sans-Bold", fontSize=12, leading=15,
        textColor=CLAY, spaceBefore=8, spaceAfter=4,
    ))
    ss.add(ParagraphStyle(
        name="Corpo", fontName="Serif", fontSize=10.5, leading=14.2,
        textColor=black, alignment=TA_JUSTIFY, spaceAfter=6,
    ))
    ss.add(ParagraphStyle(
        name="TextoBox", fontName="Serif-Italic", fontSize=10.5, leading=14,
        textColor=black, alignment=TA_LEFT, spaceAfter=4,
    ))
    ss.add(ParagraphStyle(
        name="Questao", fontName="Sans", fontSize=10, leading=13.2,
        textColor=black, spaceBefore=3, spaceAfter=2,
    ))
    ss.add(ParagraphStyle(
        name="Alt", fontName="Sans", fontSize=9.5, leading=12.4,
        textColor=black, leftIndent=12, spaceAfter=1,
    ))
    ss.add(ParagraphStyle(
        name="Gabarito", fontName="Sans", fontSize=9, leading=12,
        textColor=black, spaceAfter=3,
    ))
    ss.add(ParagraphStyle(
        name="Rodape", fontName="Sans", fontSize=8, textColor=NAVY,
    ))
    ss.add(ParagraphStyle(
        name="Legenda", fontName="Sans-Italic", fontSize=8.5, leading=11,
        textColor=HexColor("#444444"), alignment=TA_CENTER, spaceBefore=2, spaceAfter=8,
    ))
    ss.add(ParagraphStyle(
        name="Sumario", fontName="Sans", fontSize=10.5, leading=15,
        textColor=black, leftIndent=4, spaceAfter=2,
    ))
    return ss


S = styles()


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(NAVY)
    canvas.rect(0, A4[1] - 12 * mm, A4[0], 12 * mm, fill=1, stroke=0)
    canvas.setFillColor(white)
    canvas.setFont("Sans", 8)
    canvas.drawString(16 * mm, A4[1] - 7.5 * mm, "Língua Portuguesa  ·  8º ano  ·  Revisão para a prova final")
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
    canvas.drawCentredString(A4[0] / 2, A4[1] - 23 * mm, "ENSINO FUNDAMENTAL  ·  LÍNGUA PORTUGUESA")
    canvas.setFont("Serif-Bold", 28)
    canvas.drawCentredString(A4[0] / 2, A4[1] - 70 * mm, "Revisão geral")
    canvas.drawCentredString(A4[0] / 2, A4[1] - 84 * mm, "de gramática e leitura")
    canvas.setFont("Sans", 13)
    canvas.drawCentredString(A4[0] / 2, A4[1] - 102 * mm, "8º ano  ·  Prova final")
    canvas.setStrokeColor(CLAY)
    canvas.setLineWidth(1.2)
    canvas.line(55 * mm, A4[1] - 112 * mm, A4[0] - 55 * mm, A4[1] - 112 * mm)
    canvas.setFont("Sans", 11)
    y = A4[1] - 128 * mm
    for line in [
        "Teoria objetiva",
        "20 exercícios de fixação em cada assunto",
        "Gabarito comentado",
        "Simulado com 200 questões",
        "Folha de respostas",
    ]:
        canvas.drawCentredString(A4[0] / 2, y, line)
        y -= 8 * mm
    canvas.setFont("Sans", 9)
    canvas.drawCentredString(A4[0] / 2, 22 * mm, "Textos e tirinhas elaborados para esta revisão.")
    canvas.restoreState()


def P(text, style="Corpo"):
    return Paragraph(text, S[style])


def questao_flow(numero, item, prefix=""):
    bits = [P(f"<b>{prefix}{numero}.</b> {item['enunciado']}", "Questao")]
    if item["tipo"] == "mc":
        letras = "ABCD"
        for i, alt in enumerate(item["alts"]):
            bits.append(P(f"<b>{letras[i]})</b>  {alt}", "Alt"))
    else:
        bits.append(Spacer(1, 2 * mm))
        for _ in range(3):
            bits.append(HRFlowable(width="100%", thickness=0.3, color=RULE, spaceBefore=4, spaceAfter=2))
        bits.append(Spacer(1, 2 * mm))
    bits.append(Spacer(1, 1.5 * mm))
    return KeepTogether(bits)


def build():
    doc = SimpleDocTemplate(
        OUT, pagesize=A4,
        leftMargin=16 * mm, rightMargin=16 * mm,
        topMargin=18 * mm, bottomMargin=16 * mm,
        title="Revisão de Língua Portuguesa — 8º ano — Prova final",
        author="Material de revisão escolar",
    )
    story = []

    # Cover is drawn by first page template; add a nearly empty flow that triggers the cover.
    story.append(Spacer(1, 1))
    story.append(PageBreak())

    story.append(P("Como usar este caderno", "H1"))
    story.append(P(
        "Este material organiza a revisão de Língua Portuguesa do 8º ano para a prova final. "
        "Cada assunto traz uma explicação curta, vinte exercícios e, no fim do caderno, o gabarito comentado. "
        "Depois dos exercícios, há um simulado com 200 questões e a folha de respostas."
    ))
    story.append(P(
        "Sugestão de estudo: leia a teoria, resolva os exercícios sem olhar o gabarito e só então confira. "
        "No simulado, marque as respostas na folha final, como em uma prova. "
        "As tirinhas foram desenhadas para esta revisão. Os textos de leitura também são originais."
    ))
    story.append(P("Assuntos", "H2"))
    for i, assunto in enumerate(ASSUNTOS, 1):
        story.append(P(f"{i}. {assunto['titulo'].split('. ', 1)[-1]} — 20 exercícios", "Sumario"))
    story.append(P("12. Simulado final — 200 questões", "Sumario"))
    story.append(P("13. Gabaritos comentados e folha de respostas", "Sumario"))

    story.append(P("Dicas para a prova", "H2"))
    for dica in [
        "Leia o texto ou a tirinha por inteiro antes de olhar cada alternativa.",
        "Separe informação explícita de inferência. A inferência precisa de pista.",
        "Encontre o verbo primeiro. Ele mostra se há sujeito oracional, objeto ou verbo de ligação.",
        "Se o verbo depois do pronome relativo pede preposição, a preposição vem antes do relativo.",
        "Na tirinha, cruze o balão com a expressão, o gesto e a ação.",
        "Mas, porém, contudo, todavia, entretanto e no entanto marcam oposição.",
        "Adjetivo junto do substantivo costuma ser adjunto adnominal. Depois de verbo de ligação, costuma ser predicativo.",
    ]:
        story.append(P("•  " + dica, "Sumario"))

    # Chapters
    numero_global = 1
    gabaritos_ex = []
    for assunto in ASSUNTOS:
        story.append(PageBreak())
        story.append(P(assunto["titulo"], "H1"))
        story.append(P("Teoria objetiva", "H2"))
        for paragrafo in assunto["teoria"]:
            story.append(P(paragrafo))
        story.append(P("Exercícios de fixação", "H2"))
        story.append(P(
            "Resolva sem consultar o gabarito. Nas questões abertas, escreva a resposta nas linhas."
        ))
        local = 1
        for bloco in assunto["blocos"]:
            if bloco.get("imagem"):
                caminho = os.path.join(IMG, bloco["imagem"] + ".png")
                img = Image(caminho, width=17.2 * cm, height=5.06 * cm)
                story.append(Spacer(1, 2 * mm))
                story.append(img)
                story.append(P(bloco.get("texto", ""), "Legenda"))
            elif bloco.get("texto"):
                story.append(Spacer(1, 1 * mm))
                story.append(P(bloco["texto"].replace("\n", "<br/>"), "TextoBox"))
                story.append(Spacer(1, 1 * mm))
            for item in bloco["questoes"]:
                story.append(questao_flow(local, item))
                gabaritos_ex.append((assunto["titulo"], local, item))
                local += 1
                numero_global += 1
        if local - 1 != 20:
            raise SystemExit(f"{assunto['id']} tem {local-1} exercícios")

    # Simulado
    story.append(PageBreak())
    story.append(P("Simulado final — 200 questões", "H1"))
    story.append(P(
        "Este simulado reúne todo o conteúdo da revisão. Cada questão tem quatro alternativas. "
        "Marque apenas uma. Use a folha de respostas do fim do caderno. "
        "Não consulte o gabarito antes de terminar."
    ))
    story.append(P(
        "As questões de tirinha descrevem a cena no próprio enunciado. "
        "Se quiser, observe também as tirinhas do capítulo 2: elas treinam o mesmo tipo de leitura."
    ))

    atual = None
    for i, item in enumerate(SIMULADO, 1):
        if item["assunto"] != atual:
            atual = item["assunto"]
            story.append(P(atual, "H2"))
        fake = {"tipo": "mc", "enunciado": item["enunciado"], "alts": item["alts"]}
        story.append(questao_flow(i, fake))

    # Gabarito exercícios
    story.append(PageBreak())
    story.append(P("Gabarito comentado dos exercícios", "H1"))
    story.append(P(
        "Confira depois de resolver. O comentário indica a pista que sustenta a resposta."
    ))
    assunto_atual = None
    for titulo, local, item in gabaritos_ex:
        if titulo != assunto_atual:
            assunto_atual = titulo
            story.append(P(titulo, "H2"))
        if item["tipo"] == "mc":
            resposta = item["gab"]
        else:
            resposta = item["gab"]
        story.append(P(
            f"<b>{local}.</b> {resposta}<br/>{item['com']}",
            "Gabarito",
        ))

    # Gabarito simulado
    story.append(PageBreak())
    story.append(P("Gabarito do simulado", "H1"))
    story.append(P("As respostas estão agrupadas de dez em dez, para facilitar a correção."))
    linha = []
    blocos = []
    for i, item in enumerate(SIMULADO, 1):
        linha.append(f"{i}-{item['gab']}")
        if len(linha) == 10:
            blocos.append("    ".join(linha))
            linha = []
    if linha:
        blocos.append("    ".join(linha))
    for bloco in blocos:
        story.append(P(bloco, "Gabarito"))

    # Folha de respostas
    story.append(PageBreak())
    story.append(P("Folha de respostas do simulado", "H1"))
    story.append(P("Nome: ________________________________    Turma: __________    Data: ____/____/________"))
    story.append(Spacer(1, 3 * mm))
    dados = []
    cab = []
    # 4 colunas de 50
    for inicio in (1, 51, 101, 151):
        cab.extend([str(inicio), "A", "B", "C", "D"])
    # better: four blocks stacked as tables of 25? 50 rows x 4 groups is long.
    # Build rows: each row has 4 questions.
    rows = []
    for r in range(50):
        row = []
        for col in range(4):
            n = r + 1 + col * 50
            row.append(f"{n}")
            row.extend([" ", " ", " ", " "])
        rows.append(row)
    header = []
    for _ in range(4):
        header.extend(["Nº", "A", "B", "C", "D"])
    tabela = Table([header] + rows, colWidths=[8*mm, 6*mm, 6*mm, 6*mm, 6*mm] * 4, repeatRows=1)
    tabela.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, 0), "Sans-Bold"),
        ("FONTNAME", (0, 1), (-1, -1), "Sans"),
        ("FONTSIZE", (0, 0), (-1, -1), 7.5),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("GRID", (0, 0), (-1, -1), 0.3, LINE),
        ("BACKGROUND", (0, 0), (-1, 0), CREAM),
        ("TEXTCOLOR", (0, 0), (-1, 0), NAVY),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
        ("LEFTPADDING", (0, 0), (-1, -1), 1),
        ("RIGHTPADDING", (0, 0), (-1, -1), 1),
    ]))
    story.append(tabela)
    story.append(Spacer(1, 4 * mm))
    story.append(P("Total de acertos: __________ / 200", "Sumario"))

    def first_page(canvas, doc_):
        cover_page(canvas, doc_)

    def later(canvas, doc_):
        header_footer(canvas, doc_)

    doc.build(story, onFirstPage=first_page, onLaterPages=later)
    print(OUT)


if __name__ == "__main__":
    build()
