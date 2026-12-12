# -*- coding: utf-8 -*-
"""Simulado de Geografia, 6º ano: 100 questões."""

import random

SIMULADO = []


def add(assunto, items):
    for enun, alts, gab in items:
        SIMULADO.append({"enunciado": enun, "alts": alts, "gab": gab, "assunto": assunto})


add("A esfera da vida", [
    ("A biosfera é:", ["o conjunto dos seres vivos e dos lugares onde a vida existe.", "somente as rochas.", "somente o ar.", "somente o petróleo."], "A"),
    ("A atmosfera corresponde:", ["ao ar.", "somente aos oceanos.", "somente ao solo.", "somente às cidades."], "A"),
    ("Rios e oceanos fazem parte da:", ["hidrosfera.", "litosfera, porque água é rocha.", "rosa dos ventos.", "escala."], "A"),
    ("Solo e rochas fazem parte da:", ["litosfera.", "atmosfera.", "biosfera, porque rocha é ser vivo.", "longitude."], "A"),
    ("Petróleo é recurso:", ["não renovável.", "renovável em um dia.", "igual ao vento.", "que nunca acaba."], "A"),
    ("A água pode faltar mesmo sendo renovável se:", ["for poluída ou usada mais rápido do que se renova.", "nunca for usada.", "estiver no ciclo e for cuidada.", "não existir em nenhum lugar."], "A"),
])

add("Os biomas", [
    ("Bioma é:", ["uma grande área com clima, vegetação e fauna parecidos.", "somente uma árvore.", "somente um rio.", "um tipo de escala."], "A"),
    ("Clima, solo e relevo ajudam a explicar:", ["a vegetação de um bioma.", "somente o nome da rua.", "somente a hora do dia.", "a legenda sem conteúdo."], "A"),
    ("Onde chove muito e faz calor, a vegetação tende a ser:", ["mais densa.", "sempre de cacto.", "ausente.", "igual à tundra."], "A"),
    ("Vegetação adaptada à seca aparece onde:", ["a chuva é rara.", "chove o ano inteiro.", "há gelo permanente em qualquer latitude.", "não existe solo."], "A"),
    ("Área de transição entre biomas:", ["mistura características dos dois.", "não existe.", "é sempre um mapa.", "não tem seres vivos."], "A"),
])

add("Os principais biomas terrestres", [
    ("A floresta equatorial é:", ["quente, úmida e rica em espécies.", "fria e sem chuva.", "coberta só de musgo.", "igual ao deserto."], "A"),
    ("A tundra tem principalmente:", ["musgos e líquens.", "árvores de 60 metros.", "cactos.", "palmeiras."], "A"),
    ("A taiga também é chamada de:", ["floresta boreal.", "caatinga.", "pantanal.", "pampa."], "A"),
    ("A Caatinga tem clima:", ["semiárido.", "polar.", "sempre encharcado.", "sem estação seca e com muita neve."], "A"),
    ("O Cerrado é conhecido como:", ["a savana brasileira.", "a tundra do Sul.", "o deserto do litoral.", "a floresta boreal."], "A"),
    ("O Pantanal se destaca porque:", ["parte da área alaga em certos meses.", "não tem água.", "fica só no deserto.", "não tem rio."], "A"),
])

add("Estratégias de preservação dos biomas", [
    ("Unidade de conservação é:", ["uma área protegida por lei.", "qualquer estacionamento.", "um minério.", "uma projeção."], "A"),
    ("Na proteção integral, o uso direto dos recursos é:", ["muito restrito.", "livre e sem regra.", "obrigatório.", "igual ao de uma fábrica."], "A"),
    ("Reflorestar significa:", ["plantar vegetação onde ela foi perdida.", "cortar todas as árvores.", "secar um rio.", "jogar lixo na nascente."], "A"),
    ("Corredor ecológico serve para:", ["ligar áreas verdes.", "separar para sempre cada pedaço de mata.", "aumentar o asfalto.", "substituir a água."], "A"),
    ("Sustentabilidade é:", ["usar hoje sem impedir a vida de quem virá depois.", "esgotar o recurso.", "ignorar a comunidade.", "poluir a nascente."], "A"),
])

add("Espaço natural e espaço geográfico", [
    ("Espaço natural é aquele em que:", ["predominam elementos da natureza.", "só existem fábricas.", "não há solo.", "o mapa substitui a paisagem."], "A"),
    ("Espaço geográfico é:", ["o espaço produzido pela sociedade.", "somente o espaço sem pessoas.", "somente o céu.", "um ponto cardeal."], "A"),
    ("Uma cidade é exemplo de:", ["espaço transformado pelo trabalho humano.", "espaço sem sociedade.", "bioma polar.", "latitude."], "A"),
    ("O espaço geográfico inclui:", ["natureza e sociedade.", "somente prédios, sem natureza.", "somente animais, sem pessoas.", "somente a legenda."], "A"),
    ("Transformar o espaço:", ["pode trazer benefício e também impacto.", "é sempre bom para todos.", "nunca muda a natureza.", "existe só no desenho."], "A"),
])

add("As paisagens", [
    ("Paisagem é:", ["o que se pode perceber em um lugar.", "somente o que é bonito.", "somente o mapa.", "somente o clima."], "A"),
    ("Paisagem cultural mostra:", ["marcas do trabalho humano.", "nenhuma ação humana.", "somente estrelas.", "somente a escala."], "A"),
    ("Uma lavoura é paisagem cultural porque:", ["foi organizada pelo trabalho.", "não tem planta.", "é só natural.", "não muda o solo."], "A"),
    ("A paisagem muda porque:", ["o tempo e o trabalho transformam o lugar.", "ela é sempre igual.", "o mapa impede mudanças.", "a natureza não participa."], "A"),
    ("A industrialização costuma:", ["criar fábricas, estradas e novos bairros.", "deixar a paisagem sem obra.", "acabar com todas as cidades.", "apagar o relevo."], "A"),
])

add("O lugar", [
    ("Na Geografia, lugar é:", ["o espaço vivido, com vínculos.", "somente uma coordenada.", "somente um país distante.", "somente a escala."], "A"),
    ("O lugar tem identidade porque:", ["as pessoas criam memória com ele.", "não muda nunca.", "não tem nome.", "existe só no desenho."], "A"),
    ("A escola pode ser um lugar porque:", ["é espaço de convivência.", "ninguém a frequenta.", "é só um número.", "não fica no bairro."], "A"),
    ("Estudar o lugar de vivência ajuda a:", ["perceber mudanças do espaço próximo.", "ignorar o bairro.", "trocar o norte.", "apagar a memória."], "A"),
    ("Cuidar do lugar significa:", ["respeitar o espaço da comunidade.", "sujar o rio.", "ignorar os moradores.", "achar que o bairro não importa."], "A"),
])

add("Orientação e localização", [
    ("O Sol nasce no:", ["Leste.", "Oeste.", "Sul, sempre.", "Norte, sempre."], "A"),
    ("O poente indica o:", ["Oeste.", "Leste.", "Norte.", "Sudeste."], "A"),
    ("Os pontos cardeais são:", ["Norte, Sul, Leste e Oeste.", "somente Nordeste e Sudoeste.", "latitude e longitude.", "manhã e tarde."], "A"),
    ("Nordeste é ponto:", ["colateral.", "cardeal.", "de escala.", "de fuso apenas."], "A"),
    ("De frente para o nascente, o Norte fica:", ["à esquerda.", "à direita.", "atrás.", "embaixo, sempre."], "A"),
    ("A rosa dos ventos mostra:", ["as direções.", "a chuva.", "a população.", "o relevo."], "A"),
])

add("Representações do espaço", [
    ("A legenda do mapa:", ["explica símbolos e cores.", "substitui o título.", "apaga a escala.", "mostra só a hora."], "A"),
    ("Na escala 1:100.000, 1 cm no mapa vale:", ["1 km.", "1 metro.", "100 km.", "100.000 km."], "A"),
    ("A escala gráfica é:", ["uma barrinha que mostra a distância real.", "uma frase sem medida.", "o Norte.", "um bioma."], "A"),
    ("O perfil topográfico mostra:", ["o relevo visto de lado.", "somente a população.", "somente o fuso.", "a bandeira."], "A"),
    ("A maquete é uma representação:", ["tridimensional.", "somente escrita.", "sem forma.", "igual à latitude."], "A"),
])

add("As projeções cartográficas", [
    ("Projeção cartográfica é:", ["o jeito de passar a Terra curva para o plano.", "a medida da chuva.", "um bioma.", "a hora."], "A"),
    ("Toda projeção:", ["deforma alguma coisa.", "mantém tudo perfeito.", "apaga os continentes.", "serve só para o bairro."], "A"),
    ("A projeção cilíndrica usa:", ["um cilindro.", "somente um ponto no polo.", "um triângulo.", "uma régua sem mapa."], "A"),
    ("A projeção cônica é mais usada em:", ["latitudes médias.", "somente o polo, sempre.", "o fundo do oceano.", "a medida da hora."], "A"),
    ("A projeção plana, ou azimutal, é comum em mapas:", ["dos polos.", "de uma rua sem direção.", "sem escala.", "que não mostram a Terra."], "A"),
])

add("As tecnologias na Cartografia", [
    ("O GPS informa a localização por meio de:", ["satélites.", "somente a chuva.", "somente a bússola antiga.", "biomas."], "A"),
    ("Sensoriamento remoto obtém informação:", ["sem contato direto, como por satélite.", "somente tocando o solo.", "somente com lápis.", "sem imagem."], "A"),
    ("Uma imagem de satélite pode mostrar:", ["desmatamento e crescimento da cidade.", "somente o cheiro da mata.", "o nome dos moradores.", "a nota da prova."], "A"),
    ("Um limite do GPS é:", ["falhar sem sinal ou sem bateria.", "funcionar melhor em túnel fechado.", "não usar satélite.", "substituir a latitude."], "A"),
    ("Mesmo com aplicativo, ainda é preciso:", ["saber ler escala e legenda.", "ignorar o mapa.", "decorar só o nome do aplicativo.", "não olhar o terreno."], "A"),
])

add("Os movimentos da Terra", [
    ("Rotação é o giro da Terra:", ["em torno do próprio eixo.", "em torno do Sol.", "em torno da Lua.", "em torno de uma cidade."], "A"),
    ("Translação é a volta da Terra:", ["ao redor do Sol.", "em torno de si.", "em torno de uma rua.", "sem órbita."], "A"),
    ("A rotação dura cerca de:", ["24 horas.", "365 dias.", "12 anos.", "1 hora."], "A"),
    ("Tempo atmosférico é:", ["o estado da atmosfera em um momento.", "a média de muitos anos.", "um bioma.", "a escala."], "A"),
    ("Clima é:", ["o padrão do tempo ao longo dos anos.", "somente a chuva de hoje.", "um ponto cardeal.", "a sombra de agora."], "A"),
])

add("O movimento de translação", [
    ("A translação dura cerca de:", ["365 dias e 6 horas.", "24 horas.", "12 horas.", "7 dias."], "A"),
    ("O ano bissexto tem:", ["366 dias.", "365 dias.", "360 dias.", "300 dias."], "A"),
    ("O ano bissexto existe porque:", ["sobram cerca de 6 horas a cada volta.", "a Terra para no inverno.", "o Sol se apaga.", "a rotação dura um ano."], "A"),
    ("A causa principal das estações é:", ["a translação com o eixo inclinado.", "somente a distância até o Sol.", "somente a rotação.", "a escala."], "A"),
    ("O eixo da Terra é:", ["inclinado.", "sempre reto em relação à órbita.", "inexistente.", "igual a uma estrada."], "A"),
])

add("As estações do ano", [
    ("No hemisfério Sul, o verão começa por volta de:", ["21 de dezembro.", "21 de junho.", "21 de março.", "21 de setembro."], "A"),
    ("Quando é verão no Sul, no Norte é:", ["inverno.", "verão também.", "sempre primavera.", "sempre outono."], "A"),
    ("No solstício de verão, o dia é:", ["o mais longo.", "o mais curto.", "igual à noite em todo o planeta, sempre.", "inexistente."], "A"),
    ("No equinócio, dia e noite:", ["têm duração parecida.", "não existem.", "são sempre de 24 horas de sol.", "param."], "A"),
    ("O inverno no hemisfério Sul começa por volta de:", ["21 de junho.", "21 de dezembro.", "1 de janeiro.", "21 de setembro."], "A"),
    ("Asfalto escuro:", ["absorve mais calor.", "fica sempre frio.", "não recebe Sol.", "vira gelo no verão."], "A"),
])

add("O movimento de rotação", [
    ("A principal consequência da rotação é:", ["o dia e a noite.", "a formação dos biomas sozinha.", "a criação dos continentes em um dia.", "a parada dos ventos."], "A"),
    ("A Terra gira de:", ["Oeste para Leste.", "Leste para Oeste.", "Norte para Sul apenas.", "cima para baixo."], "A"),
    ("O movimento do Sol no céu é:", ["aparente.", "real, porque o Sol dá a volta na Terra.", "causado pela Lua.", "causado pelo mapa."], "A"),
    ("A sombra muda ao longo do dia por causa:", ["da rotação.", "da escala.", "do nome do mês.", "da legenda."], "A"),
    ("O eixo da rotação passa:", ["pelos polos.", "por uma estrada real.", "somente pelo Equador desenhado no chão.", "por um meridiano de papel."], "A"),
])

add("Os fusos horários", [
    ("O mundo tem:", ["24 fusos.", "2 fusos.", "100 fusos.", "1 fuso sem diferença."], "A"),
    ("Cada fuso corresponde a cerca de:", ["15 graus de longitude.", "90 graus de latitude.", "1 grau.", "360 horas."], "A"),
    ("A leste de Greenwich, a hora:", ["aumenta.", "diminui sempre.", "não muda.", "vira latitude."], "A"),
    ("O Brasil tem mais de um fuso porque:", ["é largo de leste a oeste.", "não gira.", "fica todo no mesmo meridiano.", "não usa longitude."], "A"),
    ("Se em Brasília são 12 horas, uma hora a oeste são:", ["11 horas.", "13 horas.", "18 horas.", "12 horas em qualquer lugar do país."], "A"),
])

add("O trabalho e a produção do espaço", [
    ("O espaço geográfico é produzido:", ["pelo trabalho humano.", "sem ação da sociedade.", "somente pela rotação.", "somente pela legenda."], "A"),
    ("Abrir uma estrada:", ["transforma o espaço.", "deixa a paisagem intocada.", "cria um bioma polar.", "muda a latitude."], "A"),
    ("Sociedades diferentes produzem espaços diferentes porque:", ["têm técnicas e interesses diferentes.", "vivem fora da natureza.", "não trabalham.", "usam só o mesmo mapa."], "A"),
    ("Uma obra pode:", ["beneficiar uns e prejudicar outros.", "ser boa para todos, sempre.", "nunca mudar a natureza.", "existir só no desenho."], "A"),
    ("Planejar o uso do solo serve para:", ["organizar onde construir, plantar e preservar.", "impedir qualquer uso.", "substituir a água.", "acabar com o trabalho."], "A"),
])

add("Ruralidades e o meio ambiente", [
    ("O espaço rural é marcado por:", ["lavoura, pecuária e vida no campo.", "somente prédios altos.", "somente shopping.", "ausência de trabalho."], "A"),
    ("O campo de hoje:", ["pode usar máquina e comunicação.", "não tem técnica.", "é floresta sem pessoas.", "não produz alimento."], "A"),
    ("Mata ciliar é:", ["a vegetação da beira do rio.", "o asfalto.", "uma indústria.", "uma projeção."], "A"),
    ("Solo descoberto pode sofrer:", ["erosão.", "nenhuma perda.", "aumento de mata sozinho.", "formação de geleira no sertão."], "A"),
    ("Queimada sem controle pode:", ["destruir vegetação e o solo.", "melhorar sempre a nascente.", "não mudar nada.", "criar chuva controlada."], "A"),
])

add("O espaço urbano", [
    ("O espaço urbano é marcado por:", ["cidade, serviços e concentração de pessoas.", "somente lavoura isolada.", "somente mata fechada.", "ausência de construção."], "A"),
    ("Ilha de calor é:", ["o aumento da temperatura em áreas da cidade.", "uma ilha no oceano.", "um bioma polar.", "uma estação do ano."], "A"),
    ("Uma causa da ilha de calor é:", ["muito asfalto e pouca árvore.", "muita mata e pouco concreto.", "ausência de poluição.", "somente a latitude."], "A"),
    ("Árvore na cidade ajuda a:", ["fazer sombra e reduzir o calor.", "aumentar a ilha de calor.", "substituir a água.", "impedir a circulação."], "A"),
    ("Solo impermeável pode:", ["piorar a enchente.", "fazer a água infiltrar mais.", "proteger o rio sozinho.", "criar nascente."], "A"),
    ("Ação preservacionista urbana é:", ["tratar esgoto e proteger parque.", "jogar lixo no córrego.", "cortar todas as árvores.", "ocupar a nascente."], "A"),
])


def _espalhar():
    letras = "ABCD"
    rng = random.Random(6)
    destinos = [i % 4 for i in range(len(SIMULADO))]
    rng.shuffle(destinos)
    for item, destino in zip(SIMULADO, destinos):
        atual = letras.index(item["gab"])
        correta = item["alts"][atual]
        outras = [alt for j, alt in enumerate(item["alts"]) if j != atual]
        novas = outras[:]
        novas.insert(destino, correta)
        item["alts"] = novas
        item["gab"] = letras[destino]


_espalhar()
