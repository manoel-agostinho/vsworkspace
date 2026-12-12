# -*- coding: utf-8 -*-
"""Simulado de Ciências, 6º ano: 100 questões."""

import random

SIMULADO = []


def add(assunto, items):
    for enun, alts, gab in items:
        SIMULADO.append({"enunciado": enun, "alts": alts, "gab": gab, "assunto": assunto})


add("A Terra é esférica", [
    ("A forma da Terra é:", ["aproximadamente esférica.", "plana como uma mesa.", "quadrada.", "um disco sem curva."], "A"),
    ("Quando um navio se afasta, some primeiro:", ["o casco.", "o mastro.", "a bandeira, sempre antes do casco.", "nada, porque a Terra é plana."], "A"),
    ("No eclipse lunar, a sombra da Terra na Lua é:", ["redonda.", "quadrada.", "uma linha sem curva.", "triangular."], "A"),
    ("Uma foto da Terra vista do espaço mostra:", ["um planeta esférico.", "uma superfície plana infinita.", "somente um quadrado.", "um mapa sem curva."], "A"),
    ("Dar a volta ao mundo e voltar ao ponto de partida combina com:", ["uma Terra de superfície curva.", "uma Terra plana sem fim.", "um planeta que não pode ser percorrido.", "um desenho sem forma."], "A"),
    ("A Estrela Polar é vista com facilidade:", ["no hemisfério Norte.", "em qualquer ponto do Sul, do mesmo jeito.", "somente debaixo d'água.", "somente ao meio-dia."], "A"),
    ("O Cruzeiro do Sul é referência do céu:", ["do hemisfério Sul.", "somente do polo Norte.", "de um planeta sem curva.", "de um mapa plano."], "A"),
    ("Se a Terra fosse plana, um navio distante:", ["ficaria só menor, sem sumir de baixo para cima.", "sumiria primeiro pelo casco, como acontece.", "viraria estrela.", "não poderia ser visto."], "A"),
    ("A sombra redonda da Terra na Lua é evidência:", ["da forma esférica.", "de que a Terra é plana.", "da digestão.", "da filtração."], "A"),
])

add("Os movimentos da Terra", [
    ("Rotação é o movimento em que a Terra:", ["gira em torno do próprio eixo.", "dá a volta no Sol.", "para durante a noite.", "muda de órbita todo mês."], "A"),
    ("A rotação dura cerca de:", ["24 horas.", "365 dias.", "12 anos.", "1 hora."], "A"),
    ("A principal consequência da rotação é:", ["o dia e a noite.", "a formação das rochas.", "a digestão.", "a separação de misturas."], "A"),
    ("O Sol parece nascer no leste porque:", ["a Terra gira.", "o Sol dá uma volta na Terra a cada hora.", "a Lua empurra o Sol.", "o mapa muda de lado."], "A"),
    ("Translação é o movimento em que a Terra:", ["dá a volta ao redor do Sol.", "gira só em torno de si.", "fica parada.", "troca de galáxia todo dia."], "A"),
    ("A translação dura cerca de:", ["365 dias e 6 horas.", "24 horas.", "30 dias.", "12 horas."], "A"),
    ("O ano bissexto tem:", ["366 dias.", "365 dias.", "360 dias.", "300 dias."], "A"),
    ("As estações do ano resultam principalmente:", ["da translação com o eixo inclinado.", "somente da distância até o Sol.", "somente da rotação.", "do tipo de rocha."], "A"),
])

add("O gnômon e as sombras", [
    ("Gnômon é:", ["uma vara usada para observar a sombra.", "um tipo de rocha.", "um órgão.", "uma mistura."], "A"),
    ("A sombra do gnômon existe porque:", ["a vara impede a passagem da luz.", "a vara produz luz.", "não há Sol.", "a Terra não gira."], "A"),
    ("Perto do meio-dia, a sombra costuma ficar:", ["mais curta.", "sempre a maior do dia.", "igual à da meia-noite.", "sem direção."], "A"),
    ("De manhã e no fim da tarde, a sombra costuma ficar:", ["mais longa.", "menor do que ao meio-dia.", "invisível mesmo com Sol.", "sempre igual."], "A"),
    ("De manhã, a sombra aponta, em geral:", ["para oeste.", "para o centro da Terra.", "para o mesmo lado do Sol.", "para cima."], "A"),
    ("A mudança da sombra ao longo do dia é evidência:", ["da rotação da Terra.", "da digestão.", "da formação de fóssil.", "da filtração."], "A"),
    ("No inverno, a sombra do meio-dia costuma ser:", ["mais longa do que no verão.", "sempre menor do que no verão.", "igual em todos os meses.", "ausente, porque não há Sol."], "A"),
    ("Comparar a sombra do meio-dia em épocas diferentes ajuda a perceber:", ["a mudança ao longo do ano.", "somente a digestão.", "somente o tipo de mistura.", "somente o caminho do alimento."], "A"),
])

add("Tipos de rochas e fósseis", [
    ("Rocha ígnea se forma quando:", ["o magma esfria e endurece.", "só a areia é peneirada.", "o alimento é digerido.", "a água evapora."], "A"),
    ("Granito e basalto são rochas:", ["ígneas.", "sempre sedimentares com fóssil.", "feitas só de sal.", "formadas no estômago."], "A"),
    ("Rocha sedimentar se forma por:", ["depósito e compactação de sedimentos.", "resfriamento imediato do magma.", "digestão.", "rotação da Terra."], "A"),
    ("Arenito e calcário são exemplos de rocha:", ["sedimentar.", "sempre metamórfica.", "que não existe.", "formada só por ar."], "A"),
    ("Rocha metamórfica surge quando outra rocha:", ["muda por calor e pressão.", "é apenas lavada.", "é comida.", "vira sombra."], "A"),
    ("O mármore pode se formar a partir do:", ["calcário.", "ar.", "suco gástrico.", "petróleo, sem calor."], "A"),
    ("Fóssil é:", ["resto ou marca de ser vivo antigo.", "qualquer pedra de hoje.", "um órgão.", "uma mistura homogênea."], "A"),
    ("Fósseis são mais comuns em rocha:", ["sedimentar.", "ainda líquida, saindo do vulcão.", "formada só por metal.", "sem camadas."], "A"),
    ("Fósseis de camadas diferentes podem ser de períodos diferentes porque:", ["as camadas se formam em tempos diferentes.", "toda rocha tem a mesma idade.", "o fóssil não tem relação com a camada.", "a Terra não tem história."], "A"),
])

add("Níveis de organização", [
    ("A unidade básica da vida é:", ["a célula.", "o planeta.", "a rocha.", "a mistura."], "A"),
    ("Um tecido é:", ["um conjunto de células parecidas.", "um único átomo.", "uma rocha.", "uma sombra."], "A"),
    ("O estômago é um:", ["órgão.", "átomo.", "tipo de rocha.", "gnômon."], "A"),
    ("Um sistema é:", ["um conjunto de órgãos que trabalham juntos.", "uma única célula isolada.", "somente água e sal.", "uma sombra."], "A"),
    ("A ordem, do menor para o maior, é:", ["célula, tecido, órgão, sistema, organismo.", "organismo, célula, rocha.", "sistema, átomo, sombra.", "órgão, mistura, planeta."], "A"),
    ("O organismo é:", ["o ser vivo inteiro, com os sistemas juntos.", "somente uma célula sem função.", "somente um osso.", "uma rocha."], "A"),
    ("Os sistemas do corpo:", ["trabalham juntos.", "funcionam sem relação.", "existem só nas rochas.", "não fazem parte do organismo."], "A"),
    ("Um modelo do corpo mostra que o organismo é:", ["um arranjo de sistemas em vários níveis.", "uma única peça sem partes.", "somente uma mistura.", "somente uma sombra."], "A"),
])

add("Sistema digestório", [
    ("A função principal do sistema digestório é:", ["digerir o alimento e aproveitar nutrientes.", "trocar gases.", "formar rochas.", "medir a sombra."], "A"),
    ("A digestão começa:", ["na boca.", "somente no ânus.", "no pulmão.", "no cérebro, sem alimento."], "A"),
    ("O esôfago leva o alimento:", ["da faringe ao estômago.", "do pulmão ao nariz.", "do cérebro ao olho.", "da rocha ao fóssil."], "A"),
    ("No estômago, o alimento:", ["é misturado e sofre ação do suco gástrico.", "vira oxigênio.", "vira rocha.", "não muda."], "A"),
    ("A maior parte dos nutrientes é absorvida no:", ["intestino delgado.", "esôfago.", "nariz.", "gnômon."], "A"),
    ("O intestino grosso:", ["absorve água e forma as fezes.", "mastiga o alimento.", "produz a sombra.", "filtra o ar."], "A"),
    ("Fígado, vesícula e pâncreas:", ["ajudam na digestão.", "são ossos do braço.", "formam a sombra.", "são tipos de rocha."], "A"),
    ("Mastigar é exemplo de digestão:", ["mecânica.", "somente química.", "respiratória.", "nervosa apenas."], "A"),
    ("A digestão química usa:", ["sucos e enzimas.", "somente os dentes.", "somente a sombra.", "somente o ímã."], "A"),
])

add("Sistema respiratório", [
    ("A função principal do sistema respiratório é:", ["fazer a troca de gases.", "digerir o alimento.", "formar fóssil.", "separar areia e sal."], "A"),
    ("O ar entra no corpo:", ["pelo nariz ou pela boca.", "somente pelo estômago.", "somente pelo ânus.", "pela sombra."], "A"),
    ("No nariz, pelos e muco:", ["ajudam a filtrar o ar.", "digerem a comida.", "formam rocha.", "medem a hora."], "A"),
    ("A traqueia:", ["leva o ar em direção aos pulmões.", "absorve nutrientes.", "é um tipo de rocha.", "projeta sombra."], "A"),
    ("A troca de gases acontece principalmente:", ["nos alvéolos.", "no esôfago.", "no intestino grosso.", "no gnômon."], "A"),
    ("Inspirar é:", ["puxar o ar.", "soltar o ar.", "engolir comida.", "formar sombra."], "A"),
    ("Expirar é:", ["soltar o ar.", "puxar o ar.", "mastigar.", "filtrar areia."], "A"),
    ("O diafragma ajuda:", ["a inspirar e a expirar.", "a mastigação.", "a formação do mármore.", "a destilação."], "A"),
])

add("Sistema nervoso", [
    ("O sistema nervoso:", ["recebe informações e coordena respostas.", "digere o alimento.", "forma rocha.", "separa água e óleo."], "A"),
    ("A célula principal do sistema nervoso é o:", ["neurônio.", "grão de areia.", "alvéolo.", "mineral do granito."], "A"),
    ("O sistema nervoso central é formado por:", ["encéfalo e medula espinhal.", "estômago e intestino.", "nariz e traqueia.", "rocha e fóssil."], "A"),
    ("Os nervos fazem parte do sistema nervoso:", ["periférico.", "digestório.", "respiratório apenas.", "das rochas."], "A"),
    ("Pegar um lápis de propósito é ação:", ["voluntária.", "sempre involuntária.", "de uma rocha.", "de uma mistura."], "A"),
    ("Tirar a mão de algo quente, sem pensar antes, é:", ["um reflexo.", "digestão química.", "translação.", "filtração."], "A"),
    ("O cérebro fica protegido:", ["pelo crânio.", "pelo estômago.", "pelo arenito.", "pelo filtro."], "A"),
    ("Os órgãos dos sentidos:", ["enviam informações ao sistema nervoso.", "formam o magma.", "separam petróleo.", "não se ligam ao cérebro."], "A"),
])

add("Substâncias simples e compostas", [
    ("Substância simples é formada por:", ["um único elemento químico.", "dois ou mais elementos sempre.", "somente areia.", "somente órgãos."], "A"),
    ("O gás oxigênio é substância:", ["simples.", "composta por elementos diferentes.", "heterogênea como água e óleo.", "rocha."], "A"),
    ("Ferro e ouro são:", ["substâncias simples.", "misturas de água e óleo.", "órgãos.", "sombras."], "A"),
    ("Substância composta é formada por:", ["dois ou mais elementos combinados.", "um único elemento sempre.", "somente sombra.", "somente ar sem composição."], "A"),
    ("A água é composta porque é formada por:", ["hidrogênio e oxigênio.", "somente ferro.", "somente areia.", "somente um elemento."], "A"),
    ("O sal de cozinha é:", ["substância composta.", "substância simples.", "órgão.", "movimento da Terra."], "A"),
    ("O gás carbônico é:", ["substância composta.", "substância simples.", "mistura de pedras.", "um neurônio."], "A"),
    ("Água com sal é:", ["mistura.", "substância simples.", "um órgão.", "um fóssil."], "A"),
])

add("Misturas homogêneas e heterogêneas", [
    ("Mistura homogênea:", ["tem aspecto uniforme e uma fase.", "mostra várias fases a olho nu.", "é sempre água com óleo.", "é sempre areia com pedra."], "A"),
    ("Água com sal bem dissolvido é mistura:", ["homogênea.", "heterogênea, com fases visíveis.", "de rochas.", "de órgãos."], "A"),
    ("Água com óleo é mistura:", ["heterogênea.", "homogênea.", "substância simples.", "tecido."], "A"),
    ("Água com areia é mistura:", ["heterogênea.", "homogênea.", "substância simples.", "impulso nervoso."], "A"),
    ("O ar é, em geral, mistura:", ["homogênea.", "heterogênea como água e óleo.", "uma rocha.", "um órgão."], "A"),
    ("O granito é mistura:", ["heterogênea.", "homogênea.", "substância simples.", "gás carbônico puro."], "A"),
    ("O leite é classificado como heterogêneo porque:", ["no microscópio mostra partes diferentes.", "é substância simples.", "não tem partícula.", "é uma rocha."], "A"),
    ("O vinagre, com aspecto uniforme, é mistura:", ["homogênea.", "heterogênea como água e óleo.", "substância simples.", "rocha."], "A"),
])

add("Transformações químicas", [
    ("Transformação química:", ["forma substâncias novas.", "nunca muda os materiais.", "é só derreter gelo.", "é só rasgar papel."], "A"),
    ("Dissolver açúcar na água é transformação:", ["física.", "química, porque o açúcar deixa de existir.", "de rotação.", "de um órgão."], "A"),
    ("Derreter gelo é transformação:", ["física.", "química.", "digestão.", "fóssil."], "A"),
    ("Vinagre com bicarbonato solta bolhas. Isso indica:", ["transformação química.", "que nada mudou.", "rocha ígnea.", "sombra."], "A"),
    ("Assar a massa do bolo é transformação:", ["química.", "física, porque a massa continua crua.", "somente de forma.", "de um nervo."], "A"),
    ("Queimar papel e formar cinza indica:", ["transformação química.", "transformação só física.", "mistura que não reagiu.", "reflexo."], "A"),
    ("Amassar papel é transformação:", ["física.", "química.", "respiração.", "formação de mármore."], "A"),
    ("Uma pista de transformação química pode ser:", ["liberação de gás ou mudança de cor.", "somente mudar o copo de lugar.", "somente cortar o papel.", "somente olhar a sombra."], "A"),
])

add("Separação de misturas", [
    ("Catação é usada para:", ["separar à mão, como no feijão.", "separar gases por destilação.", "digerir o alimento.", "medir a sombra."], "A"),
    ("Ventilação separa:", ["a parte leve da parte pesada.", "somente líquidos iguais.", "somente gases dissolvidos.", "órgãos."], "A"),
    ("Peneiração separa sólidos:", ["de tamanhos diferentes.", "que são sempre líquidos.", "que são gases.", "que são sombras."], "A"),
    ("O ímã é usado na:", ["separação magnética.", "digestão.", "rotação.", "formação de tecido."], "A"),
    ("Areia e água podem ser separadas por:", ["decantação e filtração.", "somente catação.", "somente sombra.", "somente mastigação."], "A"),
    ("Água e óleo podem ser separados por:", ["decantação.", "ímã.", "peneira de areia.", "mastigação."], "A"),
    ("Para obter sal da água do mar, usa-se:", ["evaporação.", "ímã.", "catação de feijão.", "reflexo."], "A"),
    ("A destilação fracionada do petróleo separa:", ["líquidos com temperaturas de ebulição diferentes.", "somente pedras iguais.", "somente feijões.", "somente sombras."], "A"),
    ("Areia e sal podem ser separados se:", ["a água dissolver o sal e a areia for filtrada.", "o ímã puxar o sal.", "a sombra separar os dois.", "o feijão for catado."], "A"),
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
