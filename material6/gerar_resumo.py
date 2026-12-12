#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Resumo curto de Português do 6º ano, sem exercícios."""

import html

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white, black
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont("Sans", "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Sans-Bold", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Serif", "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Serif-Bold", "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"))

NAVY = HexColor("#1B3A4B")
CLAY = HexColor("#9C4328")
OUT = "/workspace/Resumo_Portugues_6ano.pdf"

ss = getSampleStyleSheet()
ss.add(ParagraphStyle(name="Titulo", fontName="Serif-Bold", fontSize=18, leading=22, textColor=NAVY, spaceAfter=2))
ss.add(ParagraphStyle(name="Sub", fontName="Sans", fontSize=10, leading=13, textColor=CLAY, spaceAfter=8))
ss.add(ParagraphStyle(name="H", fontName="Sans-Bold", fontSize=12, leading=15, textColor=NAVY, spaceBefore=8, spaceAfter=3))
ss.add(ParagraphStyle(name="P", fontName="Serif", fontSize=10.5, leading=14, textColor=black, alignment=TA_JUSTIFY, spaceAfter=3))
ss.add(ParagraphStyle(name="Ex", fontName="Sans", fontSize=10, leading=13, textColor=black, leftIndent=8, spaceAfter=1))
ss.add(ParagraphStyle(name="Dica", fontName="Sans", fontSize=9.5, leading=12.5, textColor=CLAY, spaceBefore=1, spaceAfter=2))


def esc(text):
    return html.escape(text, quote=False)


def P(text, style="P"):
    return Paragraph(esc(text), ss[style])


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(NAVY)
    canvas.rect(0, A4[1] - 11 * mm, A4[0], 11 * mm, fill=1, stroke=0)
    canvas.setFillColor(white)
    canvas.setFont("Sans", 8)
    canvas.drawString(16 * mm, A4[1] - 7 * mm, "Língua Portuguesa  ·  6º ano  ·  Resumo para estudar")
    canvas.setFillColor(NAVY)
    canvas.rect(0, 0, A4[0], 9 * mm, fill=1, stroke=0)
    canvas.setFillColor(white)
    canvas.setFont("Sans", 8)
    canvas.drawString(16 * mm, 3.5 * mm, "Sem exercícios  ·  explicação curta")
    canvas.drawRightString(A4[0] - 16 * mm, 3.5 * mm, f"Página {doc.page}")
    canvas.restoreState()


SECOES = [
    ("1. Pronomes pessoais", [
        "Pronome é a palavra que fica no lugar do nome. Em vez de repetir “Marina”, a gente diz “ela”.",
        "Quem fala: eu, nós. Com quem se fala: tu, você, vocês. De quem se fala: ele, ela, eles, elas.",
        "Eu, tu, ele, nós e eles costumam ser quem faz a ação ou quem está de algum jeito: Eu li. Eles chegaram. Ela está cansada.",
        "Me, te, lhe, nos completam o verbo: O professor me chamou. Depois de palavrinhas como para, de e com, use mim, ti, ele: Este livro é para mim.",
        "Você parece “tu”, mas o verbo fica como em ele: Você chegou cedo.",
    ], [
        "Ela estudou.  →  ela está no lugar de uma menina.",
        "Este caderno é para mim.  →  depois de para, não se diz “para eu”.",
    ], "Pergunte: essa palavra faz a ação ou recebe a ação?"),
    ("2. Sinônimos e antônimos", [
        "Sinônimo é palavra de sentido parecido. Antônimo é palavra de sentido contrário.",
        "Rápido e veloz são sinônimos. Entrar e sair são antônimos.",
        "Nem todo sinônimo troca em qualquer frase. Casa e lar são parecidos, mas lar lembra família e carinho.",
        "Muitos contrários nascem com um pedacinho na frente: feliz e infeliz, possível e impossível, ligar e desligar.",
    ], [
        "A noite estava clara.  →  o contrário, aqui, é escura.",
        "O menino começou a prova.  →  começou e iniciou dizem quase a mesma coisa.",
    ], "Troque a palavra e releia. Se o sentido ficou igual, é sinônimo. Se virou o contrário, é antônimo."),
    ("3. Homônimos e parônimos", [
        "Homônimo é palavra igual, ou quase igual, com outro sentido. O contexto mostra qual sentido vale.",
        "Às vezes a escrita e o som são iguais: manga da blusa e manga, a fruta. Banco da praça e banco do dinheiro.",
        "Às vezes o som é igual e a escrita muda: cela da prisão e sela do cavalo. Conserto é arrumar. Concerto é show de música.",
        "Parônimo é palavra parecida, mas não igual: comprimento é medida. Cumprimento é oi, tchau ou fazer um dever.",
    ], [
        "O mecânico fez o conserto do carro.",
        "A orquestra fez um concerto.",
        "Qual é o comprimento da rua?",
    ], "Leia a frase inteira antes de escolher a palavra."),
    ("4. Acentuação gráfica", [
        "Em cada palavra, uma sílaba é falada mais forte. Ela se chama sílaba tônica. Em ca-FÉ, a forte é fé. Em ja-NE-la, a forte é ne.",
        "Se a sílaba forte é a última, a palavra é oxítona: café, funil. Se é a penúltima, a de antes da última, é paroxítona: mesa, fácil. Se é a antepenúltima, a terceira de trás para frente, é proparoxítona: lâmpada, médico.",
        "Toda proparoxítona tem acento: árvore, ônibus, sábado.",
        "Oxítona ganha acento quando termina em a, e, o, em, ens: sofá, você, cipó, também, parabéns. Caju e funil não ganham esse acento.",
        "Paroxítona ganha acento em alguns finais, como l, r, ão e duas vogais juntas: fácil, açúcar, órgão, história.",
    ], [
        "café  →  oxítona com acento.",
        "mesa  →  paroxítona sem acento.",
        "lâmpada  →  proparoxítona, sempre com acento.",
    ], "Primeiro ache a sílaba forte. Depois veja o final da palavra."),
    ("5. Verbos regulares e irregulares", [
        "Verbo é a palavra que mostra ação, estado ou acontecimento: correr, estar, chover.",
        "O verbo no dicionário termina em ar, er ou ir: cantar, vender, partir.",
        "Verbo regular segue um modelo. O começo da palavra fica igual e só o final muda: eu canto, tu cantas, ele canta.",
        "Verbo irregular muda de um jeito próprio e precisa ser decorado: fazer vira eu faço. Pedir vira eu peço. Trazer vira eu trago.",
        "Ser e ir mudam muito: eu sou, eu fui, eu era. Eu vou, eu fui, eu ia.",
    ], [
        "estudar  →  eu estudo. O começo estud- continua. É regular.",
        "fazer  →  eu faço. A forma mudou. É irregular.",
    ], "Compare com cantar, vender ou partir. Se não seguir o modelo, o verbo é irregular."),
    ("6. Tempos do modo indicativo", [
        "O indicativo conta um fato como certo: Eu estudo. Ontem choveu. Amanhã viajarei.",
        "Presente: acontece agora ou sempre. Agora eu leio. O Sol nasce todo dia.",
        "Pretérito é o passado. Perfeito: a ação acabou. Ontem eu estudei. Imperfeito: a ação era costume ou continuava. Quando eu era criança, eu brincava na rua.",
        "Mais-que-perfeito: uma ação do passado aconteceu antes de outra. Quando cheguei, a aula já tinha começado.",
        "Futuro do presente: ainda vai acontecer. Amanhã eu viajarei. Futuro do pretérito: aconteceria, muitas vezes numa hipótese. Se eu pudesse, eu viajaria.",
    ], [
        "estudo  →  presente.",
        "estudei  →  passado que terminou.",
        "estudava  →  passado de costume.",
        "estudarei  →  futuro.",
        "estudaria  →  futuro de uma hipótese.",
    ], "Procure palavras como agora, ontem, quando eu era, amanhã e se."),
    ("7. Período simples e composto", [
        "Frase é um recado com sentido completo. Pode ter verbo ou não. Silêncio! é frase.",
        "Oração é a frase que tem verbo. Período é a frase com verbo, fechada por ponto, interrogação ou exclamação.",
        "Período simples tem um só verbo, ou uma locução verbal. Locução é um grupo que vale como um verbo só: vou estudar, tinha chegado.",
        "Período composto tem dois ou mais verbos: A menina leu o livro e resumiu a história.",
        "Vírgula não cria verbo novo. “Maria, minha amiga, chegou cedo” continua simples, porque só há o verbo chegou.",
    ], [
        "O cachorro dormiu.  →  um verbo. Período simples.",
        "O cachorro latiu e correu.  →  dois verbos. Período composto.",
    ], "Conte os verbos. Um verbo: simples. Dois ou mais: composto."),
    ("8. Pontuação", [
        "A pontuação ajuda a ler no ritmo certo e a entender a frase.",
        "Vírgula marca pausa curta. Separa lista: Comprei lápis, caderno e borracha. Separa o chamado: Ana, venha cá. Não separe o sujeito do verbo: A menina correu.",
        "Dois-pontos avisam o que vem depois: uma lista, uma explicação ou uma fala. A professora disse: abram o caderno.",
        "Travessão marca a fala no diálogo, no começo da linha: — Já abrimos.",
        "Ponto de exclamação mostra emoção, susto, ordem ou pedido: Que alegria! Cuidado! Socorro! Frase só de informação termina com ponto final.",
    ], [
        "João, feche a porta.",
        "Leve três coisas: lápis, borracha e régua.",
        "— Posso entrar? — perguntou Lia.",
    ], "Leia em voz alta. A pausa, a fala e a emoção mostram qual sinal usar."),
]


def build():
    doc = SimpleDocTemplate(
        OUT, pagesize=A4,
        leftMargin=16 * mm, rightMargin=16 * mm,
        topMargin=16 * mm, bottomMargin=14 * mm,
        title="Resumo de Língua Portuguesa — 6º ano",
        author="Material de revisão escolar",
    )
    story = [
        Paragraph("Resumo de Português", ss["Titulo"]),
        Paragraph("6º ano  ·  para ler e lembrar antes da prova", ss["Sub"]),
        P("Este resumo explica, com palavras simples, os oito assuntos da revisão. Não há exercícios. Leia um assunto por vez e observe os exemplos."),
    ]
    for titulo, paragrafos, exemplos, dica in SECOES:
        bloco = [Paragraph(esc(titulo), ss["H"])]
        for paragrafo in paragrafos:
            bloco.append(P(paragrafo))
        bloco.append(Paragraph("Exemplos", ss["Dica"]))
        for exemplo in exemplos:
            bloco.append(Paragraph("•  " + esc(exemplo), ss["Ex"]))
        bloco.append(Paragraph("Para não esquecer: " + esc(dica), ss["Dica"]))
        story.append(KeepTogether(bloco))
    story.append(Spacer(1, 4 * mm))
    story.append(P("Se um exemplo ainda parecer difícil, volte só à frase em destaque e leia em voz alta. O sentido da frase ajuda a lembrar a regra."))
    doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
    print(OUT)


if __name__ == "__main__":
    build()
