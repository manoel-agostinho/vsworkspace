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
ss.add(ParagraphStyle(name="Titulo", fontName="Serif-Bold", fontSize=18, leading=22, textColor=black, spaceAfter=2))
ss.add(ParagraphStyle(name="Sub", fontName="Sans", fontSize=10, leading=13, textColor=black, spaceAfter=8))
ss.add(ParagraphStyle(name="H", fontName="Sans-Bold", fontSize=12, leading=15, textColor=black, spaceBefore=8, spaceAfter=3))
ss.add(ParagraphStyle(name="P", fontName="Serif", fontSize=10.5, leading=14, textColor=black, alignment=TA_JUSTIFY, spaceAfter=3))
ss.add(ParagraphStyle(name="Ex", fontName="Sans", fontSize=10, leading=13, textColor=black, leftIndent=8, spaceAfter=1))
ss.add(ParagraphStyle(name="Dica", fontName="Sans", fontSize=9.5, leading=12.5, textColor=black, spaceBefore=1, spaceAfter=2))


def esc(text):
    return html.escape(text, quote=False)


def P(text, style="P"):
    return Paragraph(esc(text), ss[style])


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(white)
    canvas.rect(0, A4[1] - 11 * mm, A4[0], 11 * mm, fill=1, stroke=0)
    canvas.setStrokeColor(black)
    canvas.setLineWidth(0.4)
    canvas.line(16 * mm, A4[1] - 11 * mm, A4[0] - 16 * mm, A4[1] - 11 * mm)
    canvas.setFillColor(black)
    canvas.setFont("Sans", 8)
    canvas.drawString(16 * mm, A4[1] - 7 * mm, "Língua Portuguesa  ·  6º ano  ·  Resumo para estudar")
    canvas.line(16 * mm, 9 * mm, A4[0] - 16 * mm, 9 * mm)
    canvas.setFont("Sans", 8)
    canvas.drawString(16 * mm, 3.5 * mm, "Sem exercícios  ·  explicação curta")
    canvas.drawRightString(A4[0] - 16 * mm, 3.5 * mm, f"Página {doc.page}")
    canvas.restoreState()


SECOES = [
    ("1. Adjetivos e suas flexões", [
        "Adjetivo é a palavra que conta como é uma pessoa, um animal ou uma coisa: menina alegre, dia frio.",
        "O adjetivo acompanha o nome. Por isso muda com ele: menino alto, menina alta, meninos altos.",
        "Alguns adjetivos não mudam no feminino: aluno feliz, aluna feliz.",
        "O grau compara ou aumenta a qualidade. Tão alto quanto é igualdade. Mais alto que é superioridade. Muito alto ou altíssimo aumenta a qualidade sem comparar.",
    ], [
        "as casas antigas  →  casas e antigas estão no feminino plural.",
        "Lia é tão alta quanto Ana.  →  as duas têm a mesma altura.",
    ], "Ache o substantivo. Depois veja se o adjetivo combina com ele."),
    ("2. Pronomes", [
        "Pronome fica no lugar do nome ou acompanha o nome. Em vez de repetir Marina, a gente diz ela.",
        "Pessoais: eu, tu, ele, nós, eles. Depois de para, de e com, use mim, ti, ele: Este livro é para mim.",
        "Demonstrativos mostram posição. Este fica perto de mim. Esse fica perto de você. Aquele fica longe dos dois.",
        "Possessivos mostram de quem é: meu, teu, seu, nosso. Eles combinam com a coisa: meu caderno, minha mochila.",
        "Indefinidos não dizem exatamente quem ou quanto: alguém, ninguém, algum, nenhum. Interrogativos abrem pergunta: quem, qual, quanto.",
    ], [
        "Este caderno é meu.  →  este mostra o que está perto; meu mostra de quem é.",
        "Quem chegou?  →  quem abre a pergunta.",
    ], "Veja se a palavra troca o nome, mostra posição, mostra posse, deixa algo vago ou faz pergunta."),
    ("3. Sinônimos e antônimos", [
        "Sinônimo é palavra de sentido parecido. Antônimo é palavra de sentido contrário.",
        "Rápido e veloz são sinônimos. Entrar e sair são antônimos.",
        "Nem todo sinônimo troca em qualquer frase. Casa e lar são parecidos, mas lar lembra família e carinho.",
        "Muitos contrários nascem com um pedacinho na frente: feliz e infeliz, possível e impossível, ligar e desligar.",
    ], [
        "A noite estava clara.  →  o contrário, aqui, é escura.",
        "O menino começou a prova.  →  começou e iniciou dizem quase a mesma coisa.",
    ], "Troque a palavra e releia. Se o sentido ficou igual, é sinônimo. Se virou o contrário, é antônimo."),
    ("4. Homônimos e parônimos", [
        "Homônimo é palavra igual, ou quase igual, com outro sentido. O contexto mostra qual sentido vale.",
        "Às vezes a escrita e o som são iguais: manga da blusa e manga, a fruta. Banco da praça e banco do dinheiro.",
        "Às vezes o som é igual e a escrita muda: cela da prisão e sela do cavalo. Conserto é arrumar. Concerto é show de música.",
        "Parônimo é palavra parecida, mas não igual: comprimento é medida. Cumprimento é oi, tchau ou fazer um dever.",
    ], [
        "O mecânico fez o conserto do carro.",
        "A orquestra fez um concerto.",
        "Qual é o comprimento da rua?",
    ], "Leia a frase inteira antes de escolher a palavra."),
    ("5. Acentuação gráfica", [
        "Em cada palavra, uma sílaba é falada mais forte. Ela se chama sílaba tônica. Em ca-FÉ, a forte é fé. Em ja-NE-la, a forte é ne.",
        "Se a sílaba forte é a última, a palavra é oxítona: café, funil. Se é a penúltima, a de antes da última, é paroxítona: mesa, fácil. Se é a antepenúltima, a terceira de trás para frente, é proparoxítona: lâmpada, médico.",
        "Toda proparoxítona tem acento: árvore, ônibus, sábado.",
        "Oxítona ganha acento quando termina em a, e, o, em, ens: sofá, você, cipó, também, parabéns. Caju e funil não ganham esse acento.",
        "Paroxítona ganha acento em alguns finais, como l, r, ão e duas vogais juntas: fácil, açúcar, órgão, história.",
        "Ditongo é quando duas vogais ficam na mesma sílaba: pai, céu. Hiato é quando cada vogal fica numa sílaba: sa-í-da. O i e o u tônicos sozinhos na sílaba levam acento: saída, baú. Depois da reforma, voo e enjoo ficam sem acento.",
    ], [
        "café  →  oxítona com acento.",
        "mesa  →  paroxítona sem acento.",
        "lâmpada  →  proparoxítona, sempre com acento.",
    ], "Primeiro ache a sílaba forte. Depois veja o final da palavra."),
    ("6. Verbo: pessoa, número, modos e formas nominais", [
        "Verbo mostra ação, estado ou acontecimento. Ele muda conforme quem faz: eu canto, nós cantamos. Isso é pessoa e número.",
        "Há três modos. Indicativo conta um fato como certo: Eu estudo. Subjuntivo mostra dúvida ou desejo: Talvez eu estude. Imperativo dá ordem ou pedido: Estude agora.",
        "As formas nominais não se conjugam como eu, tu, ele. Infinitivo é o nome do verbo: cantar. Gerúndio mostra ação acontecendo: cantando. Particípio mostra ação terminada: cantado. O particípio de fazer é feito.",
        "Verbo regular segue um modelo: eu canto, tu cantas. Verbo irregular muda: fazer vira eu faço. Ser e ir mudam muito: eu sou, eu fui.",
    ], [
        "nós cantamos  →  primeira pessoa do plural.",
        "Talvez ela chegue.  →  subjuntivo, porque não é certeza.",
        "Feche a porta.  →  imperativo, porque é ordem.",
    ], "Pergunte: é certeza, dúvida ou ordem? Se o verbo não está numa pessoa, veja se termina em ar, er, ir, ndo, ado ou ido."),
    ("7. Tempos do modo indicativo", [
        "O indicativo conta um fato como certo: Eu estudo. Ontem choveu. Amanhã viajarei.",
        "Presente: acontece agora ou sempre. Agora eu leio. O Sol nasce todo dia.",
        "Pretérito é o passado. Perfeito: a ação acabou. Ontem eu estudei. Imperfeito: a ação era costume ou continuava. Quando eu era criança, eu brincava na rua.",
        "Mais-que-perfeito: uma ação do passado aconteceu antes de outra. Quando cheguei, a aula já tinha começado.",
        "Futuro do presente: ainda vai acontecer. Amanhã eu viajarei. Futuro do pretérito: aconteceria, muitas vezes numa hipótese. Se eu pudesse, eu viajaria.",
        "O tempo também muda o jeito de contar. O perfeito faz a história andar, porque a ação acabou. O imperfeito mostra costume ou o que estava acontecendo.",
    ], [
        "estudo  →  presente.",
        "estudei  →  passado que terminou.",
        "estudava  →  passado de costume.",
        "estudarei  →  futuro.",
        "estudaria  →  futuro de uma hipótese.",
    ], "Procure palavras como agora, ontem, quando eu era, amanhã e se."),
    ("8. Frase, oração, período e determinantes", [
        "Frase é um recado com sentido completo. Pode ter verbo ou não. Silêncio! é frase.",
        "Oração é a parte que se organiza em volta de um verbo. Período é uma ou mais orações, fechadas por ponto, interrogação ou exclamação.",
        "Período simples tem um só verbo, ou uma locução verbal: vou estudar. Período composto tem dois ou mais verbos.",
        "Determinante é a palavra que acompanha o substantivo. Artigo: o livro, um livro. Numeral: dois livros. Adjetivo: livro novo. Pronome: este livro, meu livro, algum livro.",
        "Essas palavras combinam com o nome: os dois cadernos novos.",
    ], [
        "O cachorro dormiu.  →  um verbo. Período simples.",
        "estes três livros antigos  →  estes, três e antigos acompanham livros.",
    ], "Para achar a oração, procure o verbo. Para achar o determinante, veja o que está junto do substantivo."),
    ("9. Pontuação", [
        "A pontuação ajuda a ler no ritmo certo e a entender a frase.",
        "Vírgula marca pausa curta. Separa lista: Comprei lápis, caderno e borracha. Separa o chamado: Ana, venha cá. Não separe o sujeito do verbo: A menina correu.",
        "Dois-pontos avisam o que vem depois: uma lista, uma explicação ou uma fala. A professora disse: abram o caderno.",
        "Travessão marca a fala no diálogo, no começo da linha: — Já abrimos.",
        "Ponto de exclamação mostra emoção, susto, ordem ou pedido: Que alegria! Cuidado! Socorro! Frase só de informação termina com ponto final.",
        "Quando duas orações independentes ficam lado a lado, a vírgula pode separá-las, mesmo sem e ou mas: Cheguei, abri a janela, olhei a rua.",
    ], [
        "João, feche a porta.",
        "Leve três coisas: lápis, borracha e régua.",
        "— Posso entrar? — perguntou Lia.",
    ], "Leia em voz alta. A pausa, a fala e a emoção mostram qual sinal usar."),
    ("10. Período composto por coordenação", [
        "Na coordenação, cada oração tem sentido sozinha. Uma não depende da outra: A menina leu e resumiu a história.",
        "Se não há palavrinha de ligação, a oração é assindética. A vírgula pode separar: Cheguei, abri a porta.",
        "Se há conjunção, a oração é sindética. E soma. Mas opõe. Ou indica escolha. Logo mostra conclusão.",
        "Não confunda com a oração que depende da outra: Saí quando a chuva parou. Aqui, quando marca uma oração que completa a outra.",
    ], [
        "Estudei, mas ainda tenho dúvida.  →  mas opõe as duas ideias.",
        "Cheguei, sentei, abri o livro.  →  orações sem conjunção, separadas por vírgula.",
    ], "Separe os verbos. Se cada oração pode ficar sozinha, o período é coordenado."),
    ("11. Discurso direto, discurso indireto e coesão", [
        "Para o texto não repetir o mesmo nome, use pronome: Marina chegou. Ela sentou. Ela retoma Marina.",
        "Sinônimo também ajuda: o cachorro, o animal. A frase continua falando do mesmo ser.",
        "Discurso direto repete a fala do personagem. Costuma ter dois-pontos e travessão: Paulo disse: — Chegarei cedo.",
        "Discurso indireto é o narrador contando a fala. Não usa travessão e muda a pessoa e o tempo: Paulo disse que chegaria cedo.",
    ], [
        "Lia disse: — Estou cansada.  →  discurso direto.",
        "Lia disse que estava cansada.  →  discurso indireto.",
    ], "Se a fala aparece como foi dita, é direto. Se o narrador conta a fala, é indireto."),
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
        P("Este resumo explica, com palavras simples, os assuntos da avaliação. Não há exercícios. Leia um assunto por vez e observe os exemplos."),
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
