#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Resumo curto de Ciências do 6º ano, sem exercícios."""

import html

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.colors import white, black
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.platypus import SimpleDocTemplate, Paragraph, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont("Sans", "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Sans-Bold", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Serif", "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Serif-Bold", "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"))

OUT = "/workspace/Resumo_Ciencias_6ano.pdf"

ss = getSampleStyleSheet()
ss.add(ParagraphStyle(name="Titulo", fontName="Serif-Bold", fontSize=18, leading=22, textColor=black, spaceAfter=2))
ss.add(ParagraphStyle(name="Sub", fontName="Sans", fontSize=10, leading=13, textColor=black, spaceAfter=6))
ss.add(ParagraphStyle(name="H", fontName="Sans-Bold", fontSize=11.5, leading=14, textColor=black, spaceBefore=6, spaceAfter=2))
ss.add(ParagraphStyle(name="P", fontName="Serif", fontSize=10.5, leading=13.6, textColor=black, alignment=TA_JUSTIFY, spaceAfter=2))
ss.add(ParagraphStyle(name="Dica", fontName="Sans", fontSize=9.5, leading=12, textColor=black, spaceBefore=4, spaceAfter=1))


def esc(text):
    return html.escape(text, quote=False)


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(white)
    canvas.rect(0, A4[1] - 11 * mm, A4[0], 11 * mm, fill=1, stroke=0)
    canvas.setStrokeColor(black)
    canvas.setLineWidth(0.4)
    canvas.line(16 * mm, A4[1] - 11 * mm, A4[0] - 16 * mm, A4[1] - 11 * mm)
    canvas.setFillColor(black)
    canvas.setFont("Sans", 8)
    canvas.drawString(16 * mm, A4[1] - 7 * mm, "Ciências  ·  6º ano  ·  Resumo para estudar")
    canvas.line(16 * mm, 9 * mm, A4[0] - 16 * mm, 9 * mm)
    canvas.setFont("Sans", 8)
    canvas.drawString(16 * mm, 3.5 * mm, "Sem exercícios  ·  explicação curta")
    canvas.drawRightString(A4[0] - 16 * mm, 3.5 * mm, f"Página {doc.page}")
    canvas.restoreState()


SECOES = [
    ("1. A Terra é esférica", "A Terra é aproximadamente esférica. Evidências: o navio some primeiro pelo casco; a sombra da Terra na Lua é redonda; fotos do espaço mostram a esfera; dá para dar a volta ao mundo. O céu do Norte e o do Sul não mostram as mesmas estrelas."),
    ("2. Os movimentos da Terra", "Rotação é o giro da Terra em torno do próprio eixo, em cerca de 24 horas. Ela causa o dia e a noite. Translação é a volta ao redor do Sol, em cerca de 365 dias e 6 horas, e marca o ano. Com o eixo inclinado, a translação produz as estações."),
    ("3. O gnômon e as sombras", "Gnômon é uma vara que projeta sombra. Ao longo do dia, a sombra muda de tamanho e de direção, porque a Terra gira. Perto do meio-dia ela fica mais curta. No mesmo horário, a sombra muda ao longo do ano: no inverno fica mais longa, no verão mais curta."),
    ("4. Tipos de rochas e fósseis", "Rocha ígnea nasce do magma esfriado, como granito e basalto. Rocha sedimentar nasce de sedimentos compactados, como arenito e calcário. Rocha metamórfica muda por calor e pressão, como o mármore. Fóssil é resto ou marca de vida antiga e aparece mais em rocha sedimentar."),
    ("5. Níveis de organização", "A célula forma tecido. Tecidos formam órgão. Órgãos que trabalham juntos formam sistema. Os sistemas formam o organismo. Nenhum sistema trabalha sozinho."),
    ("6. Sistema digestório", "O alimento passa pela boca, faringe, esôfago, estômago, intestino delgado e intestino grosso. A maior parte dos nutrientes é absorvida no intestino delgado. Fígado, vesícula e pâncreas ajudam. Mastigar é digestão mecânica. Sucos e enzimas fazem digestão química."),
    ("7. Sistema respiratório", "O ar entra pelo nariz ou pela boca, passa pela traqueia e chega aos pulmões. Nos alvéolos, o oxigênio vai para o sangue e o gás carbônico sai. Inspirar é puxar o ar. Expirar é soltar o ar."),
    ("8. Sistema nervoso", "O sistema nervoso recebe informações e coordena respostas. O neurônio transmite a mensagem. O central é encéfalo e medula. O periférico são os nervos. Há ação voluntária, involuntária e reflexo."),
    ("9. Substâncias simples e compostas", "Substância simples tem um só elemento, como oxigênio, ferro e ouro. Substância composta tem dois ou mais elementos, como água, sal e gás carbônico. Mistura junta substâncias sem ser uma substância só."),
    ("10. Misturas homogêneas e heterogêneas", "Homogênea tem uma fase e aspecto uniforme: água com sal, água com açúcar, vinagre e ar. Heterogênea tem mais de uma fase: água com óleo, água com areia e granito. O leite parece uniforme, mas é heterogêneo."),
    ("11. Transformações químicas", "Transformação física muda forma ou estado, mas não cria substância nova. Transformação química forma produto novo. Pistas: gás, cor, cheiro, calor. Vinagre com bicarbonato solta gás. Assar o bolo também é transformação química."),
    ("12. Separação de misturas", "Catação escolhe à mão. Ventilação usa o vento. Peneiração separa tamanhos. O ímã separa ferro. Decantação e filtração separam areia e água. Evaporação tira o sal da água do mar. Destilação fracionada separa o petróleo. O método depende da mistura."),
]


def build():
    doc = SimpleDocTemplate(
        OUT, pagesize=A4,
        leftMargin=16 * mm, rightMargin=16 * mm,
        topMargin=16 * mm, bottomMargin=14 * mm,
        title="Resumo de Ciências — 6º ano",
        author="Material de revisão escolar",
    )
    story = [
        Paragraph("Resumo de Ciências", ss["Titulo"]),
        Paragraph("6º ano  ·  avaliação final  ·  para ler e lembrar", ss["Sub"]),
        Paragraph(esc("Este resumo explica os assuntos da prova com palavras simples. Não há exercícios. Leia um assunto por vez."), ss["P"]),
    ]
    for titulo, texto in SECOES:
        story.append(KeepTogether([
            Paragraph(esc(titulo), ss["H"]),
            Paragraph(esc(texto), ss["P"]),
        ]))
    story.append(Paragraph(esc("Para não esquecer: na prova, procure a evidência. A sombra, a camada da rocha, o órgão e a fase da mistura mostram a resposta."), ss["Dica"]))
    doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
    print(OUT)


if __name__ == "__main__":
    build()
