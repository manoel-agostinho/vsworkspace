#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Resumo curto de Português do 8º ano, sem exercícios."""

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
OUT = "/workspace/Resumo_Portugues_8ano.pdf"

ss = getSampleStyleSheet()
ss.add(ParagraphStyle(name="Titulo", fontName="Serif-Bold", fontSize=18, leading=22, textColor=NAVY, spaceAfter=2))
ss.add(ParagraphStyle(name="Sub", fontName="Sans", fontSize=10, leading=13, textColor=CLAY, spaceAfter=8))
ss.add(ParagraphStyle(name="H", fontName="Sans-Bold", fontSize=12, leading=15, textColor=NAVY, spaceBefore=7, spaceAfter=2))
ss.add(ParagraphStyle(name="P", fontName="Serif", fontSize=10.5, leading=13.8, textColor=black, alignment=TA_JUSTIFY, spaceAfter=2))
ss.add(ParagraphStyle(name="Ex", fontName="Sans", fontSize=10, leading=12.8, textColor=black, leftIndent=8, spaceAfter=1))
ss.add(ParagraphStyle(name="Dica", fontName="Sans", fontSize=9.5, leading=12.2, textColor=CLAY, spaceBefore=1, spaceAfter=1))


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
    canvas.drawString(16 * mm, A4[1] - 7 * mm, "Língua Portuguesa  ·  8º ano  ·  Resumo para estudar")
    canvas.setFillColor(NAVY)
    canvas.rect(0, 0, A4[0], 9 * mm, fill=1, stroke=0)
    canvas.setFillColor(white)
    canvas.setFont("Sans", 8)
    canvas.drawString(16 * mm, 3.5 * mm, "Sem exercícios  ·  explicação curta")
    canvas.drawRightString(A4[0] - 16 * mm, 3.5 * mm, f"Página {doc.page}")
    canvas.restoreState()


SECOES = [
    ("1. Interpretação e inferência", [
        "Compreender é achar o que o texto diz com todas as letras. Inferir é descobrir o que não está escrito, mas dá para concluir pelas pistas.",
        "A inferência precisa de pista: uma palavra, um contraste, uma ação, um silêncio. Sem pista, a conclusão é só chute.",
        "Informação explícita está escrita. Informação implícita precisa ser pensada. Um personagem pode representar muita gente, como o trabalhador que enfrenta o dia difícil e ainda sorri.",
    ], [
        "João pega dois ônibus lotados e ainda sorri.  →  ele enfrenta a dificuldade sem perder a esperança.",
    ], "Pergunte: o que está dito? O que só dá para concluir? Qual pista prova isso?"),
    ("2. Tirinhas", [
        "A tirinha é um texto curto, em quadrinhos, quase sempre com humor ou crítica. Ela mistura palavra e imagem.",
        "Linguagem verbal é o que está escrito: balão, legenda, som imitado, como Plaft! Linguagem não verbal é o desenho: rosto, gesto, cenário, ação.",
        "O humor muitas vezes nasce quando a fala diz uma coisa e a imagem mostra outra. Isso é quebra de expectativa. Ironia é dizer uma coisa e deixar claro o contrário.",
    ], [
        "O personagem diz “estou tranquilo”, mas o desenho mostra suor e olhos arregalados.",
    ], "Leia a tirinha inteira. Cruze o balão com o desenho."),
    ("3. Período simples e composto", [
        "Frase tem sentido completo. Oração tem verbo ou locução verbal. Período vai da letra maiúscula até o ponto.",
        "Período simples tem um só verbo, ou uma só locução: Os alunos vão revisar a matéria. A locução vão revisar conta como um verbo só.",
        "Período composto tem dois ou mais verbos: Os alunos revisaram a matéria e resolveram os exercícios.",
        "No composto, as orações podem ser coordenadas, mais independentes, ou subordinadas, quando uma depende da outra.",
    ], [
        "A turma chegou cedo.  →  simples.",
        "A turma chegou e começou a prova.  →  composto.",
    ], "Conte os verbos. Não conte vírgulas."),
    ("4. Oração subordinada substantiva subjetiva", [
        "Essa oração faz o papel de sujeito. Ela costuma vir depois de expressões como é preciso, é necessário, convém, importa.",
        "O teste do isso ajuda. É preciso que estudemos. Isso é preciso. Se a oração inteira vira isso e esse isso é o sujeito, a oração é subjetiva.",
        "A forma com que ou se é desenvolvida. A forma sem conjunção, com verbo no infinitivo, é reduzida: É preciso estudar.",
        "Para passar da reduzida para a desenvolvida, use que e o verbo no subjuntivo: É preciso que estudemos.",
    ], [
        "É importante que a turma revise.  →  subjetiva desenvolvida.",
        "É importante revisar.  →  subjetiva reduzida de infinitivo.",
    ], "Troque a oração por isso. Se isso for o sujeito, ela é subjetiva."),
    ("5. Oração causal e oração explicativa", [
        "A causal mostra a causa real do fato. Não saí porque choveu. A chuva causou a saída que não aconteceu.",
        "A explicativa não é a causa do fato. Ela justifica um pedido, uma ordem ou uma suposição. Entre, porque vai chover. A chuva não é a causa de entrar. Ela explica o pedido.",
        "Depois de ordem, pedido ou de palavras como deve e talvez, o porque costuma ser explicativo.",
    ], [
        "Fiquei em casa porque estava doente.  →  causal.",
        "Estude, porque a prova é amanhã.  →  explicativa.",
    ], "Pergunte: isso é o motivo do fato, ou só a justificativa do que foi dito?"),
    ("6. Complemento nominal e adjunto adnominal", [
        "Complemento nominal completa um nome: substantivo de ideia, adjetivo ou advérbio. Vem com preposição. Tenho certeza disso. Disso completa certeza.",
        "Adjunto adnominal acompanha o substantivo e o caracteriza ou especifica: o caderno azul, a casa de madeira.",
        "Depois de substantivo de ação, veja quem age e quem recebe. A leitura do aluno: o aluno lê, então do aluno é adjunto. A leitura do livro: o livro é lido, então do livro é complemento.",
        "Se o termo completa adjetivo ou advérbio, é complemento nominal: ansioso pela prova, perto da escola.",
    ], [
        "necessidade de apoio  →  apoio completa a ideia de necessidade. Complemento nominal.",
        "caderno de apoio  →  de apoio só caracteriza o caderno. Adjunto adnominal.",
    ], "Nome concreto costuma pedir adjunto. Nome de ideia, adjetivo e advérbio podem pedir complemento."),
    ("7. Formação de palavras", [
        "Derivação cria palavra nova a partir de outra. Prefixo vem antes: feliz, infeliz. Sufixo vem depois: festa, festeiro.",
        "Na derivação prefixal e sufixal, dá para tirar um pedaço e a palavra ainda existe. Infelizmente: existem infeliz e felizmente.",
        "Na parassíntese, prefixo e sufixo entram juntos. Não existem entarde nem tardecer. Por isso entardecer é parassintética.",
        "Neologismo é palavra nova. Às vezes a criação serve para humor ou crítica, como descarnavalizar.",
    ], [
        "infeliz  →  prefixo in-.",
        "entardecer  →  en- e -ecer juntos.",
    ], "Tire um pedaço de cada vez. Se a palavra some, os dois pedaços entraram juntos."),
    ("8. Regência e pronomes relativos", [
        "Regência é a ligação entre a palavra e o complemento que ela pede. Quem gosta, gosta de alguma coisa. Quem precisa, precisa de alguma coisa.",
        "O pronome relativo, como que, quem, onde e o qual, retoma um nome e começa outra oração.",
        "Se o verbo da segunda oração pede preposição, a preposição vem antes do relativo. Eu gostei do livro. O livro de que eu gostei.",
        "Onde serve para lugar físico. Para assunto, use em que ou sobre o qual: o assunto sobre o qual falamos.",
    ], [
        "Errado na norma-padrão: o livro que eu gostei.",
        "Certo: o livro de que eu gostei.",
    ], "Volte a frase para a ordem comum e veja qual preposição o verbo pede."),
    ("9. Transitividade verbal", [
        "Verbo intransitivo não pede objeto: O bebê dormiu.",
        "Verbo transitivo direto pede objeto sem preposição obrigatória. Desenha o quê? Novos caminhos.",
        "Verbo transitivo indireto pede objeto com preposição. Ela gosta de quê? De música.",
        "Verbo transitivo direto e indireto pede os dois: O professor entregou a prova aos alunos.",
        "Nem toda preposição depois do verbo é objeto. Cheguei à escola indica lugar. Verbo de ligação, como ser, estar e parecer, não pede objeto. Ele liga o sujeito a uma característica.",
    ], [
        "Li o livro.  →  transitivo direto.",
        "Gosto de música.  →  transitivo indireto.",
    ], "Ache o verbo e pergunte o quê, quem, de quê, a quem."),
    ("10. Orações adversativas", [
        "Oração adversativa mostra oposição, contraste ou ressalva. As palavras mais comuns são mas, porém, contudo, todavia, entretanto e no entanto.",
        "Somos dedicados, mas ainda podemos melhorar. A segunda oração faz uma ressalva.",
        "Não confunda com a soma. Estudei e revisei soma. Estudei, mas não revisei opõe.",
    ], [
        "Queria sair, porém começou a chover.",
    ], "Se a conjunção puder ser trocada por mas e o sentido continuar de oposição, a oração é adversativa."),
    ("11. Predicativo do sujeito e adjunto adnominal", [
        "O adjetivo junto do substantivo, no mesmo grupo, é adjunto adnominal: alunos felizes, viajantes tranquilos.",
        "Depois de verbo de ligação, o adjetivo caracteriza o sujeito e é predicativo: Os alunos estão felizes. Os viajantes parecem tranquilos.",
        "Verbos de ligação comuns: ser, estar, parecer, ficar, permanecer, continuar.",
        "Às vezes o predicativo aparece com outro verbo, quando a característica é do sujeito e não está só colada ao nome: Os atletas chegaram cansados.",
    ], [
        "Meninos alegres brincam.  →  alegres é adjunto.",
        "Os meninos estão alegres.  →  alegres é predicativo.",
    ], "Adjetivo colado ao nome: adjunto. Adjetivo depois de verbo de ligação: predicativo."),
]


def build():
    doc = SimpleDocTemplate(
        OUT, pagesize=A4,
        leftMargin=16 * mm, rightMargin=16 * mm,
        topMargin=16 * mm, bottomMargin=14 * mm,
        title="Resumo de Língua Portuguesa — 8º ano",
        author="Material de revisão escolar",
    )
    story = [
        Paragraph("Resumo de Português", ss["Titulo"]),
        Paragraph("8º ano  ·  para ler e lembrar antes da prova", ss["Sub"]),
        P("Este resumo explica, com palavras simples, os onze assuntos da revisão. Não há exercícios. Leia um assunto por vez e observe os exemplos."),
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
    story.append(Spacer(1, 3 * mm))
    story.append(P("Se um exemplo ainda parecer difícil, volte só à frase em destaque e leia em voz alta. O sentido da frase ajuda a lembrar a regra."))
    doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
    print(OUT)


if __name__ == "__main__":
    build()
