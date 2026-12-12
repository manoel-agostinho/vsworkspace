# -*- coding: utf-8 -*-
"""Banco de exercícios — Ciências, 6º ano, avaliação final."""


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
    "esfericidade",
    "1. A Terra é esférica",
    [
        "A Terra não é plana. Ela tem forma aproximadamente esférica, um pouco achatada nos polos. No 6º ano, o importante é reunir evidências, e não só repetir a frase.",
        "Quando um navio se afasta no mar, o casco some antes do mastro. Isso acontece porque a superfície é curva. Se a Terra fosse plana, o navio só ficaria menor, sem sumir de baixo para cima.",
        "Em um eclipse lunar, a sombra da Terra na Lua é redonda. Fotos feitas do espaço mostram o planeta como uma esfera. Quem viaja sempre na mesma direção pode dar a volta e voltar ao ponto de partida.",
        "O céu também dá pista. No hemisfério Norte vê-se a Estrela Polar. No hemisfério Sul vê-se o Cruzeiro do Sul. Se a Terra fosse plana, o mesmo céu apareceria em todos os lugares.",
    ],
    [
        mc("A forma da Terra é:", ["aproximadamente esférica.", "plana como uma mesa.", "quadrada.", "um disco sem curva."], "A", "A Terra é quase uma esfera, um pouco achatada nos polos."),
        mc("Quando um navio se afasta, some primeiro:", ["o casco.", "o mastro.", "a bandeira, sempre antes do casco.", "nada, porque a Terra é plana."], "A", "A curva da Terra esconde primeiro a parte de baixo."),
        mc("No eclipse lunar, a sombra da Terra na Lua é:", ["redonda.", "quadrada.", "uma linha reta sem curva.", "triangular."], "A", "A sombra redonda é evidência da forma esférica."),
        mc("Uma foto da Terra vista do espaço mostra:", ["um planeta esférico.", "uma superfície plana infinita.", "somente um quadrado.", "um mapa sem curva."], "A", "As imagens espaciais mostram a esfericidade."),
        mc("Dar a volta ao mundo e voltar ao ponto de partida é evidência de que a Terra:", ["tem superfície curva e fechada.", "é plana e sem fim.", "não pode ser percorrida.", "é só um desenho."], "A", "A circunavegação combina com uma esfera."),
        mc("A Estrela Polar é vista com facilidade:", ["no hemisfério Norte.", "em qualquer ponto do hemisfério Sul, do mesmo jeito.", "somente debaixo d'água.", "somente ao meio-dia."], "A", "Céus diferentes em hemisférios diferentes combinam com a forma esférica."),
        mc("Se a Terra fosse plana, um navio distante:", ["sumiria primeiro pelo casco, como acontece.", "ficaria só menor, sem sumir de baixo para cima.", "viraria uma estrela.", "não poderia ser visto nunca."], "B", "O sumiço de baixo para cima é o que a curva explica."),
        ab("Cite duas evidências de que a Terra é esférica.", "Exemplo: o navio some primeiro pelo casco; a sombra da Terra na Lua é redonda. Também valem fotos do espaço e a volta ao mundo.", "A resposta precisa de duas evidências."),
        mc("O Cruzeiro do Sul é referência do céu:", ["do hemisfério Sul.", "somente do polo Norte.", "de um planeta sem curva.", "de um mapa plano apenas."], "A", "Constelações diferentes ajudam a mostrar que a Terra tem lados."),
        ab("Por que ver só o mastro de um navio longe não combina com uma Terra plana?", "Porque, numa superfície curva, a parte de baixo fica escondida primeiro. Numa Terra plana, o navio só diminuiria de tamanho.", "A resposta deve comparar as duas ideias."),
    ],
))

ASSUNTOS.append(topico(
    "movimentos",
    "2. Os movimentos da Terra",
    [
        "A Terra realiza dois movimentos principais. A rotação é o giro em torno do próprio eixo. Uma volta dura cerca de 24 horas e causa o dia e a noite.",
        "A Terra gira de oeste para leste. Por isso o Sol parece nascer no leste e se pôr no oeste. Esse movimento do Sol no céu é aparente: quem gira é a Terra.",
        "A translação é a volta da Terra ao redor do Sol. Dura cerca de 365 dias e 6 horas e marca o ano. As 6 horas que sobram se acumulam e formam o ano bissexto, com 366 dias.",
        "O eixo da Terra é inclinado. A translação, junto com essa inclinação, produz as estações do ano. No hemisfério Sul, o verão começa perto de 21 de dezembro e o inverno perto de 21 de junho.",
    ],
    [
        mc("Rotação é o movimento em que a Terra:", ["gira em torno do próprio eixo.", "dá a volta no Sol.", "para durante a noite.", "muda de órbita todo mês."], "A", "A rotação é o giro sobre o eixo."),
        mc("A rotação dura cerca de:", ["24 horas.", "365 dias.", "12 anos.", "1 hora."], "A", "Esse giro organiza o dia."),
        mc("A principal consequência da rotação é:", ["o dia e a noite.", "a formação das rochas.", "a digestão.", "a separação de misturas."], "A", "Um lado fica iluminado e o outro fica na sombra."),
        mc("O Sol parece nascer no leste porque:", ["a Terra gira.", "o Sol dá uma volta na Terra a cada hora.", "a Lua empurra o Sol.", "o mapa muda de lado."], "A", "O movimento do Sol no céu é aparente."),
        mc("Translação é o movimento em que a Terra:", ["dá a volta ao redor do Sol.", "gira só em torno de si.", "fica parada.", "troca de galáxia todo dia."], "A", "A translação é a órbita ao redor do Sol."),
        mc("A translação dura cerca de:", ["365 dias e 6 horas.", "24 horas.", "30 dias.", "12 horas."], "A", "Esse período corresponde ao ano."),
        mc("O ano bissexto tem:", ["366 dias.", "365 dias.", "360 dias.", "300 dias."], "A", "As horas acumuladas formam o dia 29 de fevereiro."),
        ab("Diferencie rotação e translação.", "Rotação é o giro da Terra em torno do próprio eixo. Translação é a volta da Terra ao redor do Sol.", "As duas definições precisam aparecer."),
        mc("As estações do ano resultam principalmente:", ["da translação com o eixo inclinado.", "somente da distância até o Sol.", "somente da rotação.", "do tipo de rocha."], "A", "A inclinação muda a luz recebida ao longo do ano."),
        ab("Por que existe dia e noite?", "Porque a Terra gira. A parte voltada para o Sol fica no dia, e a parte oposta fica na noite.", "A resposta deve ligar rotação e iluminação."),
    ],
))

ASSUNTOS.append(topico(
    "gnomon",
    "3. O gnômon e as sombras",
    [
        "Gnômon é uma vara fincada no chão, usada para observar a sombra. A sombra aparece porque a vara impede a passagem da luz do Sol.",
        "Ao longo do dia, a sombra muda de tamanho e de direção. De manhã e no fim da tarde, quando o Sol está baixo, a sombra fica longa. Perto do meio-dia, quando o Sol está mais alto, a sombra fica mais curta.",
        "A direção também muda. De manhã, o Sol está a leste e a sombra aponta para oeste. À tarde, o Sol está a oeste e a sombra aponta para leste. Isso acontece porque a Terra gira.",
        "No mesmo horário, a sombra não tem o mesmo tamanho o ano inteiro. No inverno, o Sol fica mais baixo no céu e a sombra do meio-dia é mais longa. No verão, o Sol fica mais alto e a sombra é mais curta. Essa mudança é evidência da translação e da inclinação do eixo.",
    ],
    [
        mc("Gnômon é:", ["uma vara usada para observar a sombra.", "um tipo de rocha.", "um órgão do corpo.", "uma mistura."], "A", "O gnômon projeta sombra quando há Sol."),
        mc("A sombra do gnômon existe porque:", ["a vara impede a passagem da luz.", "a vara produz luz.", "não há Sol.", "a Terra não gira."], "A", "Sombra é a região que a luz não alcança."),
        mc("Perto do meio-dia, a sombra costuma ficar:", ["mais curta.", "sempre a maior do dia.", "igual à da meia-noite.", "sem direção nunca."], "A", "O Sol está mais alto, e a sombra encurta."),
        mc("De manhã e no fim da tarde, a sombra costuma ficar:", ["mais longa.", "menor do que ao meio-dia.", "invisível mesmo com Sol.", "sempre do mesmo tamanho."], "A", "Com o Sol baixo, a sombra se alonga."),
        mc("De manhã, a sombra aponta, em geral:", ["para oeste.", "para o centro da Terra.", "para o mesmo lado do Sol.", "para cima."], "A", "A sombra fica do lado oposto ao Sol."),
        mc("A mudança da sombra ao longo do dia é evidência:", ["da rotação da Terra.", "da digestão.", "da formação de fóssil.", "da filtração."], "A", "A Terra gira, e a posição aparente do Sol muda."),
        mc("No inverno, a sombra do meio-dia costuma ser:", ["mais longa do que no verão.", "sempre menor do que no verão.", "igual em todos os meses.", "ausente porque não há Sol no inverno."], "A", "No inverno o Sol fica mais baixo no céu."),
        ab("Por que a sombra do gnômon muda de direção durante o dia?", "Porque a Terra gira. O Sol parece mudar de posição, e a sombra fica do lado oposto a ele.", "A resposta deve ligar a sombra à rotação."),
        mc("Comparar a sombra do meio-dia em junho e em dezembro ajuda a perceber:", ["a mudança ao longo do ano, ligada à translação e à inclinação do eixo.", "somente a rotação de um único dia.", "o tipo de mistura.", "o caminho do alimento."], "A", "A sombra do mesmo horário muda com a época do ano."),
        ab("O que acontece com o tamanho da sombra quando o Sol está baixo no céu?", "A sombra fica mais longa.", "Sol baixo produz sombra longa. Sol alto produz sombra curta."),
    ],
    "gnomon.png",
))

ASSUNTOS.append(topico(
    "rochas",
    "4. Tipos de rochas e fósseis",
    [
        "Rocha é um material sólido da crosta, formado por minerais. Há três tipos principais, de acordo com a origem.",
        "Rocha ígnea, ou magmática, nasce quando o magma esfria e endurece. O granito esfria devagar dentro da Terra. O basalto esfria mais rápido, perto da superfície.",
        "Rocha sedimentar se forma quando pedaços de outras rochas, areia, lama ou restos de seres vivos se depositam em camadas e são compactados. Arenito e calcário são exemplos. As camadas de baixo costumam ser mais antigas.",
        "Rocha metamórfica nasce quando uma rocha já existente muda por causa de calor e pressão. O calcário pode virar mármore. O granito pode virar gnaisse. Fóssil é resto ou marca de ser vivo antigo. Ele aparece com mais frequência em rocha sedimentar, porque os sedimentos cobrem o resto antes que ele se desfaça por completo. Fósseis de camadas diferentes podem pertencer a períodos diferentes da história da Terra.",
    ],
    [
        mc("Rocha ígnea se forma quando:", ["o magma esfria e endurece.", "só a areia é peneirada.", "o alimento é digerido.", "a água evapora no copo."], "A", "Ígnea, ou magmática, vem do magma solidificado."),
        mc("Granito e basalto são rochas:", ["ígneas.", "sempre sedimentares com fóssil.", "feitas só de sal.", "que nascem no estômago."], "A", "As duas se formam pelo resfriamento do magma."),
        mc("Rocha sedimentar se forma por:", ["depósito e compactação de sedimentos.", "resfriamento imediato do magma, apenas.", "digestão.", "rotação da Terra."], "A", "Os sedimentos se acumulam em camadas."),
        mc("Arenito e calcário são exemplos de rocha:", ["sedimentar.", "sempre metamórfica.", "que não existe na natureza.", "formada só por ar."], "A", "As duas se formam a partir de sedimentos."),
        mc("Rocha metamórfica surge quando outra rocha:", ["muda por calor e pressão.", "é apenas lavada com água.", "é comida.", "vira sombra."], "A", "Metamorfismo é transformação."),
        mc("O mármore pode se formar a partir do:", ["calcário.", "ar.", "suco gástrico.", "petróleo, sem calor."], "A", "O calcário, sob calor e pressão, pode virar mármore."),
        mc("Fóssil é:", ["resto ou marca de ser vivo antigo.", "qualquer pedra de hoje.", "um órgão.", "uma mistura homogênea."], "A", "O fóssil guarda evidência de vida antiga."),
        mc("Fósseis são mais comuns em rocha:", ["sedimentar.", "que acabou de sair do vulcão, ainda líquida.", "formada só por metal.", "que nunca teve camadas."], "A", "Os sedimentos podem cobrir e preservar o resto."),
        ab("Por que fósseis de camadas diferentes podem ser de períodos diferentes?", "Porque as camadas se formam em tempos diferentes. A camada de baixo costuma ser mais antiga.", "A resposta deve ligar camada e tempo geológico."),
        ab("Cite os três tipos de rocha e diga como cada um se forma, em poucas palavras.", "Ígnea: magma esfriado. Sedimentar: sedimentos compactados. Metamórfica: rocha transformada por calor e pressão.", "Os três tipos e as três origens precisam aparecer."),
    ],
    "rochas.png",
))

ASSUNTOS.append(topico(
    "organizacao",
    "5. Níveis de organização dos seres vivos",
    [
        "O corpo de um ser vivo multicelular não é um bloco único. Ele se organiza em níveis, do menor para o maior.",
        "A célula é a unidade da vida. Células parecidas, trabalhando juntas, formam um tecido. O tecido muscular e o tecido nervoso são exemplos.",
        "Tecidos diferentes formam um órgão. O estômago, o pulmão e o cérebro são órgãos. Órgãos que trabalham juntos em uma função formam um sistema, como o digestório, o respiratório e o nervoso.",
        "O organismo é o ser vivo inteiro, com todos os sistemas funcionando ao mesmo tempo. Nenhum sistema trabalha sozinho. O respiratório pega oxigênio, e outras partes do corpo usam esse oxigênio. O nervoso coordena muitas dessas ações.",
    ],
    [
        mc("A unidade básica da vida é:", ["a célula.", "o planeta.", "a rocha.", "a mistura."], "A", "Os seres vivos são formados por células."),
        mc("Um tecido é:", ["um conjunto de células parecidas com função comum.", "um único átomo.", "uma rocha sedimentar.", "um tipo de sombra."], "A", "O tecido junta células que trabalham juntas."),
        mc("O estômago é um:", ["órgão.", "átomo.", "tipo de rocha.", "gnômon."], "A", "O órgão é formado por tecidos e tem função própria."),
        mc("Um sistema é:", ["um conjunto de órgãos que trabalham juntos.", "uma única célula isolada.", "somente uma mistura de água e sal.", "uma sombra."], "A", "O sistema reúne órgãos em uma função maior."),
        mc("A ordem, do menor para o maior, é:", ["célula, tecido, órgão, sistema, organismo.", "organismo, célula, rocha.", "sistema, átomo, sombra.", "órgão, mistura, planeta."], "A", "Cada nível é formado pelo nível anterior."),
        mc("O organismo é:", ["o ser vivo inteiro, com os sistemas funcionando juntos.", "somente uma célula sem função.", "somente um osso.", "uma rocha."], "A", "O organismo é o nível mais amplo do corpo."),
        mc("Os sistemas do corpo:", ["trabalham juntos.", "funcionam sem nenhuma relação.", "existem só nas rochas.", "não fazem parte do organismo."], "A", "A vida depende da integração dos sistemas."),
        ab("Explique, em uma frase, o que é um sistema do corpo.", "É um conjunto de órgãos que trabalham juntos para realizar uma função.", "A resposta deve falar de órgãos e de função comum."),
        mc("Olhar um modelo do corpo ajuda a concluir que o organismo é:", ["um arranjo de sistemas em vários níveis.", "uma única peça sem partes.", "somente uma mistura.", "somente uma sombra."], "A", "A ilustração mostra níveis e sistemas ao mesmo tempo."),
        ab("Dê um exemplo de dois sistemas que precisam um do outro.", "Exemplo: o respiratório pega oxigênio, e o corpo usa esse oxigênio nas células. O nervoso coordena a respiração.", "A resposta deve mostrar sistemas trabalhando juntos."),
    ],
    "niveis.png",
))

ASSUNTOS.append(topico(
    "digestorio",
    "6. Sistema digestório",
    [
        "O sistema digestório transforma o alimento em partes menores, para o corpo aproveitar os nutrientes. Ele também elimina o que não foi aproveitado.",
        "O caminho começa na boca. Os dentes cortam e trituram. A saliva umedece e começa a digestão de parte do alimento. A língua ajuda a engolir. O alimento passa pela faringe e desce pelo esôfago até o estômago.",
        "No estômago, o alimento é misturado e atacado pelo suco gástrico. Depois segue para o intestino delgado, onde a digestão se completa e a maior parte dos nutrientes é absorvida. O fígado, a vesícula e o pâncreas ajudam nesse trabalho.",
        "No intestino grosso, a água é absorvida e o resto forma as fezes, eliminadas pelo reto e pelo ânus. Digestão mecânica é a quebra física, como mastigar. Digestão química é a ação de sucos e enzimas.",
    ],
    [
        mc("A função principal do sistema digestório é:", ["digerir o alimento e aproveitar nutrientes.", "trocar gases nos pulmões.", "formar rochas.", "medir a sombra."], "A", "O sistema digestório cuida do alimento."),
        mc("A digestão começa:", ["na boca.", "somente no ânus.", "no pulmão.", "no cérebro, sem alimento."], "A", "Dentes e saliva iniciam o processo."),
        mc("O esôfago leva o alimento:", ["da faringe ao estômago.", "do pulmão ao nariz.", "do cérebro ao olho.", "da rocha ao fóssil."], "A", "O esôfago é o tubo até o estômago."),
        mc("No estômago, o alimento:", ["é misturado e sofre ação do suco gástrico.", "vira oxigênio.", "vira rocha.", "não sofre nenhuma mudança."], "A", "O estômago faz digestão mecânica e química."),
        mc("A maior parte dos nutrientes é absorvida no:", ["intestino delgado.", "esôfago, apenas.", "nariz.", "gnômon."], "A", "O intestino delgado é o principal local de absorção."),
        mc("O intestino grosso:", ["absorve água e forma as fezes.", "mastiga o alimento.", "produz a sombra.", "filtra o ar do nariz."], "A", "O que não foi aproveitado segue para a eliminação."),
        mc("Fígado, vesícula e pâncreas:", ["ajudam na digestão.", "são ossos do braço.", "formam a sombra.", "são tipos de rocha."], "A", "Esses órgãos auxiliam o tubo digestório."),
        ab("Qual é a diferença entre digestão mecânica e digestão química?", "A mecânica quebra o alimento fisicamente, como na mastigação. A química usa sucos e enzimas para transformar o alimento.", "As duas ideias precisam aparecer."),
        mc("Mastigar é exemplo de digestão:", ["mecânica.", "somente química.", "respiratória.", "nervosa apenas."], "A", "Os dentes quebram o alimento em pedaços menores."),
        ab("Cite, em ordem, quatro partes do caminho do alimento.", "Boca, esôfago, estômago e intestino delgado. Também vale incluir faringe, intestino grosso, reto e ânus na ordem certa.", "A ordem do caminho precisa estar correta."),
    ],
    "digestao.png",
))

ASSUNTOS.append(topico(
    "respiratorio",
    "7. Sistema respiratório",
    [
        "O sistema respiratório leva ar até os pulmões e faz a troca de gases. O corpo recebe oxigênio e elimina gás carbônico.",
        "O ar entra pelo nariz ou pela boca. No nariz, pelos e muco ajudam a filtrar e umedecer o ar. Depois o ar passa pela faringe, pela laringe e pela traqueia. A traqueia se divide em brônquios, que entram nos pulmões.",
        "Dentro dos pulmões, os brônquios se ramificam até os alvéolos. Nos alvéolos, o oxigênio passa para o sangue e o gás carbônico passa do sangue para o ar. Por isso a troca de gases acontece ali.",
        "Inspirar é puxar o ar. Expirar é soltar o ar. O diafragma, um músculo abaixo dos pulmões, ajuda esses movimentos. O sistema respiratório trabalha com o sangue, que leva o oxigênio às células.",
    ],
    [
        mc("A função principal do sistema respiratório é:", ["fazer a troca de gases.", "digerir o alimento.", "formar fóssil.", "separar areia e sal."], "A", "O corpo recebe oxigênio e elimina gás carbônico."),
        mc("O ar entra no corpo:", ["pelo nariz ou pela boca.", "somente pelo estômago.", "somente pelo ânus.", "pela sombra."], "A", "As duas entradas levam ar às vias respiratórias."),
        mc("No nariz, pelos e muco:", ["ajudam a filtrar e umedecer o ar.", "digerem a comida.", "formam rocha.", "medem a hora."], "A", "O nariz prepara o ar antes de ele seguir."),
        mc("A traqueia:", ["leva o ar em direção aos pulmões.", "absorve nutrientes do alimento.", "é um tipo de rocha.", "projeta sombra."], "A", "A traqueia é um tubo das vias respiratórias."),
        mc("A troca de gases acontece principalmente:", ["nos alvéolos.", "no esôfago.", "no intestino grosso.", "no gnômon."], "A", "Nos alvéolos, oxigênio e gás carbônico passam entre o ar e o sangue."),
        mc("Inspirar é:", ["puxar o ar.", "soltar o ar.", "engolir comida.", "formar sombra."], "A", "Na inspiração, o ar entra."),
        mc("Expirar é:", ["soltar o ar.", "puxar o ar.", "mastigar.", "filtrar areia."], "A", "Na expiração, o ar sai e leva gás carbônico."),
        ab("O que entra no sangue e o que sai do sangue nos alvéolos?", "O oxigênio entra no sangue. O gás carbônico sai do sangue para o ar.", "A resposta deve nomear os dois gases."),
        mc("O diafragma ajuda:", ["os movimentos de inspirar e expirar.", "a mastigação.", "a formação do mármore.", "a destilação do petróleo."], "A", "Esse músculo participa da respiração."),
        ab("Por que o sistema respiratório precisa do sangue?", "Porque o sangue leva o oxigênio dos pulmões até as células e traz o gás carbônico de volta.", "A resposta deve ligar respiração e transporte dos gases."),
    ],
))

ASSUNTOS.append(topico(
    "nervoso",
    "8. Sistema nervoso",
    [
        "O sistema nervoso recebe informações, interpreta o que acontece e coordena respostas. Ele permite sentir, pensar, lembrar e movimentar o corpo.",
        "A célula principal é o neurônio. Os neurônios transmitem mensagens chamadas impulsos nervosos. O encéfalo, que inclui o cérebro, fica protegido pelo crânio. A medula espinhal fica dentro da coluna.",
        "O sistema nervoso central é formado pelo encéfalo e pela medula. O sistema nervoso periférico é formado pelos nervos, que levam e trazem mensagens pelo corpo.",
        "Há ações voluntárias, como pegar um lápis, e ações involuntárias, como o controle de muitos batimentos e da digestão. O reflexo é uma resposta rápida, muitas vezes coordenada pela medula, como tirar a mão de algo quente. Os órgãos dos sentidos enviam informações ao sistema nervoso.",
    ],
    [
        mc("O sistema nervoso:", ["recebe informações e coordena respostas.", "digere o alimento sozinho.", "forma rocha sedimentar.", "separa água e óleo."], "A", "Ele é o sistema de controle e comunicação do corpo."),
        mc("A célula principal do sistema nervoso é o:", ["neurônio.", "glóbulo de areia.", "alvéolo, apenas.", "mineral do granito."], "A", "O neurônio transmite o impulso nervoso."),
        mc("O sistema nervoso central é formado por:", ["encéfalo e medula espinhal.", "estômago e intestino.", "nariz e traqueia.", "rocha e fóssil."], "A", "Essas duas partes comandam e integram as mensagens."),
        mc("Os nervos fazem parte do sistema nervoso:", ["periférico.", "digestório.", "respiratório apenas.", "das rochas."], "A", "Os nervos ligam o centro do sistema ao resto do corpo."),
        mc("Pegar um lápis de propósito é uma ação:", ["voluntária.", "sempre involuntária.", "de uma rocha.", "de uma mistura."], "A", "A pessoa decide realizar o movimento."),
        mc("Tirar a mão de uma panela quente, sem pensar antes, é:", ["um reflexo.", "digestão química.", "translação.", "filtração."], "A", "O reflexo é uma resposta rápida de proteção."),
        mc("Os órgãos dos sentidos:", ["enviam informações ao sistema nervoso.", "formam o magma.", "separam petróleo.", "não têm relação com o cérebro."], "A", "Olho, ouvido, pele e outros sentidos captam estímulos."),
        ab("Qual é a diferença entre sistema nervoso central e periférico?", "O central é formado pelo encéfalo e pela medula. O periférico é formado pelos nervos.", "As duas partes precisam ser nomeadas."),
        mc("O cérebro fica protegido:", ["pelo crânio.", "pelo estômago.", "pelo arenito.", "pelo filtro de papel."], "A", "O crânio é a caixa óssea da cabeça."),
        ab("Por que o sistema nervoso é importante para os outros sistemas?", "Porque ele coordena ações do corpo, como respirar, mover-se e responder ao ambiente.", "A resposta deve falar de coordenação."),
    ],
))

ASSUNTOS.append(topico(
    "substancias",
    "9. Substâncias simples e compostas",
    [
        "Tudo o que tem massa e ocupa lugar é matéria. A matéria pode ser formada por substâncias. Substância é um material com composição definida.",
        "Substância simples é formada por um único elemento químico. O gás oxigênio, o gás nitrogênio, o ferro e o ouro são exemplos. O oxigênio que respiramos é substância simples, mesmo sendo formado por moléculas com dois átomos do mesmo elemento.",
        "Substância composta é formada por dois ou mais elementos combinados. A água é formada por hidrogênio e oxigênio. O sal de cozinha é formado por sódio e cloro. O gás carbônico é formado por carbono e oxigênio.",
        "Não se deve confundir substância com mistura. Na substância, a composição é definida. Na mistura, duas ou mais substâncias estão juntas e cada uma mantém sua identidade.",
    ],
    [
        mc("Substância simples é formada por:", ["um único elemento químico.", "dois ou mais elementos sempre.", "somente misturas de areia.", "somente órgãos."], "A", "O critério é o número de elementos."),
        mc("O gás oxigênio é substância:", ["simples.", "composta, porque tem dois átomos de elementos diferentes.", "heterogênea como água e óleo.", "rocha."], "A", "Os dois átomos são do mesmo elemento, o oxigênio."),
        mc("Ferro e ouro são exemplos de:", ["substâncias simples.", "misturas de água e óleo.", "órgãos.", "sombras."], "A", "Cada um é formado por um só elemento."),
        mc("Substância composta é formada por:", ["dois ou mais elementos combinados.", "um único elemento, sempre.", "somente ar sem composição.", "somente sombra."], "A", "Água, sal e gás carbônico são compostos."),
        mc("A água é substância composta porque é formada por:", ["hidrogênio e oxigênio.", "somente ferro.", "somente areia.", "somente um elemento."], "A", "Há dois elementos combinados."),
        mc("O sal de cozinha é:", ["substância composta.", "substância simples, porque parece um pó só.", "órgão do corpo.", "movimento da Terra."], "A", "O sal de cozinha reúne sódio e cloro."),
        mc("O gás carbônico é:", ["substância composta.", "substância simples.", "mistura heterogênea de pedras.", "um neurônio."], "A", "Ele é formado por carbono e oxigênio."),
        ab("Dê um exemplo de substância simples e um de substância composta.", "Simples: oxigênio, ferro ou ouro. Composta: água, sal ou gás carbônico.", "Os dois exemplos precisam estar classificados."),
        mc("Água com sal é:", ["mistura, não uma substância só.", "substância simples.", "um órgão.", "um fóssil."], "A", "Água e sal mantêm suas identidades na mistura."),
        ab("Por que o gás oxigênio é simples, mesmo tendo moléculas com dois átomos?", "Porque os dois átomos são do mesmo elemento.", "O que define a substância simples é o tipo de elemento, não a quantidade de átomos."),
    ],
))

ASSUNTOS.append(topico(
    "misturas",
    "10. Misturas homogêneas e heterogêneas",
    [
        "Mistura é a união de duas ou mais substâncias. Cada substância continua sendo ela mesma. Água com sal é mistura. Água pura, sozinha, não é mistura de duas substâncias.",
        "Mistura homogênea tem aspecto uniforme. Não se distinguem partes diferentes a olho nu. Ela tem uma fase. Água com sal, água com açúcar, vinagre e o ar são exemplos. A mistura homogênea também pode ser chamada de solução.",
        "Mistura heterogênea mostra duas ou mais fases. Água com óleo, água com areia e granito são exemplos. No granito, os grãos diferentes podem ser vistos.",
        "Algumas misturas enganam. O leite parece uniforme, mas no microscópio mostra partes diferentes. Por isso o leite é classificado como heterogêneo. O sangue também é heterogêneo. Para classificar, observa-se se há uma fase ou mais de uma.",
    ],
    [
        mc("Mistura é:", ["a união de duas ou mais substâncias.", "sempre uma substância simples.", "somente um órgão.", "somente uma sombra."], "A", "Na mistura, as substâncias ficam juntas sem virar uma substância nova, quando não há reação."),
        mc("Mistura homogênea:", ["tem aspecto uniforme e uma fase.", "mostra várias fases a olho nu.", "é sempre água com óleo.", "é sempre areia com pedra."], "A", "Homogêneo quer dizer aspecto igual."),
        mc("Água com sal bem dissolvido é mistura:", ["homogênea.", "heterogênea, com fases visíveis.", "de rochas.", "de órgãos."], "A", "O sal dissolvido forma uma solução uniforme."),
        mc("Água com óleo é mistura:", ["heterogênea.", "homogênea, sem fases.", "substância simples.", "tecido do corpo."], "A", "Óleo e água formam fases diferentes."),
        mc("Água com areia é mistura:", ["heterogênea.", "homogênea.", "substância simples.", "impulso nervoso."], "A", "A areia não se dissolve e forma outra fase."),
        mc("O ar que respiramos é, em geral, mistura:", ["homogênea.", "heterogênea como água e óleo.", "uma rocha.", "um órgão."], "A", "Os gases do ar formam uma mistura uniforme."),
        mc("O granito é mistura:", ["heterogênea.", "homogênea, porque é sólido.", "substância simples.", "gás carbônico puro."], "A", "Os minerais diferentes podem ser distinguidos."),
        ab("Classifique água e sal e água e óleo. Explique a diferença.", "Água e sal é homogênea, com uma fase. Água e óleo é heterogênea, com fases diferentes.", "A classificação e o motivo precisam aparecer."),
        mc("O leite é classificado como heterogêneo porque:", ["no microscópio mostra partes diferentes.", "é uma substância simples.", "não tem nenhuma partícula.", "é uma rocha."], "A", "A olho nu ele engana, mas não tem uma única fase real."),
        ab("O vinagre parece uma coisa só. Ele é homogêneo ou heterogêneo? Por quê?", "Homogêneo, porque tem aspecto uniforme e uma fase.", "A aparência uniforme indica mistura homogênea."),
    ],
))

ASSUNTOS.append(topico(
    "transformacoes",
    "11. Transformações químicas",
    [
        "Transformação física muda o estado, a forma ou o tamanho, mas não forma substância nova. Derreter gelo, amassar papel e dissolver açúcar são transformações físicas. O açúcar continua sendo açúcar.",
        "Transformação química forma substâncias novas, diferentes das que foram misturadas. Os materiais iniciais são reagentes. O que se forma são produtos.",
        "Há pistas de transformação química: liberação de gás, mudança de cor, mudança de cheiro, formação de sólido, luz, calor ou frio. Uma pista sozinha nem sempre basta, mas ajuda a investigar.",
        "Vinagre com bicarbonato de sódio solta bolhas de gás. Isso é evidência de reação química. Assar um bolo também é transformação química: a massa crua vira um alimento novo. Queimar papel forma cinza e fumaça. Não se deve provar nem misturar produtos desconhecidos.",
    ],
    [
        mc("Transformação química:", ["forma substâncias novas.", "nunca muda os materiais.", "é só derreter gelo.", "é só rasgar papel."], "A", "O produto é diferente do material inicial."),
        mc("Dissolver açúcar na água é transformação:", ["física.", "química, porque o açúcar deixa de existir.", "de rotação.", "de um órgão."], "A", "O açúcar continua açúcar, apenas dissolvido."),
        mc("Derreter gelo é transformação:", ["física.", "química, porque surge uma substância nova.", "digestão.", "fóssil."], "A", "A água mudou de estado, mas continua água."),
        mc("Vinagre com bicarbonato solta bolhas. Isso é evidência de:", ["transformação química.", "mistura que não mudou nada.", "rocha ígnea.", "sombra do gnômon."], "A", "O gás formado é produto diferente dos materiais iniciais."),
        mc("Assar a massa do bolo é transformação:", ["química.", "física, porque a massa continua crua.", "somente de forma, sem substância nova.", "de um nervo."], "A", "O bolo assado não é a mesma coisa que a massa crua."),
        mc("Queimar papel forma cinza e fumaça. Isso indica:", ["transformação química.", "transformação só física.", "mistura homogênea que não reagiu.", "reflexo nervoso."], "A", "Surgem materiais diferentes do papel."),
        mc("Uma pista de transformação química pode ser:", ["liberação de gás ou mudança de cor.", "somente mudar o copo de lugar.", "somente cortar o papel sem reação.", "somente olhar a sombra."], "A", "Essas mudanças sugerem substância nova."),
        ab("Por que vinagre com bicarbonato é exemplo de transformação química?", "Porque surgem produtos diferentes, e as bolhas mostram a formação de gás.", "A resposta deve falar de produto novo ou de evidência."),
        mc("Amassar uma folha de papel é transformação:", ["física.", "química, porque o papel vira outra substância.", "respiração.", "formação de mármore."], "A", "O papel continua papel, só mudou de forma."),
        ab("Dê um exemplo de transformação física e um de transformação química.", "Física: derreter gelo ou dissolver açúcar. Química: bolo assado, papel queimado ou vinagre com bicarbonato.", "Os dois exemplos precisam estar classificados."),
    ],
))

ASSUNTOS.append(topico(
    "separacao",
    "12. Separação de misturas",
    [
        "Separar uma mistura é escolher o método de acordo com o tipo de material. Mistura heterogênea costuma ser mais fácil de separar, porque as fases já estão diferentes.",
        "Catação separa à mão, como na escolha do feijão. Ventilação usa o vento para levar a parte leve, como a casca do arroz. Peneiração separa grãos de tamanhos diferentes. Separação magnética usa ímã para tirar materiais de ferro.",
        "Decantação deixa o material mais pesado assentar, como areia na água, ou separa líquidos que não se misturam, como água e óleo. Filtração usa um filtro: o café coado é um exemplo. Dissolução fracionada separa areia e sal: a água dissolve o sal, e a areia fica.",
        "Evaporação separa o sal da água do mar: a água vira vapor e o sal fica. Destilação simples pode separar a água de um sólido dissolvido, com evaporação e condensação. Destilação fracionada separa líquidos com temperaturas de ebulição diferentes, como no petróleo. O método certo depende do que se quer separar.",
    ],
    [
        mc("Catação é usada para:", ["separar à mão, como no feijão.", "separar gases do ar por destilação fracionada.", "digerir o alimento.", "medir a sombra."], "A", "A catação escolhe os pedaços um a um."),
        mc("Ventilação separa:", ["a parte leve da parte pesada, com o vento.", "somente líquidos iguais.", "somente gases dissolvidos.", "órgãos do corpo."], "A", "A casca do arroz pode ser levada pelo vento."),
        mc("Peneiração separa sólidos:", ["de tamanhos diferentes.", "que são sempre líquidos.", "que são gases.", "que são sombras."], "A", "A peneira deixa passar o que é menor."),
        mc("O ímã é usado na:", ["separação magnética.", "digestão.", "rotação.", "formação de tecido."], "A", "O ímã atrai materiais como o ferro."),
        mc("Areia e água podem ser separadas por:", ["decantação e filtração.", "somente catação de feijão.", "somente sombra.", "somente mastigação."], "A", "A areia assenta e pode ficar retida no filtro."),
        mc("Água e óleo podem ser separados por:", ["decantação.", "ímã, porque óleo é ferro.", "peneira de areia grossa, apenas.", "mastigação."], "A", "Os dois líquidos formam fases e podem ser separados."),
        mc("Para obter sal da água do mar, usa-se:", ["evaporação.", "ímã.", "catação de feijão.", "reflexo."], "A", "A água evapora e o sal permanece."),
        mc("A destilação fracionada do petróleo separa:", ["líquidos com temperaturas de ebulição diferentes.", "somente pedras iguais.", "somente feijões.", "somente sombras."], "A", "Cada parte do petróleo ferve em uma faixa de temperatura."),
        ab("Como separar areia e sal?", "Coloca-se água para dissolver o sal. Filtra-se a areia. Depois, evapora-se a água para recuperar o sal.", "A resposta deve usar dissolução, filtração e evaporação, ou explicar o mesmo caminho."),
        ab("Por que o método de separação depende da mistura?", "Porque cada mistura tem materiais diferentes. O que serve para areia e água não é o mesmo que serve para ferro e areia ou para o petróleo.", "A resposta deve dizer que o método depende das propriedades dos materiais."),
    ],
))
