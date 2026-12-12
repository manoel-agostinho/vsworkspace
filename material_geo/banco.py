# -*- coding: utf-8 -*-
"""Banco de exercícios — Geografia, 6º ano, avaliação final."""


def mc(enunciado, alts, gab, com):
    return {"tipo": "mc", "enunciado": enunciado, "alts": alts, "gab": gab, "com": com}


def ab(enunciado, gab, com):
    return {"tipo": "aberta", "enunciado": enunciado, "gab": gab, "com": com}


def topico(id_, titulo, teoria, questoes, imagem=None):
    return {
        "id": id_,
        "titulo": titulo,
        "teoria": teoria,
        "imagem": imagem,
        "blocos": [{"questoes": questoes}],
    }


ASSUNTOS = []

ASSUNTOS.append(topico(
    "biosfera",
    "1. A esfera da vida",
    [
        "A Terra pode ser estudada em quatro grandes partes que se encontram: atmosfera, hidrosfera, litosfera e biosfera. A atmosfera é o ar. A hidrosfera é a água. A litosfera é a parte sólida, com rochas e solo.",
        "A biosfera é a esfera da vida. Ela reúne plantas, animais, fungos, microrganismos e os lugares onde essa vida existe: florestas, rios, solos, oceanos e até o ar.",
        "As esferas não vivem separadas. A chuva, que é água da hidrosfera, molha o solo e alimenta as plantas. O solo, da litosfera, guarda água e nutrientes. O ar leva umidade e protege a vida.",
        "Recurso natural é o que a sociedade usa da natureza. Renovável se refaz em pouco tempo, como sol, vento, água e floresta bem cuidada. Não renovável existe em quantidade limitada e leva muito tempo para se formar, como petróleo, carvão e minérios. Mesmo o renovável pode acabar se o uso for maior do que a capacidade de reposição.",
    ],
    [
        mc("A biosfera é:", ["somente as rochas.", "o conjunto dos seres vivos e dos lugares onde a vida existe.", "somente o ar.", "somente os oceanos sem seres vivos."], "B", "Biosfera quer dizer esfera da vida."),
        mc("A atmosfera corresponde:", ["ao ar e aos gases.", "somente às montanhas.", "somente aos peixes.", "ao petróleo."], "A", "Atmosfera é a camada de ar que envolve a Terra."),
        mc("Rios, lagos, oceanos e geleiras fazem parte da:", ["litosfera.", "hidrosfera.", "indústria.", "rosa dos ventos."], "B", "Hidrosfera é a água do planeta, em vários estados e lugares."),
        mc("O solo e as rochas fazem parte da:", ["litosfera.", "atmosfera.", "biosfera, porque solo não é sólido.", "escala do mapa."], "A", "Litosfera é a parte sólida da Terra."),
        mc("A chuva mostra que as esferas se relacionam porque:", ["a água cai e ajuda a vida no solo.", "a chuva apaga a biosfera.", "o ar não participa da vida.", "as rochas não recebem água."], "A", "Hidrosfera, atmosfera, litosfera e biosfera se influenciam."),
        mc("Qual recurso é não renovável?", ["vento.", "luz do Sol.", "petróleo.", "água do ciclo, quando o uso é cuidadoso."], "C", "Petróleo levou milhões de anos para se formar e existe em quantidade limitada."),
        mc("Qual recurso é renovável?", ["carvão mineral.", "minério de ferro.", "vento.", "petróleo."], "C", "O vento se renova. A energia eólica usa esse recurso."),
        ab("Explique, com uma frase, por que a água pode faltar mesmo sendo renovável.", "A água pode faltar se for poluída ou usada mais rápido do que se renova.", "Renovável não quer dizer que o uso pode ser sem limite."),
        mc("A mineração pode causar impacto porque:", ["não mexe no solo nem na água.", "retira minério, altera a paisagem e pode poluir rios.", "cria petróleo novo.", "acaba com a necessidade de cuidar do ambiente."], "B", "Explorar recurso também transforma o lugar e pode prejudicar a vida."),
        ab("Cite duas esferas da Terra e diga o que cada uma representa.", "Exemplo: atmosfera é o ar; hidrosfera é a água. Também valem litosfera e biosfera.", "A resposta precisa nomear a esfera e o que ela abrange."),
    ],
    "esferas.png",
))

ASSUNTOS.append(topico(
    "biomas",
    "2. Os biomas",
    [
        "Bioma é uma grande área em que o clima, o solo, o relevo, a vegetação e os animais se combinam de um jeito parecido. Não é só um tipo de planta: é o conjunto da vida adaptada àquele ambiente.",
        "O clima pesa muito. Onde chove bastante e faz calor, a floresta fica densa. Onde a chuva é pouca, a vegetação é mais rala e adaptada à seca. A altitude e o tipo de solo também mudam o que consegue viver ali.",
        "Dentro de um bioma há rios, solos diferentes e áreas de transição. Mesmo assim, quando se olha de longe, o bioma tem uma paisagem característica.",
        "Relacionar clima, solo, relevo e vegetação é observar causa e efeito: a chuva, o frio, a inclinação do terreno e a fertilidade do solo ajudam a explicar a formação vegetal.",
    ],
    [
        mc("Bioma é:", ["somente uma árvore.", "uma grande área com clima, vegetação e fauna parecidos.", "somente o nome de um rio.", "um mapa sem legenda."], "B", "O bioma junta clima, solo, relevo, plantas e animais."),
        mc("O fator que mais ajuda a explicar muitos biomas é:", ["a cor do mapa.", "o clima, junto com solo e relevo.", "o nome da cidade.", "a escala gráfica."], "B", "Chuva, temperatura, solo e relevo selecionam a vegetação."),
        mc("Onde chove muito e faz calor, a vegetação tende a ser:", ["mais densa.", "sempre de cacto.", "ausente.", "igual à tundra."], "A", "Calor e umidade favorecem florestas com muitas plantas."),
        mc("Solo muito seco e chuva rara favorecem:", ["plantas adaptadas à falta de água.", "floresta sempre encharcada.", "gelo o ano inteiro em qualquer lugar.", "ausência total de adaptação."], "A", "A vegetação se adapta à água disponível."),
        mc("A altitude interfere no bioma porque:", ["muda temperatura e umidade.", "apaga o clima.", "não tem relação com a vida.", "substitui a chuva em todos os lugares."], "A", "Lugares mais altos costumam ser mais frios."),
        mc("Duas áreas podem ser do mesmo bioma se:", ["tiverem paisagem e condições ambientais parecidas.", "tiverem o mesmo nome de rua.", "estiverem no mesmo fuso e nada mais.", "não tiverem plantas."], "A", "O bioma é reconhecido pelo conjunto das condições e da vida."),
        mc("Vegetação e clima se relacionam porque:", ["o clima ajuda a definir quais plantas conseguem viver.", "a vegetação não depende de água.", "o clima só existe no mapa.", "toda planta vive igual em qualquer clima."], "A", "Essa é uma relação de causa e efeito."),
        ab("Explique, em uma frase, por que bioma não é só um tipo de árvore.", "Porque o bioma reúne clima, solo, relevo, plantas e animais adaptados ao mesmo ambiente.", "A resposta deve mostrar o conjunto, não só a vegetação."),
        mc("Uma área de transição entre dois biomas:", ["não existe.", "mistura características dos dois.", "é sempre um deserto.", "não tem seres vivos."], "B", "Os biomas não terminam com uma linha rígida na paisagem."),
        ab("Dê um exemplo de como o solo ou o relevo pode mudar a vegetação.", "Exemplo: em encosta íngreme o solo pode ser raso e a vegetação, menor. Solo encharcado favorece plantas de área úmida.", "Vale qualquer exemplo coerente de causa e efeito."),
    ],
))

ASSUNTOS.append(topico(
    "biomas_mundo",
    "3. Os principais biomas terrestres",
    [
        "No mundo, alguns biomas se repetem em continentes diferentes quando o clima é parecido. A floresta equatorial é quente, úmida, densa e muito rica em espécies. A floresta temperada perde folhas no frio. A taiga, ou floresta boreal, tem pinheiros e invernos longos. A tundra tem musgos e líquens e quase não tem árvores.",
        "A savana tem gramíneas e árvores espalhadas, com estação seca e estação chuvosa. A pradaria, ou campo, é coberta sobretudo por gramíneas. O deserto é muito seco, e as plantas, como os cactos, guardam água. A vegetação mediterrânea aguenta verão seco.",
        "No Brasil, o IBGE reconhece seis biomas: Amazônia, Cerrado, Caatinga, Mata Atlântica, Pantanal e Pampa. A Amazônia é a maior floresta e tem clima equatorial. O Cerrado é a savana brasileira, com árvores de tronco torto. A Caatinga tem clima semiárido. A Mata Atlântica acompanha grande parte do litoral e foi muito desmatada. O Pantanal alaga em parte do ano. O Pampa tem campos no Sul.",
        "O clima do Brasil não é um só. Há clima equatorial, tropical, tropical de altitude, semiárido e subtropical. Por isso os biomas brasileiros são diferentes entre si.",
    ],
    [
        mc("A floresta equatorial é:", ["fria e sem chuva.", "quente, úmida e com muitas espécies.", "coberta só de musgo.", "igual ao deserto."], "B", "Calor e chuva abundante favorecem floresta densa."),
        mc("A tundra tem, principalmente:", ["árvores de 60 metros.", "musgos e líquens.", "cactos.", "palmeiras de praia."], "B", "O frio intenso impede floresta alta."),
        mc("A taiga também é chamada de:", ["floresta boreal.", "caatinga.", "pantanal.", "mangue."], "A", "Taiga é a floresta de coníferas das áreas frias."),
        mc("No deserto, muitas plantas:", ["têm folhas enormes que perdem muita água.", "guardam água e reduzem a perda, como o cacto.", "vivem só dentro do gelo.", "não precisam de adaptação."], "B", "A adaptação responde à falta de água."),
        mc("A savana apresenta:", ["gramíneas e árvores espalhadas.", "somente gelo.", "floresta sem estação seca.", "ausência de animais."], "A", "A savana alterna período seco e chuvoso."),
        mc("O bioma brasileiro de clima semiárido, com plantas adaptadas à seca, é a:", ["Amazônia.", "Caatinga.", "Mata Atlântica.", "Pampa."], "B", "A Caatinga tem pouca chuva e rios que podem secar."),
        mc("O Cerrado é conhecido como:", ["a savana brasileira.", "a tundra do Sul.", "o deserto do litoral.", "a floresta de pinheiros do Canadá."], "A", "O Cerrado tem estação seca, gramíneas e árvores tortas."),
        mc("O Pantanal se destaca porque:", ["parte da área alaga em certos meses.", "não tem água em nenhum mês.", "fica só no deserto.", "não tem relação com os rios."], "A", "A cheia faz parte do funcionamento do Pantanal."),
        ab("Cite os seis biomas brasileiros.", "Amazônia, Cerrado, Caatinga, Mata Atlântica, Pantanal e Pampa.", "Os seis nomes precisam aparecer."),
        ab("Por que o Brasil tem biomas tão diferentes?", "Porque o país é grande e tem climas, solos e relevos diferentes.", "A diferença de clima e ambiente explica a diferença de bioma."),
    ],
))

ASSUNTOS.append(topico(
    "preservacao",
    "4. Estratégias de preservação dos biomas",
    [
        "Preservar um bioma é manter a água, o solo, as plantas e os animais funcionando juntos. Desmatamento, queimada, mineração sem cuidado, poluição e ocupação desordenada reduzem a biodiversidade.",
        "Unidade de conservação é uma área protegida por lei. Na proteção integral, o objetivo é preservar, com uso bem restrito, como em reserva biológica. No uso sustentável, a comunidade pode usar recursos com regras, como em reserva extrativista. Parque nacional também protege a natureza e pode receber visita orientada.",
        "Outras estratégias são reflorestar, criar corredores entre áreas verdes, proteger nascentes, combater o desmatamento ilegal e praticar consumo responsável. Povos e comunidades que vivem no bioma também cuidam dele quando seus direitos são respeitados.",
        "Sustentabilidade é usar hoje sem impedir a vida de quem virá depois. A solução precisa respeitar a natureza e as pessoas. Cuidar do bioma não é só tarefa de uma pessoa: escola, comunidade, empresa e governo têm papel nisso.",
    ],
    [
        mc("Desmatar um bioma pode:", ["aumentar sempre a biodiversidade.", "destruir habitat e reduzir espécies.", "criar chuva na hora.", "não mudar nada."], "B", "Sem vegetação, muitos seres vivos perdem casa e alimento."),
        mc("Unidade de conservação é:", ["uma área protegida por lei.", "qualquer estacionamento.", "um tipo de minério.", "uma projeção de mapa."], "A", "A proteção legal ajuda a manter o bioma."),
        mc("Na proteção integral, o uso direto dos recursos é:", ["livre e sem regra.", "muito restrito, porque o foco é preservar.", "obrigatório todos os dias.", "igual ao de uma fábrica."], "B", "Proteção integral evita a exploração direta."),
        mc("Reserva extrativista é exemplo de:", ["uso sustentável.", "área sem nenhuma regra.", "deserto artificial.", "fuso horário."], "A", "A comunidade usa recursos com limite e cuidado."),
        mc("Reflorestar significa:", ["plantar vegetação onde ela foi perdida.", "cortar todas as árvores.", "secar um rio.", "jogar lixo na nascente."], "A", "O reflorestamento ajuda a recuperar a paisagem."),
        mc("Corredor ecológico serve para:", ["ligar áreas verdes e permitir o deslocamento dos animais.", "separar para sempre cada pedaço de mata.", "aumentar o asfalto.", "substituir a água."], "A", "Animais e plantas precisam de áreas conectadas."),
        mc("Uma atitude sustentável é:", ["usar o recurso e permitir que ele se mantenha.", "esgotar o recurso sem pensar no depois.", "poluir a nascente.", "ignorar a comunidade local."], "A", "Sustentabilidade junta cuidado ambiental e vida das pessoas."),
        ab("Cite duas estratégias para preservar um bioma.", "Exemplo: criar unidade de conservação e reflorestar. Também valem proteger nascentes e combater desmatamento.", "A resposta precisa de duas ações coerentes."),
        mc("Respeitar o território de um povo originário ajuda a preservação porque:", ["muitas comunidades conhecem e cuidam da floresta.", "o território não tem relação com o bioma.", "a floresta só existe sem pessoas.", "o mapa substitui a natureza."], "A", "Modos de vida tradicionais podem manter a biodiversidade."),
        ab("Por que preservar o bioma também é uma questão social?", "Porque pessoas dependem da água, do solo e da floresta para viver, e a destruição atinge essas comunidades.", "A resposta deve ligar natureza e vida humana."),
    ],
))

ASSUNTOS.append(topico(
    "espaco",
    "5. Espaço natural e espaço geográfico",
    [
        "Espaço natural é a parte da superfície em que predominam elementos da natureza, com pouca transformação humana: uma mata fechada, um rio sem obra, uma serra pouco ocupada. Quase não existe lugar totalmente intocado, mas a ideia ajuda a comparar.",
        "Espaço geográfico é o espaço produzido e organizado pela sociedade. Nele entram a natureza e o trabalho humano: casas, roças, estradas, cidades, energia e as relações entre as pessoas.",
        "A sociedade transforma o espaço para morar, produzir alimento, circular e trabalhar. Essa transformação pode trazer conforto e também problemas, como poluição e perda de mata.",
        "Estudar o espaço geográfico é perguntar quem transformou o lugar, com qual trabalho, em que tempo e com qual resultado para a natureza e para as pessoas.",
    ],
    [
        mc("Espaço natural é aquele em que:", ["predominam elementos da natureza, com pouca transformação.", "só existem fábricas.", "não há solo nem água.", "o mapa substitui a paisagem."], "A", "A marca principal é a pouca alteração humana."),
        mc("Espaço geográfico é:", ["somente o espaço sem pessoas.", "o espaço produzido e organizado pela sociedade.", "somente o céu.", "um ponto cardeal."], "B", "Ele junta natureza e ação humana."),
        mc("Uma cidade com ruas, casas e comércio é exemplo de:", ["espaço geográfico transformado.", "espaço sem trabalho humano.", "bioma sem sociedade.", "latitude."], "A", "A cidade é produzida pelo trabalho e pela organização social."),
        mc("O trabalho humano:", ["não modifica o espaço.", "transforma o espaço para atender necessidades.", "apaga todos os rios automaticamente.", "existe só no mapa."], "B", "Moradia, alimento, estrada e indústria mudam a paisagem."),
        mc("Comparar espaço natural e espaço geográfico ajuda a:", ["ver o que a sociedade modificou.", "decorar só a escala.", "ignorar a natureza.", "trocar norte por sul."], "A", "A comparação mostra a transformação."),
        mc("Uma mata com poucas trilhas e sem construção está mais próxima de:", ["espaço natural.", "centro industrial.", "aeroporto.", "bairro vertical."], "A", "A natureza ainda predomina na paisagem."),
        mc("O espaço geográfico inclui:", ["natureza e sociedade.", "somente prédios, sem natureza.", "somente animais, sem pessoas.", "somente a legenda do mapa."], "A", "Não dá para separar de vez natureza e sociedade no espaço vivido."),
        ab("Dê um exemplo de transformação do espaço natural em espaço geográfico.", "Exemplo: uma mata dá lugar a um bairro, uma estrada ou uma área de plantio.", "O exemplo precisa mostrar trabalho humano modificando o lugar."),
        mc("Transformar o espaço sempre melhora a vida de todos?", ["Sim, sem nenhum problema.", "Não. Pode trazer benefícios e também impactos.", "Sim, porque a natureza não muda.", "Não, porque nenhuma obra serve para nada."], "B", "A análise precisa ver vantagens e problemas."),
        ab("O que uma pessoa pode observar para saber se um espaço foi muito transformado?", "Casas, ruas, plantações, indústrias, desmatamento e outras marcas do trabalho humano.", "A resposta deve apontar marcas da ação humana."),
    ],
))

ASSUNTOS.append(topico(
    "paisagens",
    "6. As paisagens",
    [
        "Paisagem é o que conseguimos perceber em um lugar: formas, cores, sons, cheiros, construções, rios, plantações e o movimento das pessoas. Ela pode ser observada, desenhada, fotografada e comparada.",
        "Paisagem natural é aquela em que os elementos da natureza predominam. Paisagem cultural, ou humanizada, mostra muita marca do trabalho humano, como cidade, porto, lavoura e rodovia. Muitas paisagens misturam as duas coisas.",
        "A paisagem muda com o tempo. Uma área de mata pode virar pasto. Um bairro de casas baixas pode ganhar prédios. Fotos antigas e novas ajudam a comparar essas mudanças no lugar onde vivemos.",
        "Sociedades diferentes transformam a paisagem de modos diferentes. Povos originários também modificam o espaço, com roças, caminhos e aldeias, mas muitas vezes mantêm a floresta em pé. A agropecuária e a indústria mudam o solo, a água, o ar e o jeito de ocupar o território.",
    ],
    [
        mc("Paisagem é:", ["somente o que é bonito.", "o que se pode perceber em um lugar.", "somente o mapa.", "somente o clima."], "B", "A paisagem é percebida pelos sentidos e pode ser registrada."),
        mc("Uma paisagem cultural mostra:", ["muita marca do trabalho humano.", "nenhuma ação humana.", "somente estrelas.", "somente a escala."], "A", "Cidade, lavoura e estrada são marcas humanas."),
        mc("Uma serra com mata predominante é mais próxima de:", ["paisagem natural.", "paisagem só industrial.", "paisagem sem relevo.", "paisagem sem seres vivos."], "A", "A natureza predomina no que se vê."),
        mc("A paisagem pode mudar porque:", ["o tempo e o trabalho humano transformam o lugar.", "ela é sempre igual.", "o mapa impede mudanças.", "a natureza não participa."], "A", "Comparar épocas mostra a mudança."),
        mc("Uma lavoura é paisagem:", ["só natural, porque tem planta.", "cultural, porque foi organizada pelo trabalho humano.", "sem relação com o solo.", "igual à tundra."], "B", "A plantação é resultado de trabalho."),
        mc("Povos originários:", ["nunca modificaram a paisagem.", "também produzem o espaço, com aldeias, caminhos e roças.", "não vivem em território.", "só existem no mapa antigo."], "B", "Toda sociedade se relaciona com a natureza e deixa marcas."),
        mc("A industrialização costuma:", ["criar fábricas, energia, estradas e novos bairros.", "deixar a paisagem sem nenhuma obra.", "acabar com todas as cidades.", "substituir o relevo por um desenho."], "A", "A indústria transforma o uso do espaço."),
        ab("Compare uma paisagem de hoje do seu bairro com uma paisagem antiga. O que pode ter mudado?", "Exemplo: surgiram prédios, ruas asfaltadas ou menos árvores. A resposta pode citar outras mudanças visíveis.", "O importante é comparar dois tempos."),
        mc("A agropecuária modifica a paisagem quando:", ["abre áreas de cultivo e pastagem.", "não mexe no solo.", "existe só dentro de apartamento.", "não usa água."], "A", "Plantar e criar animais muda a cobertura do terreno."),
        ab("Por que uma paisagem rural pode ser cultural mesmo tendo plantas?", "Porque a roça, o pasto, a cerca e a estrada foram organizados pelo trabalho humano.", "Planta sozinha não torna a paisagem natural."),
    ],
))

ASSUNTOS.append(topico(
    "lugar",
    "7. O lugar",
    [
        "Na Geografia, lugar não é só um ponto no mapa. Lugar é o espaço vivido: onde a pessoa mora, estuda, brinca, trabalha e cria vínculos.",
        "O lugar tem identidade. A rua, a escola, a praça, o rio e as festas fazem parte da memória de quem vive ali. Por isso duas pessoas podem falar do mesmo bairro de jeitos diferentes.",
        "O lugar também muda. Uma praça pode ganhar árvores ou perder espaço para o trânsito. Estudar o lugar é observar essas mudanças e pensar no uso que as pessoas fazem dele.",
        "Cuidar do lugar é uma forma de cidadania: manter a praça limpa, respeitar o rio, ouvir os moradores e entender que o espaço de vivência pertence à comunidade.",
    ],
    [
        mc("Na Geografia, lugar é:", ["somente uma coordenada.", "o espaço vivido, com vínculos e identidade.", "somente um país distante.", "somente a escala do mapa."], "B", "O lugar é o espaço da experiência e do pertencimento."),
        mc("O lugar tem identidade porque:", ["as pessoas criam memória e relação com ele.", "não muda nunca.", "não tem nome.", "existe só no desenho."], "A", "Vivência e memória dão sentido ao lugar."),
        mc("A escola pode ser um lugar porque:", ["é espaço de convivência e rotina.", "não é frequentada por ninguém.", "é só uma coordenada sem uso.", "não faz parte do bairro."], "A", "O uso cotidiano transforma o espaço em lugar."),
        mc("Duas pessoas podem sentir o mesmo bairro de modos diferentes porque:", ["cada uma tem vivências diferentes.", "o bairro não existe.", "lugar e mapa são a mesma coisa.", "identidade não importa."], "A", "O lugar depende também de quem vive nele."),
        mc("Estudar o lugar de vivência ajuda a:", ["perceber mudanças e usos do espaço próximo.", "ignorar o bairro.", "trocar o norte.", "apagar a memória."], "A", "O estudo começa pelo espaço conhecido."),
        mc("Uma praça usada para festa, descanso e encontro é:", ["um lugar de convivência.", "somente um número.", "um bioma polar.", "uma projeção."], "A", "O uso das pessoas dá sentido ao espaço."),
        mc("Quando a praça perde árvores e vira estacionamento, muda:", ["o uso e a paisagem do lugar.", "somente a latitude.", "somente o nome do planeta.", "nada para os moradores."], "A", "A mudança do espaço altera a vida de quem usa o lugar."),
        ab("Diga o que faz de um lugar da sua vida um lugar, e não só um ponto no mapa.", "Exemplo: a escola é lugar porque ali estudo, encontro amigos e tenho lembranças.", "A resposta deve falar de vivência, vínculo ou identidade."),
        mc("Cuidar do lugar significa:", ["respeitar o espaço usado pela comunidade.", "sujar o rio porque é perto.", "ignorar os moradores.", "achar que o bairro não importa."], "A", "O cuidado com o lugar é também cuidado com as pessoas."),
        ab("Cite uma mudança que pode acontecer em um lugar ao longo do tempo.", "Exemplo: uma rua de terra pode ser asfaltada, ou uma área de mata pode virar casas.", "A resposta deve mostrar mudança no tempo."),
    ],
))

ASSUNTOS.append(topico(
    "orientacao",
    "8. Orientação e localização geográfica",
    [
        "Orientar-se é saber para onde ir. O ponto de referência mais antigo é o nascente: o Sol nasce no Leste. O poente, onde o Sol se põe, é o Oeste.",
        "Os pontos cardeais são Norte, Sul, Leste e Oeste. Os colaterais ficam entre eles: Nordeste, Noroeste, Sudeste e Sudoeste. A rosa dos ventos mostra essas direções no mapa e no dia a dia.",
        "Se a pessoa fica de frente para o nascente, o Norte fica à esquerda, o Sul à direita e o Oeste atrás. Essa noção de lateralidade ajuda a se localizar sem aparelho.",
        "À noite, a Estrela Polar indica o Norte no hemisfério Norte. No hemisfério Sul, o Cruzeiro do Sul ajuda a achar o Sul. Bússola, Sol e pontos de referência do bairro também orientam. Todo instrumento tem limite: a bússola pode falhar perto de metal, e o céu nublado esconde o Sol.",
    ],
    [
        mc("O Sol nasce no:", ["Oeste.", "Leste.", "Sul, sempre.", "Norte, sempre."], "B", "O nascente é a referência do Leste."),
        mc("O poente indica o:", ["Leste.", "Oeste.", "Norte.", "Sudeste."], "B", "O Sol se põe no Oeste."),
        mc("Os pontos cardeais são:", ["Norte, Sul, Leste e Oeste.", "somente Nordeste e Sudoeste.", "latitude e longitude.", "manhã e tarde."], "A", "São as quatro direções principais."),
        mc("Nordeste é um ponto:", ["cardeal.", "colateral.", "de longitude apenas.", "de escala."], "B", "Fica entre Norte e Leste."),
        mc("De frente para o nascente, o Norte fica:", ["à direita.", "à esquerda.", "atrás.", "embaixo do mapa, obrigatoriamente."], "B", "Essa é a lateralidade a partir do Leste."),
        mc("A rosa dos ventos serve para:", ["mostrar as direções.", "medir a chuva.", "contar a população.", "substituir o relevo."], "A", "Ela orienta a leitura do mapa e do espaço."),
        mc("A bússola indica:", ["a direção, com uma agulha.", "a quantidade de chuva.", "o preço da terra.", "a população da cidade."], "A", "É um instrumento de orientação. Perto de metal, pode errar."),
        ab("Explique como usar o nascente para achar o Oeste.", "Fico de frente para onde o Sol nasce. O Oeste fica atrás de mim.", "A resposta deve usar o nascente como referência."),
        mc("No hemisfério Sul, o Cruzeiro do Sul ajuda a encontrar:", ["o Sul.", "somente o Leste.", "a escala.", "o fuso de Londres."], "A", "Essa constelação é referência para o Sul."),
        ab("Cite um limite de um instrumento de orientação.", "Exemplo: a bússola pode falhar perto de metal; o Sol não aparece em dia muito nublado; o GPS precisa de sinal e bateria.", "A resposta deve mostrar que o instrumento não resolve tudo sozinho."),
    ],
    "rosa.png",
))

ASSUNTOS.append(topico(
    "representacoes",
    "9. Representações do espaço geográfico",
    [
        "O espaço pode ser representado de vários jeitos: croqui, planta, mapa, carta, globo, maquete, fotografia aérea, imagem de satélite, bloco-diagrama e perfil. Cada representação mostra algumas coisas e esconde outras.",
        "O mapa é uma representação plana, reduzida e com símbolos. Para ser lido, precisa de título, legenda, escala, orientação e fonte. O título diz o que o mapa mostra. A legenda explica cores e símbolos. A fonte diz de onde veio a informação.",
        "A escala mostra a relação entre o mapa e a realidade. Na escala numérica, 1:100.000 quer dizer que 1 cm no mapa vale 100.000 cm no terreno, isto é, 1 km. A escala gráfica é uma barrinha desenhada: cada pedaço já informa a distância real.",
        "O bloco-diagrama mostra o terreno em três dimensões, como um bloco cortado. O perfil topográfico mostra o relevo de lado, como se o terreno fosse cortado em uma linha. A maquete também é tridimensional. Essas formas ajudam a ver morro, vale, rio e vegetação.",
    ],
    [
        mc("O globo representa a Terra:", ["como uma esfera.", "somente como uma rua.", "sem continentes.", "como um único ponto."], "A", "O globo mantém a forma esférica."),
        mc("A legenda do mapa:", ["explica símbolos e cores.", "substitui o título.", "apaga a escala.", "mostra só a hora."], "A", "Sem legenda, muitos sinais do mapa não podem ser lidos."),
        mc("O título do mapa diz:", ["o assunto representado.", "somente o nome do autor da prova.", "a hora do recreio.", "a temperatura do dia, sempre."], "A", "O título orienta a leitura."),
        mc("Na escala 1:100.000, 1 cm no mapa corresponde a:", ["1 metro.", "1 quilômetro.", "100 quilômetros.", "100.000 quilômetros."], "B", "100.000 cm = 1.000 m = 1 km."),
        mc("A escala gráfica:", ["é uma barrinha que mostra a distância real.", "é só uma frase sem medida.", "substitui o Norte.", "não serve para medir."], "A", "Com a régua, a barrinha permite medir a distância."),
        mc("Croqui é:", ["um desenho simples do lugar, sem tanto rigor de medida.", "um satélite.", "um tipo de bioma.", "uma estação do ano."], "A", "O croqui ajuda a registrar o espaço de forma rápida."),
        mc("A maquete é uma representação:", ["tridimensional.", "somente escrita.", "sem forma.", "igual à latitude."], "A", "Ela mostra o espaço em volume."),
        mc("O perfil topográfico mostra:", ["o relevo visto de lado.", "somente a população.", "somente o fuso.", "a cor da bandeira."], "A", "É um corte do terreno ao longo de uma linha."),
        ab("Cite três elementos que um mapa precisa ter para ser lido.", "Título, legenda e escala. Também valem orientação e fonte.", "A resposta precisa de três elementos."),
        ab("Para que serve um bloco-diagrama?", "Para mostrar o terreno em três dimensões e, muitas vezes, um corte com a estrutura da paisagem.", "A resposta deve falar de volume ou de corte do terreno."),
    ],
    "perfil.png",
))

ASSUNTOS.append(topico(
    "projecoes",
    "10. As projeções cartográficas",
    [
        "A Terra é aproximadamente esférica. Para desenhá-la em uma folha, usa-se uma projeção. Toda projeção deforma alguma coisa, porque não dá para abrir uma esfera no plano sem alterar forma, área ou distância.",
        "Na projeção cilíndrica, o globo é projetado em um cilindro. As áreas perto do Equador ficam mais fiéis. Perto dos polos, a deformação aumenta. Mercator é cilíndrica, preserva ângulos e foi muito usada na navegação, mas aumenta demais as terras próximas aos polos. Peters busca representar melhor as áreas.",
        "Na projeção cônica, o globo é projetado em um cone. Ela é mais usada para latitudes médias, como partes da Europa e dos Estados Unidos. Os paralelos aparecem como arcos.",
        "Na projeção plana, ou azimutal, o globo é projetado em um plano. É comum nos mapas dos polos. O centro fica mais fiel, e a deformação cresce para as bordas. Escolher a projeção depende do uso do mapa.",
    ],
    [
        mc("Projeção cartográfica é:", ["o jeito de passar a superfície curva da Terra para o plano.", "a medida da chuva.", "o nome de um bioma.", "a hora do dia."], "A", "O mapa plano depende de uma projeção."),
        mc("Toda projeção:", ["mantém forma, área e distância perfeitas.", "deforma alguma coisa.", "apaga os continentes.", "serve só para o bairro."], "B", "A esfera não cabe no plano sem alteração."),
        mc("A projeção cilíndrica usa:", ["um cilindro.", "somente um ponto no polo.", "um triângulo de vegetação.", "uma régua sem mapa."], "A", "O cilindro envolve o globo."),
        mc("Na projeção cilíndrica, a deformação costuma aumentar:", ["perto do Equador.", "perto dos polos.", "somente no centro da sala.", "quando o mapa tem legenda."], "B", "Quanto mais longe da área de contato, maior a deformação."),
        mc("A projeção de Mercator:", ["preserva ângulos e aumenta áreas perto dos polos.", "não deforma nada.", "é um tipo de bioma.", "mostra só o hemisfério sem distorção."], "A", "Ela foi útil à navegação, mas exagera áreas polares."),
        mc("A projeção cônica é mais adequada para:", ["latitudes médias.", "somente o polo, sempre.", "o fundo do oceano sem mapa.", "medir a hora."], "A", "O cone representa melhor faixas intermediárias."),
        mc("A projeção plana, ou azimutal, é comum em mapas:", ["dos polos.", "somente de uma rua sem direção.", "de um único prédio sem escala.", "que não representam a Terra."], "A", "O plano toca o globo em um ponto, muitas vezes no polo."),
        ab("Por que nenhum mapa-múndi é perfeito?", "Porque a Terra é curva e o mapa é plano. Ao passar de um para o outro, alguma medida se deforma.", "A resposta deve ligar forma da Terra e deformação."),
        mc("A projeção de Peters é lembrada porque:", ["busca mostrar as áreas de modo mais proporcional.", "não representa países do Sul.", "é uma bússola.", "mede só a altitude."], "A", "Ela foi proposta para corrigir o exagero de algumas áreas."),
        ab("Cite as três projeções principais quanto à superfície usada.", "Cilíndrica, cônica e plana ou azimutal.", "Os três nomes precisam aparecer."),
    ],
    "projecoes.png",
))

ASSUNTOS.append(topico(
    "tecnologias",
    "11. As tecnologias na Cartografia",
    [
        "A Cartografia mudou com a tecnologia. Antes, medir e desenhar o território dependia de viagem, bússola, sextante e muito tempo. Hoje, satélites, fotografias aéreas, GPS, computadores e drones produzem mapas com mais rapidez.",
        "O GPS, sistema de posicionamento global, usa satélites para informar latitude, longitude e, muitas vezes, altitude. Celular e carro usam esse sistema. Ele ajuda a localizar, mas precisa de sinal, energia e aparelho.",
        "O sensoriamento remoto obtém informação sem contato direto, por satélite ou avião. A imagem mostra desmatamento, crescimento da cidade, cheia de rio e uso do solo. O SIG, sistema de informação geográfica, junta mapas e dados em camadas no computador.",
        "A tecnologia não substitui a leitura do mapa. Continua sendo preciso saber escala, legenda, orientação e o que a imagem não mostra. Também há limite: nuvem cobre a imagem, o sinal falha em túnel e nem todo mundo tem acesso ao aparelho.",
    ],
    [
        mc("O GPS serve para:", ["informar a localização por meio de satélites.", "medir só a chuva do bairro.", "substituir todos os mapas antigos sem limite.", "criar biomas."], "A", "GPS quer dizer sistema de posicionamento global."),
        mc("Sensoriamento remoto é:", ["obter informação de um lugar sem contato direto, como por satélite.", "tocar o solo para saber a hora.", "desenhar só com lápis.", "andar sem olhar o caminho."], "A", "A imagem vem de longe, por sensor."),
        mc("Uma imagem de satélite pode mostrar:", ["desmatamento e crescimento da cidade.", "somente o cheiro da mata.", "somente o nome dos moradores.", "a nota da prova."], "A", "A imagem registra mudanças da superfície."),
        mc("O SIG junta:", ["mapas e dados em camadas no computador.", "somente papel e cola.", "somente pontos cardeais sem informação.", "somente fotos sem localização."], "A", "Sistema de informação geográfica organiza dados no espaço."),
        mc("Um limite do GPS é:", ["falhar sem sinal ou sem bateria.", "funcionar melhor dentro de túnel fechado, sempre.", "não usar satélite.", "substituir a latitude."], "A", "O aparelho depende de sinal e energia."),
        mc("O drone pode ajudar a Cartografia porque:", ["registra imagens de áreas pequenas com detalhe.", "substitui o Norte.", "apaga a escala.", "mede só a temperatura do corpo."], "A", "É mais uma forma de obter imagem do espaço."),
        mc("Mesmo com tecnologia, ainda é preciso:", ["saber ler escala, legenda e orientação.", "ignorar o mapa.", "decorar só o nome do aplicativo.", "não comparar a imagem com o terreno."], "A", "A ferramenta não lê o mapa sozinha pela pessoa."),
        ab("Cite duas tecnologias usadas hoje para representar ou localizar o espaço.", "Exemplo: GPS e imagem de satélite. Também valem drone, SIG e fotografia aérea.", "A resposta precisa de duas tecnologias."),
        mc("A fotografia aérea é tirada:", ["de cima, por avião ou outro meio elevado.", "somente de dentro de casa, no chão.", "sem mostrar o terreno.", "apenas à noite, sem imagem."], "A", "A vista de cima ajuda a ler o espaço."),
        ab("Por que a tecnologia não acaba com a necessidade de estudar Cartografia?", "Porque ainda é preciso interpretar o mapa, a escala, a legenda e os limites do aparelho.", "Usar o aplicativo não substitui a leitura geográfica."),
    ],
))

ASSUNTOS.append(topico(
    "movimentos",
    "12. Os movimentos realizados pela Terra",
    [
        "A Terra não está parada. Ela realiza vários movimentos, e dois deles explicam grande parte do que vemos no céu e no calendário: a rotação e a translação.",
        "Rotação é o giro da Terra em torno do próprio eixo. Dura cerca de 24 horas. Translação é a volta da Terra ao redor do Sol. Dura cerca de 365 dias e 6 horas.",
        "Esses movimentos se relacionam com a luz, o calor, o dia, a noite, o ano e as estações. A atmosfera também responde ao aquecimento desigual da superfície: o ar se movimenta e participa do tempo atmosférico.",
        "Tempo é o estado da atmosfera em um momento: chuva, vento, calor de hoje. Clima é o padrão que se repete ao longo dos anos. Os movimentos da Terra ajudam a organizar esses ritmos.",
    ],
    [
        mc("Rotação é o movimento em que a Terra:", ["gira em torno do próprio eixo.", "dá a volta no Sol.", "para durante a noite.", "muda de órbita todo mês."], "A", "A rotação é o giro sobre o eixo."),
        mc("Translação é o movimento em que a Terra:", ["gira em torno do Sol.", "gira só em torno de si.", "fica parada no espaço.", "troca de galáxia todo dia."], "A", "A translação é a volta ao redor do Sol."),
        mc("A rotação dura cerca de:", ["24 horas.", "365 dias.", "12 anos.", "1 hora."], "A", "Esse giro organiza o dia."),
        mc("A translação dura cerca de:", ["24 horas.", "365 dias e 6 horas.", "30 dias.", "12 horas."], "B", "Esse período corresponde ao ano."),
        mc("Os movimentos da Terra ajudam a explicar:", ["dia, noite, ano e estações.", "somente o nome das ruas.", "somente a legenda do mapa.", "a formação do petróleo em um dia."], "A", "Eles organizam ritmos da vida no planeta."),
        mc("Tempo atmosférico é:", ["o estado da atmosfera em um momento.", "a média de muitos anos, apenas.", "o nome de um bioma.", "a escala do mapa."], "A", "Tempo é o agora: chuva, vento, calor."),
        mc("Clima é:", ["o padrão do tempo ao longo dos anos.", "somente a chuva de hoje.", "somente a sombra de agora.", "um ponto cardeal."], "A", "Clima é o padrão, não o instante."),
        ab("Diferencie rotação e translação em uma frase cada.", "Rotação é o giro da Terra em torno do próprio eixo. Translação é a volta da Terra ao redor do Sol.", "As duas definições precisam aparecer."),
        mc("O aquecimento desigual da superfície influencia:", ["a circulação do ar e o tempo atmosférico.", "somente a cor do mapa.", "somente o nome dos biomas.", "a parada completa da atmosfera."], "A", "O ar se movimenta porque o calor não é igual em todos os lugares."),
        ab("Por que é importante conhecer os movimentos da Terra?", "Porque eles explicam o dia, a noite, o ano, as estações e ritmos que influenciam a vida.", "A resposta deve ligar movimento e consequência."),
    ],
    "movimentos.png",
))

ASSUNTOS.append(topico(
    "translacao",
    "13. O movimento de translação",
    [
        "Na translação, a Terra percorre uma órbita ao redor do Sol. Essa volta dura cerca de 365 dias e 6 horas. Por isso o ano comum tem 365 dias.",
        "As 6 horas que sobram a cada ano se acumulam. A cada quatro anos, elas formam quase um dia a mais. Esse dia entra no ano bissexto, que tem 366 dias e o 29 de fevereiro.",
        "O eixo da Terra é inclinado, cerca de 23,5 graus. Durante a translação, essa inclinação faz cada hemisfério receber mais ou menos luz e calor ao longo do ano.",
        "A translação, sozinha, não explica as estações. O que produz as estações é a translação combinada com a inclinação do eixo. A distância até o Sol não é a causa principal das estações.",
    ],
    [
        mc("A translação é a volta da Terra:", ["ao redor do Sol.", "em torno do próprio eixo.", "ao redor da Lua, apenas.", "em torno de uma cidade."], "A", "É o movimento orbital."),
        mc("A translação dura cerca de:", ["365 dias e 6 horas.", "24 horas.", "12 horas.", "7 dias."], "A", "Esse é o tempo do ano."),
        mc("O ano bissexto existe porque:", ["sobram cerca de 6 horas a cada volta.", "a Terra para no inverno.", "o Sol se apaga.", "a rotação dura um ano."], "A", "As horas acumuladas formam um dia a mais."),
        mc("O ano bissexto tem:", ["366 dias.", "365 dias.", "360 dias.", "300 dias."], "A", "Entra o dia 29 de fevereiro."),
        mc("O eixo da Terra é:", ["inclinado.", "sempre reto em relação à órbita.", "inexistente.", "igual à linha do Equador no desenho do mapa, sem inclinação."], "A", "A inclinação é essencial para as estações."),
        mc("A causa principal das estações é:", ["a translação com o eixo inclinado.", "somente a distância até o Sol.", "somente a rotação.", "a escala do mapa."], "A", "A inclinação muda a incidência de luz em cada hemisfério."),
        mc("Durante a translação, os hemisférios:", ["recebem luz e calor de modo diferente ao longo do ano.", "recebem sempre a mesma luz, no mesmo dia.", "ficam sem Sol.", "trocam de lugar no mapa."], "A", "Ora um hemisfério fica mais voltado para o Sol, ora o outro."),
        ab("Por que existe o dia 29 de fevereiro?", "Porque as cerca de 6 horas que sobram a cada ano se acumulam e, a cada quatro anos, formam um dia a mais.", "A resposta deve ligar as horas extras ao ano bissexto."),
        mc("Se o eixo não fosse inclinado:", ["as estações seriam muito diferentes ou quase não existiriam como as conhecemos.", "a Terra deixaria de girar.", "o ano teria 24 horas.", "não haveria órbita."], "A", "Sem inclinação, a luz mudaria pouco ao longo do ano."),
        ab("A distância da Terra ao Sol é a causa principal das estações? Explique.", "Não. A causa principal é a inclinação do eixo combinada com a translação.", "A resposta deve negar a distância como causa principal e dar o motivo certo."),
    ],
))

ASSUNTOS.append(topico(
    "estacoes",
    "14. As estações do ano",
    [
        "As estações do ano são verão, outono, inverno e primavera. Elas acontecem porque, durante a translação, o eixo inclinado faz a luz do Sol chegar de modos diferentes.",
        "No hemisfério Sul, o verão começa por volta de 21 de dezembro. O outono começa por volta de 20 de março. O inverno começa por volta de 21 de junho. A primavera começa por volta de 22 ou 23 de setembro. No hemisfério Norte, as estações são opostas.",
        "Solstício é o momento em que um hemisfério fica mais inclinado para o Sol. No solstício de verão, o dia é o mais longo. No solstício de inverno, a noite é a mais longa. Equinócio é o momento em que dia e noite têm duração parecida. Acontece no início do outono e da primavera.",
        "A incidência solar também muda com a superfície. Área escura, como asfalto, absorve mais calor. Área clara ou com vegetação reflete mais luz ou perde calor de outro modo. Por isso a estação não é sentida igual em todo lugar.",
    ],
    [
        mc("As estações do ano resultam:", ["da translação com o eixo inclinado.", "somente da rotação.", "somente da escala.", "da troca de nome dos meses."], "A", "A inclinação muda a luz recebida ao longo da volta."),
        mc("No Brasil, o verão começa por volta de:", ["21 de junho.", "21 de dezembro.", "21 de março.", "21 de setembro."], "B", "O Brasil está no hemisfério Sul."),
        mc("Quando é verão no hemisfério Sul, no hemisfério Norte é:", ["verão também.", "inverno.", "sempre primavera.", "sempre outono."], "B", "As estações são opostas nos dois hemisférios."),
        mc("No solstício de verão:", ["o dia é o mais longo do ano.", "a noite é a mais longa.", "dia e noite são sempre iguais em todo o planeta.", "não há Sol."], "A", "O hemisfério está mais voltado para o Sol."),
        mc("No equinócio:", ["dia e noite têm duração parecida.", "é sempre meia-noite.", "o Sol não aparece.", "só existe inverno."], "A", "Equinócio marca o início do outono e da primavera."),
        mc("O inverno no hemisfério Sul começa por volta de:", ["21 de junho.", "21 de dezembro.", "1 de janeiro.", "21 de setembro."], "A", "Junho marca o início do inverno no Sul."),
        mc("A primavera no hemisfério Sul começa por volta de:", ["22 ou 23 de setembro.", "21 de dezembro.", "21 de junho.", "1 de maio."], "A", "Setembro marca a primavera no Sul."),
        ab("Por que as estações são opostas nos dois hemisférios?", "Porque, quando um hemisfério está mais voltado para o Sol, o outro está menos voltado.", "A resposta deve falar da inclinação em relação ao Sol."),
        mc("Uma superfície escura, como o asfalto:", ["absorve mais calor.", "reflete toda a luz e fica sempre fria.", "não recebe Sol.", "vira gelo no verão."], "A", "A cor e o material mudam o aquecimento."),
        ab("O que é equinócio?", "É o momento em que dia e noite têm duração parecida. Acontece no início do outono e da primavera.", "A resposta deve falar da duração parecida do dia e da noite."),
    ],
))

ASSUNTOS.append(topico(
    "rotacao",
    "15. O movimento de rotação",
    [
        "Na rotação, a Terra gira de Oeste para Leste, em torno de um eixo imaginário que passa pelos polos. Uma volta completa dura cerca de 24 horas.",
        "A consequência mais visível é a sucessão do dia e da noite. A face voltada para o Sol fica iluminada. A face oposta fica na sombra. Como a Terra gira, cada lugar passa pelo dia e pela noite.",
        "O Sol parece nascer no Leste e se pôr no Oeste. Esse é um movimento aparente. Quem se move é a Terra. A rotação também faz a sombra mudar de tamanho e de direção ao longo do dia.",
        "A rotação ajuda a entender a orientação e os fusos horários. Como o planeta gira, a luz do Sol não chega ao mesmo tempo em todos os lugares.",
    ],
    [
        mc("A rotação dura cerca de:", ["24 horas.", "365 dias.", "30 dias.", "12 anos."], "A", "Uma volta completa organiza o dia."),
        mc("A principal consequência da rotação é:", ["a sucessão do dia e da noite.", "a formação dos biomas sozinha.", "a criação dos continentes em um dia.", "a parada dos ventos."], "A", "O giro alterna luz e sombra."),
        mc("A Terra gira de:", ["Oeste para Leste.", "Leste para Oeste.", "Norte para Sul, apenas.", "cima para baixo, sem eixo."], "A", "O sentido da rotação é de oeste para leste."),
        mc("O Sol parece nascer no Leste porque:", ["a Terra gira e a luz vai alcançando os lugares.", "o Sol dá a volta na Terra a cada hora.", "a Lua empurra o Sol.", "o mapa muda de lado."], "A", "O movimento do Sol no céu é aparente."),
        mc("A sombra muda ao longo do dia por causa:", ["da rotação.", "somente da escala.", "somente do nome do mês.", "da legenda."], "A", "Com o giro, a posição do Sol no céu parece mudar."),
        mc("O eixo da Terra, na rotação, é:", ["uma linha imaginária que passa pelos polos.", "uma estrada real.", "a linha do Equador desenhada no chão.", "um meridiano de papel."], "A", "O eixo não é um objeto visível."),
        mc("Enquanto um lado da Terra está no dia, o lado oposto está:", ["na noite.", "também no mesmo horário de sol, sempre.", "sem rotação.", "fora do planeta."], "A", "A luz não ilumina a esfera inteira ao mesmo tempo."),
        ab("Por que existe dia e noite?", "Porque a Terra gira. A parte voltada para o Sol fica no dia, e a parte oposta fica na noite.", "A resposta deve ligar rotação e iluminação."),
        mc("A rotação se relaciona com os fusos porque:", ["a luz do Sol não chega ao mesmo tempo em todos os lugares.", "todos os países têm a mesma hora por causa dela.", "ela dura um ano.", "ela apaga os meridianos."], "A", "O giro cria a diferença de horário."),
        ab("O movimento do Sol no céu é real ou aparente? Explique.", "É aparente. Quem gira é a Terra. Por isso parece que o Sol nasce e se põe.", "A resposta deve dizer que o Sol parece se mover."),
    ],
))

ASSUNTOS.append(topico(
    "fusos",
    "16. Os fusos horários",
    [
        "Como a Terra tem 360 graus e gira em 24 horas, cada 15 graus de longitude correspondem a cerca de 1 hora. Por isso o mundo foi dividido em 24 fusos horários.",
        "O meridiano de Greenwich, em Londres, é a referência de 0 grau. A leste de Greenwich, as horas aumentam. A oeste, as horas diminuem. Quem viaja precisa ajustar o relógio.",
        "O Brasil é largo de leste a oeste, então tem mais de um fuso. A maior parte do país usa o horário de Brasília. Há áreas com uma hora a menos, e o Acre com duas horas a menos em relação a Brasília. Fernando de Noronha fica uma hora adiantada em relação a Brasília.",
        "Os fusos organizam a vida: escola, trabalho, televisão e viagem. Sem eles, cada cidade marcaria a hora só pelo Sol local, e a comunicação ficaria confusa.",
    ],
    [
        mc("O mundo tem:", ["24 fusos horários.", "2 fusos.", "100 fusos.", "1 fuso igual para todos, sem diferença."], "A", "24 horas para 360 graus."),
        mc("Cada fuso corresponde a cerca de:", ["15 graus de longitude.", "90 graus de latitude.", "1 grau apenas.", "360 horas."], "A", "360 dividido por 24 é 15."),
        mc("O meridiano de referência dos fusos é o de:", ["Greenwich.", "uma rua qualquer.", "Capricórnio.", "Tordesilhas, apenas no mapa escolar antigo sem explicação."], "A", "Greenwich é o meridiano de 0 grau."),
        mc("A leste de Greenwich, a hora:", ["aumenta.", "diminui sempre.", "não muda nunca.", "vira latitude."], "A", "Para leste, o relógio adianta."),
        mc("A oeste de Greenwich, a hora:", ["diminui.", "aumenta sempre.", "para.", "vira estação do ano."], "A", "Para oeste, o relógio atrasa."),
        mc("O Brasil tem mais de um fuso porque:", ["é largo de leste a oeste.", "não gira.", "fica todo no mesmo meridiano.", "não usa longitude."], "A", "A extensão leste-oeste cria diferença de hora."),
        mc("Se em Brasília são 12 horas, em uma área uma hora a oeste são:", ["11 horas.", "13 horas.", "12 horas, sempre.", "18 horas."], "A", "A oeste, diminui uma hora."),
        ab("Por que foi preciso criar fusos horários?", "Porque a Terra gira e o Sol não ilumina todos os lugares ao mesmo tempo. Os fusos organizam a hora de cada região.", "A resposta deve ligar rotação e organização da hora."),
        mc("Fernando de Noronha, em relação a Brasília, fica:", ["uma hora adiantada.", "duas horas atrasada.", "no mesmo fuso, sempre.", "doze horas atrasada."], "A", "Noronha está a leste de Brasília."),
        ab("Se em Brasília são 15 horas, que horas são em um lugar duas horas a oeste?", "13 horas.", "Duas horas a oeste significam duas horas a menos."),
    ],
    "coordenadas.png",
))

ASSUNTOS.append(topico(
    "trabalho",
    "17. O trabalho e a produção do espaço",
    [
        "O espaço geográfico é produzido pelo trabalho. Para morar, comer, circular e produzir, a sociedade derruba, planta, constrói, abre estrada, gera energia e organiza cidades.",
        "Cada sociedade transforma a natureza de acordo com sua técnica, sua cultura e seus interesses. Uma comunidade ribeirinha, uma fazenda mecanizada e uma área industrial produzem espaços diferentes.",
        "O trabalho cria riqueza e também impactos. A mesma obra que liga cidades pode cortar um rio ou uma mata. Por isso é preciso perguntar quem se beneficia e quem sofre com a transformação.",
        "Produzir o espaço com cuidado significa planejar o uso do solo, respeitar a água, manter áreas verdes e ouvir quem vive no lugar.",
    ],
    [
        mc("O espaço geográfico é produzido principalmente:", ["pelo trabalho humano sobre a natureza.", "sem nenhuma ação da sociedade.", "somente pela rotação.", "somente pela legenda."], "A", "Casas, roças, estradas e cidades são trabalho acumulado."),
        mc("Abrir uma estrada é uma forma de:", ["produzir e transformar o espaço.", "deixar a paisagem intocada.", "criar um bioma polar.", "mudar a latitude."], "A", "A estrada reorganiza a circulação e a paisagem."),
        mc("Sociedades diferentes produzem espaços diferentes porque:", ["têm técnicas, culturas e interesses diferentes.", "vivem fora da natureza.", "não trabalham.", "usam o mesmo mapa e nada mais."], "A", "O modo de vida aparece na paisagem."),
        mc("Uma transformação do espaço pode:", ["trazer benefício e também impacto.", "ser sempre boa para todos.", "nunca mudar a natureza.", "existir só no desenho."], "A", "É preciso avaliar os dois lados."),
        mc("A energia elétrica, a fábrica e o porto mostram:", ["trabalho e técnica organizando o espaço.", "espaço sem sociedade.", "paisagem só natural.", "ausência de recurso."], "A", "A infraestrutura é marca da produção do espaço."),
        mc("Perguntar quem se beneficia de uma obra ajuda a:", ["entender conflitos e desigualdades no espaço.", "ignorar os moradores.", "apagar o impacto.", "trocar o Norte."], "A", "Nem toda transformação serve igualmente a todos."),
        mc("Planejar o uso do solo serve para:", ["organizar onde construir, plantar e preservar.", "impedir qualquer uso do espaço.", "substituir a água.", "acabar com o trabalho."], "A", "O planejamento reduz conflito e dano."),
        ab("Dê um exemplo de espaço produzido pelo trabalho humano.", "Exemplo: um bairro, uma lavoura, uma estrada, um porto ou uma hidrelétrica.", "O exemplo precisa mostrar trabalho transformando o espaço."),
        mc("Uma comunidade que pesca e mantém a mata produz o espaço:", ["de um modo diferente de uma área industrial.", "sem nenhuma relação com a natureza.", "igual a qualquer fábrica.", "sem trabalho."], "A", "O modo de trabalhar muda o espaço produzido."),
        ab("Por que uma obra pode ser boa para uns e ruim para outros?", "Porque pode trazer estrada, emprego ou energia e, ao mesmo tempo, tirar casa, mata ou água de quem vive ali.", "A resposta deve mostrar benefício e prejuízo."),
    ],
))

ASSUNTOS.append(topico(
    "rural",
    "18. Ruralidades e o meio ambiente",
    [
        "O espaço rural é marcado pelo campo: lavoura, pecuária, extrativismo, sítios e povoados. A população costuma ser mais espalhada do que na cidade. Isso não quer dizer atraso. O campo também usa máquina, energia, estrada e comunicação.",
        "A agropecuária transforma a paisagem. Ela pode alimentar muita gente e, quando é feita sem cuidado, pode desmatar, gastar água demais, compactar o solo, provocar erosão e contaminar rios com agrotóxico.",
        "Ruralidade é o modo de vida ligado ao campo, mesmo quando chegam técnicas novas. Há campo com turismo, pequena produção, agroindústria e comunidade tradicional.",
        "Cuidar do ambiente rural inclui proteger nascente e mata ciliar, evitar queimada, fazer rotação de cultura, conservar o solo e respeitar quem vive da terra. Produzir alimento e preservar podem caminhar juntos.",
    ],
    [
        mc("O espaço rural é marcado por:", ["atividades do campo, como lavoura e pecuária.", "somente prédios altos.", "somente shopping.", "ausência de trabalho."], "A", "O campo é o espaço da produção agropecuária e de outros modos de vida rurais."),
        mc("O campo de hoje:", ["pode usar máquina, energia e comunicação.", "não tem nenhuma técnica.", "é igual a uma floresta sem pessoas.", "não produz alimento."], "A", "Rural não significa falta de tecnologia."),
        mc("A erosão no campo acontece quando:", ["o solo fica sem proteção e a água ou o vento o carregam.", "a mata ciliar está preservada.", "há cobertura vegetal o tempo todo.", "o solo não é usado."], "A", "Solo descoberto perde terra."),
        mc("Mata ciliar é:", ["a vegetação da beira do rio.", "o asfalto da cidade.", "um tipo de indústria.", "uma projeção."], "A", "Ela protege a margem e a água."),
        mc("Agrotóxico usado sem cuidado pode:", ["contaminar solo, água e seres vivos.", "limpar o rio sempre.", "não sair do depósito.", "criar nascente."], "A", "O veneno pode sair da lavoura e atingir o ambiente."),
        mc("Rotação de cultura ajuda porque:", ["alterna plantios e pode conservar o solo.", "deixa o solo sempre igual e descoberto.", "substitui a água.", "acaba com a lavoura."], "A", "Trocar o cultivo reduz o desgaste do solo."),
        mc("Queimada no campo pode:", ["destruir vegetação, animais e a proteção do solo.", "melhorar sempre a nascente.", "não mudar nada.", "criar chuva controlada."], "A", "O fogo sem controle degrada o ambiente."),
        ab("Cite duas formas de cuidar do ambiente no espaço rural.", "Exemplo: proteger a mata ciliar e evitar queimada. Também valem conservar o solo e usar menos veneno.", "A resposta precisa de duas ações."),
        mc("Ruralidade diz respeito:", ["ao modo de vida ligado ao campo.", "somente ao centro da cidade.", "somente ao fuso.", "somente ao mapa sem pessoas."], "A", "Inclui trabalho, cultura e cotidiano do campo."),
        ab("Por que produzir alimento e preservar podem caminhar juntos?", "Porque dá para plantar com cuidado do solo, da água e da mata, sem esgotar o ambiente.", "A resposta deve juntar produção e cuidado."),
    ],
))

ASSUNTOS.append(topico(
    "urbano",
    "19. O espaço urbano e ações preservacionistas",
    [
        "O espaço urbano é o espaço da cidade: ruas, casas, prédios, comércio, serviços, indústria e grande circulação de pessoas. A cidade cresce quando mais gente passa a viver nela e quando o trabalho se concentra ali.",
        "A cidade muda a relação com a natureza. Rios são canalizados, morros são ocupados, a vegetação diminui e o solo fica coberto por asfalto e concreto. Isso pode trazer saneamento, escola e hospital, e também enchente, lixo, poluição e falta de moradia.",
        "Ilha de calor é o aumento da temperatura em áreas da cidade. Asfalto e concreto absorvem calor, os prédios dificultam o vento, a poluição retém calor e faltam árvores. Parques, arborização, telhado claro e menos poluição ajudam a diminuir o problema.",
        "Ação preservacionista na cidade inclui proteger parque e nascente, tratar esgoto, reciclar, plantar árvores, usar transporte coletivo e ocupar área de risco com responsabilidade. Cuidar da cidade é cuidar da saúde e do direito de viver bem.",
    ],
    [
        mc("O espaço urbano é marcado por:", ["cidade, serviços, ruas e maior concentração de pessoas.", "somente lavoura isolada.", "somente mata fechada.", "ausência de construção."], "A", "A cidade concentra moradia, trabalho e circulação."),
        mc("Quando a cidade cresce, a natureza pode:", ["ser canalizada, desmatada e coberta por concreto.", "ficar sempre igual.", "aumentar sozinha em toda rua.", "deixar de existir como problema."], "A", "A urbanização transforma rios, solo e vegetação."),
        mc("Ilha de calor é:", ["o aumento da temperatura em áreas da cidade.", "uma ilha no oceano, apenas.", "um bioma polar.", "uma estação do ano."], "A", "É um fenômeno climático urbano."),
        mc("Uma causa da ilha de calor é:", ["muito asfalto e pouca árvore.", "muita mata e pouco concreto.", "ausência de prédios e de poluição.", "somente a latitude, sem relação com a cidade."], "A", "Materiais urbanos absorvem calor e a vegetação diminui o efeito."),
        mc("Plantar árvores na cidade ajuda porque:", ["faz sombra e reduz o calor.", "aumenta sempre a ilha de calor.", "substitui a água potável.", "impede qualquer circulação."], "A", "A arborização melhora o conforto térmico."),
        mc("Enchente urbana pode piorar quando:", ["o solo impermeável impede a água de infiltrar.", "há muita área verde e solo aberto.", "o rio está protegido e sem lixo.", "a chuva encontra caminho natural."], "A", "Asfalto e concreto aumentam o escoamento rápido."),
        mc("Uma ação preservacionista urbana é:", ["tratar o esgoto e proteger o parque.", "jogar lixo no córrego.", "cortar todas as árvores da praça.", "ocupar a nascente sem cuidado."], "A", "Preservar na cidade é manter água, verde e saúde."),
        ab("Cite duas causas da ilha de calor.", "Exemplo: asfalto e concreto que absorvem calor, e pouca vegetação. Também valem prédios que barram o vento e poluição.", "A resposta precisa de duas causas."),
        mc("Reciclar na cidade ajuda a:", ["diminuir lixo e o uso de novos recursos.", "aumentar o lixo no rio.", "substituir a escola.", "acabar com a necessidade de coleta."], "A", "Reciclar é uma ação de cuidado com o ambiente urbano."),
        ab("Por que o surgimento das cidades mudou a relação das pessoas com a natureza?", "Porque a cidade concentrou pessoas, cobriu o solo, alterou rios e afastou parte da vegetação, criando novas necessidades e novos impactos.", "A resposta deve falar da transformação da natureza pela vida urbana."),
    ],
))
