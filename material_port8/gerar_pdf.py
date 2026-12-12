#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Caderno de revisão de Língua Portuguesa do 8º ano, a partir dos slides."""

import html
import os
import sys

sys.path.insert(0, "/workspace/material_port8")

from PIL import Image as PILImage
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm, cm
from reportlab.lib.colors import white, black, HexColor
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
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
pdfmetrics.registerFont(TTFont("Sans-Italic", "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"))
pdfmetrics.registerFont(TTFont("Serif", "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Serif-Bold", "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Serif-Italic", "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"))

OUT = "/workspace/Revisao_Portugues_8ano_Gramatica_Leitura.pdf"
IMGDIR = "/workspace/material_port8"

VIDEOS = [
    ("Inferência e leitura", "Inferir informação implícita", "https://www.youtube.com/watch?v=zP4B4XLE2hk"),
    ("Inferência e leitura", "Revisão de inferência e leitura nas entrelinhas", "https://www.youtube.com/watch?v=iwgSToYWTM0"),
    ("Oração subjetiva", "Orações subordinadas substantivas", "https://www.youtube.com/watch?v=V8e7h34W9MM"),
    ("Oração subjetiva", "Subjetiva e o teste do isso", "https://www.youtube.com/watch?v=nDzN9oYBnw4"),
    ("Causal e explicativa", "Oração subordinada adverbial causal", "https://www.youtube.com/watch?v=TlVfs88s748"),
    ("Causal e explicativa", "Coordenadas conclusivas e explicativas", "https://www.youtube.com/watch?v=QCJ_G6_jAus"),
    ("Complemento e adjunto", "Complemento nominal", "https://www.youtube.com/watch?v=jLJqjODkEtc"),
    ("Complemento e adjunto", "Complemento nominal e adjunto adnominal", "https://www.youtube.com/watch?v=wbZpgfnKDck"),
    ("Formação de palavras", "Derivação e composição", "https://www.youtube.com/watch?v=Xw74aXTBaoY"),
    ("Formação de palavras", "Radical, prefixo e sufixo", "https://www.youtube.com/watch?v=UWla8XS3j-4"),
    ("Pronome relativo", "Pronomes relativos", "https://www.youtube.com/watch?v=70dyjrhTRKk"),
    ("Pronome relativo", "Preposição antes de pronome relativo", "https://www.youtube.com/watch?v=hRfkc_oPI1E"),
    ("Transitividade", "Transitividade verbal", "https://www.youtube.com/watch?v=at77zoXlLb0"),
    ("Transitividade", "Objeto direto e objeto indireto", "https://www.youtube.com/watch?v=HsqM3NskCBc"),
    ("Tirinhas", "Tirinhas: recursos verbais e não verbais", "https://www.youtube.com/watch?v=dVdv6na1c8U"),
    ("Coordenadas", "Período composto e orações coordenadas", "https://www.youtube.com/watch?v=MwFCLM27VKo"),
    ("Adversativas", "Orações coordenadas", "https://www.youtube.com/watch?v=m7Jt2w3bHjQ"),
    ("Predicativo", "Predicativo do sujeito e adjunto adnominal", "https://www.youtube.com/watch?v=kdx8sewx_Nc"),
    ("Predicativo", "Tipos de predicado", "https://www.youtube.com/watch?v=SBILjHB2lMs"),
]


def styles():
    ss = getSampleStyleSheet()
    ss.add(ParagraphStyle(name="H1", fontName="Sans-Bold", fontSize=14, leading=18, textColor=black, spaceBefore=2, spaceAfter=6))
    ss.add(ParagraphStyle(name="H2", fontName="Sans-Bold", fontSize=11.5, leading=14, textColor=black, spaceBefore=7, spaceAfter=3))
    ss.add(ParagraphStyle(name="Corpo", fontName="Serif", fontSize=10.5, leading=14, textColor=black, alignment=TA_JUSTIFY, spaceAfter=5))
    ss.add(ParagraphStyle(name="Questao", fontName="Sans", fontSize=10, leading=13, textColor=black, spaceBefore=3, spaceAfter=2))
    ss.add(ParagraphStyle(name="Alt", fontName="Sans", fontSize=9.5, leading=12.2, textColor=black, leftIndent=12, spaceAfter=1))
    ss.add(ParagraphStyle(name="Gabarito", fontName="Sans", fontSize=9, leading=12, textColor=black, spaceAfter=3))
    ss.add(ParagraphStyle(name="Sumario", fontName="Sans", fontSize=10, leading=13.5, textColor=black, leftIndent=4, spaceAfter=1))
    ss.add(ParagraphStyle(name="Legenda", fontName="Sans-Italic", fontSize=8.5, leading=11, textColor=HexColor("#333333"), alignment=TA_CENTER, spaceBefore=1, spaceAfter=6))
    ss.add(ParagraphStyle(name="Link", fontName="Sans", fontSize=9, leading=12, textColor=black, leftIndent=8, spaceAfter=1))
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
    canvas.drawString(16 * mm, A4[1] - 7.5 * mm, "Língua Portuguesa  ·  8º ano  ·  Revisão de gramática e leitura")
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
    canvas.drawCentredString(A4[0] / 2, A4[1] - 28 * mm, "ENSINO FUNDAMENTAL  ·  LÍNGUA PORTUGUESA")
    canvas.setFont("Serif-Bold", 26)
    canvas.drawCentredString(A4[0] / 2, A4[1] - 68 * mm, "Revisão geral")
    canvas.drawCentredString(A4[0] / 2, A4[1] - 82 * mm, "de gramática e leitura")
    canvas.setFont("Sans", 13)
    canvas.drawCentredString(A4[0] / 2, A4[1] - 100 * mm, "8º ano")
    canvas.setStrokeColor(black)
    canvas.setLineWidth(0.6)
    canvas.line(55 * mm, A4[1] - 110 * mm, A4[0] - 55 * mm, A4[1] - 110 * mm)
    canvas.setFont("Sans", 11)
    y = A4[1] - 126 * mm
    for line in [
        "Teoria objetiva, a partir dos slides",
        "20 exercícios em cada assunto",
        "Gabarito comentado",
        "Simulado com 200 questões",
        "Videoaulas e folha de respostas",
    ]:
        canvas.drawCentredString(A4[0] / 2, y, line)
        y -= 8 * mm
    canvas.setFont("Sans", 9)
    canvas.drawCentredString(A4[0] / 2, 28 * mm, "Interpretação, sintaxe, formação de palavras, regência e tirinhas.")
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


def imagem(nome, legenda):
    path = os.path.join(IMGDIR, nome)
    with PILImage.open(path) as im:
        w, h = im.size
    largura = 17.2 * cm
    altura = largura * h / w
    return [Image(path, width=largura, height=altura), P(esc(legenda), "Legenda")]


def build():
    if len(SIMULADO) != 200:
        raise SystemExit(f"simulado tem {len(SIMULADO)}")
    doc = SimpleDocTemplate(
        OUT, pagesize=A4,
        leftMargin=16 * mm, rightMargin=16 * mm,
        topMargin=18 * mm, bottomMargin=16 * mm,
        title="Revisão de Língua Portuguesa — 8º ano — Gramática e leitura",
        author="Material de revisão escolar",
    )
    story = [Spacer(1, 1), PageBreak()]

    story.append(P("Como usar este caderno", "H1"))
    story.append(P(
        "Este caderno segue a revisão de Língua Portuguesa do 8º ano: interpretação e inferência, "
        "sintaxe do período, formação de palavras, regência com pronome relativo e leitura de tirinhas. "
        "Cada assunto traz teoria objetiva, vinte exercícios e, no fim, o gabarito comentado."
    ))
    story.append(P(
        "Leia a teoria, resolva os exercícios sem olhar o gabarito e só então confira. "
        "No simulado, marque as respostas na folha final. As videoaulas estão listadas depois das dicas."
    ))
    story.append(P("Assuntos", "H2"))
    for i, assunto in enumerate(ASSUNTOS, 1):
        story.append(P(f"{i}. {esc(assunto['titulo'].split('. ', 1)[-1])} — 20 exercícios", "Sumario"))
    story.append(P("11. Videoaulas", "Sumario"))
    story.append(P("12. Simulado final — 200 questões", "Sumario"))
    story.append(P("13. Gabaritos comentados e folha de respostas", "Sumario"))

    story.append(P("Dicas estratégicas", "H2"))
    for dica in [
        "Leitura global: leia o texto ou a tirinha por completo antes de analisar cada alternativa.",
        "Olhar atento ao verbo: ele indica se há ligação, objeto direto, objeto indireto ou sujeito oracional.",
        "Pronomes relativos: verifique se o verbo depois do que pede preposição, como passar por, gostar de e precisar de.",
        "Linguagem mista: nas tirinhas, cruze o que está nos balões com as expressões e as ações.",
        "Inferência: a conclusão precisa de pista no texto. Contraste entre dificuldade e postura emocional ajuda a ler poemas, canções e narrativas curtas.",
        "Oração subjetiva: depois de é preciso, é necessário ou convém, pergunte o que é preciso. A resposta pode ser uma oração.",
        "Porque causal indica o motivo do fato. Porque explicativo justifica ordem, pedido ou suposição.",
        "Complemento nominal completa nome abstrato, adjetivo ou advérbio. Adjunto adnominal caracteriza o substantivo.",
    ]:
        story.append(P("•  " + esc(dica), "Sumario"))

    story.append(PageBreak())
    story.append(P("Videoaulas", "H1"))
    story.append(P(
        "Os vídeos abaixo foram conferidos e cobrem os assuntos da revisão. "
        "Assista ao trecho do assunto estudado e depois resolva os exercícios do caderno."
    ))
    atual = None
    for grupo, titulo, url in VIDEOS:
        if grupo != atual:
            atual = grupo
            story.append(P(esc(grupo), "H2"))
        story.append(P(f"• {esc(titulo)}", "Sumario"))
        story.append(P(esc(url), "Link"))

    gabaritos = []
    for assunto in ASSUNTOS:
        story.append(PageBreak())
        story.append(P(esc(assunto["titulo"]), "H1"))
        story.append(P("Teoria objetiva", "H2"))
        for paragrafo in assunto["teoria"]:
            story.append(P(esc(paragrafo)))
        for nome, legenda in assunto["imagens"]:
            story.append(Spacer(1, 2 * mm))
            story.extend(imagem(nome, legenda))
        story.append(P("Exercícios de fixação", "H2"))
        story.append(P("Resolva sem consultar o gabarito. Nas questões abertas, escreva nas linhas."))
        local = 1
        for bloco in assunto["blocos"]:
            for item in bloco["questoes"]:
                story.append(questao_flow(local, item))
                gabaritos.append((assunto["titulo"], local, item))
                local += 1
        if local - 1 != 20:
            raise SystemExit(f"{assunto['id']} tem {local - 1}")

    story.append(PageBreak())
    story.append(P("Simulado final — 200 questões", "H1"))
    story.append(P(
        "O simulado reúne os dez assuntos, com vinte questões cada. "
        "Marque uma alternativa. Use a folha de respostas. Não consulte o gabarito antes de terminar."
    ))
    atual = None
    for i, item in enumerate(SIMULADO, 1):
        if item["assunto"] != atual:
            atual = item["assunto"]
            story.append(P(esc(atual), "H2"))
        story.append(questao_flow(i, {"tipo": "mc", "enunciado": item["enunciado"], "alts": item["alts"]}))

    story.append(PageBreak())
    story.append(P("Gabarito comentado dos exercícios", "H1"))
    story.append(P("Confira depois de resolver. O comentário indica a pista da resposta."))
    assunto_atual = None
    for titulo, local, item in gabaritos:
        if titulo != assunto_atual:
            assunto_atual = titulo
            story.append(P(esc(titulo), "H2"))
        story.append(P(f"<b>{local}.</b> {esc(item['gab'])}<br/>{esc(item['com'])}", "Gabarito"))

    story.append(PageBreak())
    story.append(P("Gabarito do simulado", "H1"))
    story.append(P("As respostas estão agrupadas de dez em dez."))
    linha = []
    for i, item in enumerate(SIMULADO, 1):
        linha.append(f"{i}-{item['gab']}")
        if len(linha) == 10:
            story.append(P("    ".join(linha), "Gabarito"))
            linha = []
    if linha:
        story.append(P("    ".join(linha), "Gabarito"))

    story.append(PageBreak())
    story.append(P("Folha de respostas do simulado", "H1"))
    story.append(P("Nome: ________________________________    Turma: __________    Data: ____/____/________"))
    story.append(Spacer(1, 3 * mm))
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
    tabela = Table([header] + rows, colWidths=[8 * mm, 6 * mm, 6 * mm, 6 * mm, 6 * mm] * 4, repeatRows=1)
    tabela.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, 0), "Sans-Bold"),
        ("FONTNAME", (0, 1), (-1, -1), "Sans"),
        ("FONTSIZE", (0, 0), (-1, -1), 7.5),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("GRID", (0, 0), (-1, -1), 0.3, black),
        ("BACKGROUND", (0, 0), (-1, 0), white),
        ("TEXTCOLOR", (0, 0), (-1, 0), black),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
        ("LEFTPADDING", (0, 0), (-1, -1), 1),
        ("RIGHTPADDING", (0, 0), (-1, -1), 1),
    ]))
    story.append(tabela)
    story.append(Spacer(1, 4 * mm))
    story.append(P("Total de acertos: __________ / 200", "Sumario"))

    doc.build(story, onFirstPage=cover_page, onLaterPages=header_footer)
    print(OUT)


if __name__ == "__main__":
    build()
