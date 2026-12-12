#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Resumo curto de Geografia do 6º ano, sem exercícios."""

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

OUT = "/workspace/Resumo_Geografia_6ano.pdf"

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
    canvas.drawString(16 * mm, A4[1] - 7 * mm, "Geografia  ·  6º ano  ·  Resumo para estudar")
    canvas.line(16 * mm, 9 * mm, A4[0] - 16 * mm, 9 * mm)
    canvas.setFont("Sans", 8)
    canvas.drawString(16 * mm, 3.5 * mm, "Sem exercícios  ·  explicação curta")
    canvas.drawRightString(A4[0] - 16 * mm, 3.5 * mm, f"Página {doc.page}")
    canvas.restoreState()


SECOES = [
    ("1. A esfera da vida", "Biosfera é a esfera da vida: plantas, animais e os lugares onde eles vivem. Ela depende do ar, da água, do solo e da luz. Recurso renovável se refaz, como sol, vento e água. Recurso não renovável existe em quantidade limitada, como petróleo e minério. Mesmo o renovável pode faltar se for usado ou poluído demais."),
    ("2. Os biomas", "Bioma é uma grande área com clima, solo, relevo, plantas e animais parecidos. Onde faz calor e chove muito, a floresta fica densa. Onde a chuva é pouca, as plantas se adaptam à seca. A altitude também muda a temperatura e a vegetação."),
    ("3. Os principais biomas terrestres", "No mundo há floresta equatorial, floresta temperada, taiga, tundra, savana, pradaria e deserto. No Brasil há seis biomas: Amazônia, Cerrado, Caatinga, Mata Atlântica, Pantanal e Pampa. O país tem climas diferentes: equatorial, tropical, tropical de altitude, semiárido e subtropical."),
    ("4. Estratégias de preservação dos biomas", "Preservar é manter água, solo, plantas e animais. Unidade de conservação é área protegida por lei. Proteção integral quase não permite uso direto. Uso sustentável permite uso com regra, como na reserva extrativista. Também ajudam reflorestar, proteger nascente e respeitar quem vive no bioma."),
    ("5. Espaço natural e espaço geográfico", "Espaço natural é onde a natureza predomina. Espaço geográfico é o espaço produzido pela sociedade, com natureza e trabalho humano. Cidade, estrada e lavoura são espaço geográfico. Transformar o espaço pode trazer conforto e também problema."),
    ("6. As paisagens", "Paisagem é o que se percebe em um lugar. Paisagem natural tem mais natureza. Paisagem cultural tem mais marca humana, como cidade e lavoura. A paisagem muda com o tempo. Povos originários, agropecuária e indústria transformam a paisagem de modos diferentes."),
    ("7. O lugar", "Lugar é o espaço vivido: onde a pessoa mora, estuda e cria vínculos. O lugar tem identidade e memória. Ele também muda. Cuidar da praça, do rio e da escola é cuidar do lugar da comunidade."),
    ("8. Orientação e localização", "O Sol nasce no Leste e se põe no Oeste. Os pontos cardeais são Norte, Sul, Leste e Oeste. Os colaterais são Nordeste, Noroeste, Sudeste e Sudoeste. De frente para o nascente, o Norte fica à esquerda. A rosa dos ventos mostra essas direções."),
    ("9. Representações do espaço", "O espaço pode virar croqui, mapa, globo, maquete, foto aérea, bloco-diagrama e perfil. O mapa precisa de título, legenda, escala, orientação e fonte. Na escala 1:100.000, 1 cm no mapa vale 1 km. O perfil mostra o relevo de lado."),
    ("10. As projeções cartográficas", "Projeção é o jeito de passar a Terra curva para o mapa plano. Toda projeção deforma forma, área ou distância. A cilíndrica usa cilindro e deforma mais perto dos polos. A cônica usa cone e serve melhor às latitudes médias. A plana, ou azimutal, é comum nos polos. Mercator preserva ângulos e aumenta áreas polares. Peters busca áreas mais proporcionais."),
    ("11. As tecnologias na Cartografia", "GPS usa satélites para dar latitude e longitude. Sensoriamento remoto tira informação de longe, por satélite ou avião. SIG junta mapas e dados no computador. A tecnologia ajuda, mas precisa de sinal, energia e de quem saiba ler o mapa."),
    ("12. Os movimentos da Terra", "A Terra faz rotação e translação. Rotação é o giro em torno do próprio eixo, em cerca de 24 horas. Translação é a volta ao redor do Sol, em cerca de 365 dias e 6 horas. Tempo é o estado da atmosfera agora. Clima é o padrão que se repete nos anos."),
    ("13. O movimento de translação", "A translação marca o ano. As 6 horas que sobram se acumulam e, a cada quatro anos, formam o ano bissexto, com 29 de fevereiro. O eixo é inclinado. As estações nascem da translação com essa inclinação, não só da distância até o Sol."),
    ("14. As estações do ano", "No hemisfério Sul, o verão começa por volta de 21 de dezembro e o inverno por volta de 21 de junho. No Norte, as estações são opostas. Solstício marca o dia mais longo ou a noite mais longa. Equinócio marca dia e noite com duração parecida. Superfície escura absorve mais calor."),
    ("15. O movimento de rotação", "A Terra gira de Oeste para Leste. Por isso existe dia e noite, e o Sol parece nascer no Leste. Esse movimento do Sol é aparente: quem gira é a Terra. A sombra muda ao longo do dia por causa da rotação."),
    ("16. Os fusos horários", "A Terra tem 360 graus e gira em 24 horas. Cada fuso tem cerca de 15 graus. O mundo tem 24 fusos. Greenwich é a referência. Para leste, a hora aumenta. Para oeste, diminui. O Brasil tem mais de um fuso porque é largo. A maior parte usa o horário de Brasília."),
    ("17. O trabalho e a produção do espaço", "O espaço é produzido pelo trabalho: casa, roça, estrada, fábrica e cidade. Cada sociedade transforma a natureza do seu jeito. Uma obra pode ajudar uns e prejudicar outros. Planejar o uso do solo ajuda a produzir sem destruir água, mata e moradia."),
    ("18. Ruralidades e o meio ambiente", "O campo tem lavoura, pecuária e vida mais espalhada. Campo não é atraso: também usa máquina e estrada. Sem cuidado, a agropecuária pode desmatar, gastar água, causar erosão e poluir rio. Mata ciliar, solo coberto e menos queimada ajudam a produzir e preservar."),
    ("19. O espaço urbano", "A cidade concentra casas, serviços e pessoas. Ela canaliza rio, cobre o solo e diminui a vegetação. Ilha de calor é o calor maior em áreas com asfalto, concreto, poluição e pouca árvore. Parque, árvore, esgoto tratado e reciclagem são ações para cuidar da cidade."),
]


def build():
    doc = SimpleDocTemplate(
        OUT, pagesize=A4,
        leftMargin=16 * mm, rightMargin=16 * mm,
        topMargin=16 * mm, bottomMargin=14 * mm,
        title="Resumo de Geografia — 6º ano",
        author="Material de revisão escolar",
    )
    story = [
        Paragraph("Resumo de Geografia", ss["Titulo"]),
        Paragraph("6º ano  ·  avaliação final  ·  para ler e lembrar", ss["Sub"]),
        Paragraph(esc("Este resumo explica os assuntos da prova com palavras simples. Não há exercícios. Leia um assunto por vez."), ss["P"]),
    ]
    for titulo, texto in SECOES:
        story.append(KeepTogether([
            Paragraph(esc(titulo), ss["H"]),
            Paragraph(esc(texto), ss["P"]),
        ]))
    story.append(Paragraph(esc("Para não esquecer: pergunte sempre o que mudou no lugar, quem mudou e qual foi o efeito na natureza e nas pessoas."), ss["Dica"]))
    doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
    print(OUT)


if __name__ == "__main__":
    build()
