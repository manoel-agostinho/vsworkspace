#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Resumo curto de Inglês do 6º ano, sem exercícios."""

import html

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white, black
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont("Sans", "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Sans-Bold", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Serif", "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Serif-Bold", "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"))

NAVY = HexColor("#1B3A4B")
CLAY = HexColor("#9C4328")
OUT = "/workspace/Resumo_Ingles_6ano.pdf"

ss = getSampleStyleSheet()
ss.add(ParagraphStyle(name="Titulo", fontName="Serif-Bold", fontSize=18, leading=22, textColor=black, spaceAfter=2))
ss.add(ParagraphStyle(name="Sub", fontName="Sans", fontSize=10, leading=13, textColor=black, spaceAfter=6))
ss.add(ParagraphStyle(name="H", fontName="Sans-Bold", fontSize=11.5, leading=14, textColor=black, spaceBefore=6, spaceAfter=2))
ss.add(ParagraphStyle(name="P", fontName="Serif", fontSize=10.5, leading=13.6, textColor=black, alignment=TA_JUSTIFY, spaceAfter=2))
ss.add(ParagraphStyle(name="Dica", fontName="Sans", fontSize=9.5, leading=12, textColor=black, spaceBefore=1, spaceAfter=1))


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
    canvas.drawString(16 * mm, A4[1] - 7 * mm, "English  ·  6º ano  ·  Resumo para estudar")
    canvas.line(16 * mm, 9 * mm, A4[0] - 16 * mm, 9 * mm)
    canvas.setFont("Sans", 8)
    canvas.drawString(16 * mm, 3.5 * mm, "Sem exercícios  ·  explicação curta")
    canvas.drawRightString(A4[0] - 16 * mm, 3.5 * mm, f"Página {doc.page}")
    canvas.restoreState()


SECOES = [
    ("1. Free time", "Free time é o tempo livre. Healthy é saudável. Unhealthy é pouco saudável. Jogar bola, caminhar, ler e conversar ajudam o corpo ou a mente. Tela o dia inteiro, sem sono e sem movimento, pode ser unhealthy. O problema é o excesso."),
    ("2. Healthy routine", "Routine é a rotina. Uma rotina saudável tem café da manhã, água, comida de verdade, escola, descanso e sono. Em inglês, a rotina usa o presente: I wake up. I have breakfast. I go to school."),
    ("3. Individualism and collectivism", "Individualism olha mais para a pessoa e suas escolhas. Collectivism olha mais para o grupo e a responsabilidade compartilhada. Um quarto só seu é mais individual. Um jardim da comunidade é mais coletivo. As duas ideias podem existir juntas."),
    ("4. Three sectors", "Primary sector tira coisas da natureza: plantar, pescar, minerar. Secondary sector transforma: fábrica e construção. Tertiary sector oferece serviço: escola, hospital, loja, ônibus."),
    ("5. Food: past and present", "No passado, muita família cozinhava em casa e comia junto. Hoje há mais comida de pacote e fast food, e também mais variedade. Compare quer dizer ver o que é parecido e o que mudou. Dá para escolher hábitos melhores hoje."),
    ("6. Animal classes", "Mammal: pelo e leite, como cachorro, baleia e morcego. Bird: penas e bico, como águia e pinguim. Reptile: escamas, como cobra. Amphibian: pele úmida, como sapo. Fish: guelras e nadadeiras. Baleia vive na água, mas é mammal, não fish."),
    ("7. Indigenous peoples", "Indigenous peoples são os povos originários do Brasil. Apoiar é respeitar terra, língua, cultura e direitos. Não invada o território. Não fale no lugar da comunidade. Ela deve decidir sobre o próprio futuro."),
    ("8. Concrete and abstract", "Concrete é o que se vê ou se toca: house, river, city. Abstract é ideia ou sentimento: freedom, friendship, peace, fear. City é concrete. Belonging, o sentimento de pertencer, pode ser abstract."),
    ("9. Inventions and materials", "Invention é uma criação útil: wheel, telephone, computer. Material é do que o objeto é feito: wood, metal, plastic, glass, paper, rubber. Uma bicicleta pode ter metal, borracha e plástico."),
    ("10. Games and toys", "No passado, muitos brinquedos eram simples: pião, bolinha de gude, jogos ao ar livre. Hoje também há videogame. Compare regras, material, lugar e contato com outras pessoas. Brincar e seguir regras continuam."),
    ("11. Human rights", "Human rights valem para toda pessoa: vida, liberdade, estudo, saúde, proteção contra violência. Criança também tem direito de estudar, brincar e estar segura. Discrimination é tratar alguém pior por causa de quem a pessoa é."),
    ("12. Maps", "Map é o desenho de um lugar visto de cima. Title diz o que o mapa mostra. Legend explica cores e símbolos. Scale relaciona o mapa com a distância real. Compass rose mostra north, south, east e west."),
    ("13. Solar System", "O Sol fica no centro e é uma star. Os oito planetas, em ordem, são Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus e Neptune. A Lua é satellite da Terra. Planeta não produz luz própria: reflete a luz do Sol."),
    ("14. Rotation and revolution", "Rotation é a Terra girando em torno de si. Dura cerca de 24 horas e causa dia e noite. Revolution é a volta da Terra ao redor do Sol. Dura cerca de 365 dias e marca o ano. As estações dependem da inclinação da Terra e dessa volta, não só da distância."),
    ("15. Earth and life", "A Terra sustenta a vida porque tem água líquida, ar, temperatura adequada e luz do Sol. Atmosphere é a camada de gases. Ela dá oxigênio e protege a vida. Plantas ajudam porque produzem oxigênio e servem de alimento."),
    ("16. Ecology", "Ecology estuda a relação entre os seres vivos e o environment. Pollution é sujeira que faz mal ao ar, à água ou ao solo. Recycle é usar de novo. Cuidar da natureza pode ser atitude de uma pessoa ou de um grupo, da escola e da sociedade."),
]


def build():
    doc = SimpleDocTemplate(
        OUT, pagesize=A4,
        leftMargin=16 * mm, rightMargin=16 * mm,
        topMargin=16 * mm, bottomMargin=14 * mm,
        title="Resumo de Inglês — 6º ano",
        author="Material de revisão escolar",
    )
    story = [
        Paragraph("Resumo de Inglês", ss["Titulo"]),
        Paragraph("6º ano  ·  avaliação final  ·  para ler e lembrar", ss["Sub"]),
        Paragraph(esc("Este resumo explica os assuntos da prova com palavras simples. Não há exercícios. Leia um assunto por vez e guarde as palavras em inglês."), ss["P"]),
    ]
    for titulo, texto in SECOES:
        story.append(KeepTogether([
            Paragraph(esc(titulo), ss["H"]),
            Paragraph(esc(texto), ss["P"]),
        ]))
    story.append(Spacer(1, 3 * mm))
    story.append(Paragraph(esc("Para não esquecer: leia a palavra em inglês em voz alta e diga o sentido em português."), ss["Dica"]))
    doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
    print(OUT)


if __name__ == "__main__":
    build()
