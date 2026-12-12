# -*- coding: utf-8 -*-
"""Simulado final: 200 questões de Língua Portuguesa, 6º ano."""

def q(enunciado, alts, gab, assunto):
    return {"enunciado": enunciado, "alts": alts, "gab": gab, "assunto": assunto}

SIMULADO = []

def add(assunto, items):
    for enun, alts, gab in items:
        SIMULADO.append(q(enun, alts, gab, assunto))

add("Adjetivos e suas flexões", [
("O adjetivo serve para:", ["nomear o ser.", "caracterizar o substantivo.", "indicar só a ação.", "substituir o verbo."], "B"),
("Em “A noite estava fria.”, o adjetivo é:", ["noite.", "estava.", "fria.", "a."], "C"),
("O adjetivo concorda com o substantivo em:", ["tempo e modo.", "gênero e número.", "apenas pessoa.", "apenas conjugação."], "B"),
("A concordância correta é:", ["as casas antigo.", "as casas antigas.", "os casa antigas.", "a casas antiga."], "B"),
("Feliz é adjetivo uniforme porque:", ["vira feliza no feminino.", "não muda do masculino para o feminino.", "não caracteriza nome.", "só existe no plural."], "B"),
("O plural de blusa azul-clara é:", ["blusas azuis-claras.", "blusas azul-claras.", "blusas azuis-clara.", "blusa azuis-claras."], "B"),
("O plural usual de camisa verde-oliva é:", ["camisas verdes-olivas.", "camisas verde-oliva.", "camisas verde-olivas.", "camisa verdes."], "B"),
("“Lia é tão alta quanto Ana.” O grau é:", ["superlativo absoluto.", "comparativo de igualdade.", "comparativo de inferioridade.", "superlativo relativo."], "B"),
("“Paulo é mais alto que Rui.” O grau é:", ["comparativo de superioridade.", "comparativo de igualdade.", "superlativo absoluto.", "grau sem comparação."], "A"),
("Altíssimo é:", ["comparativo.", "superlativo absoluto sintético.", "plural de alto.", "substantivo."], "B"),
("“A prova estava muito fácil.” O grau é:", ["superlativo absoluto analítico.", "comparativo de inferioridade.", "superlativo relativo.", "comparativo de igualdade."], "A"),
("“Esta é a menos difícil das provas.” O grau é:", ["comparativo de igualdade.", "superlativo relativo de inferioridade.", "superlativo absoluto sintético.", "comparativo de superioridade."], "B"),
("Assinale o adjetivo.", ["correr", "alegria", "alegre", "alegremente"], "C"),
("Em “os cadernos novos”, novos está no:", ["feminino singular.", "masculino plural.", "feminino plural.", "masculino singular."], "B"),
("O comparativo de inferioridade aparece em:", ["tão fácil quanto.", "menos fácil que.", "facílimo.", "o mais fácil."], "B"),
("Em “Preciso falar com o responsável.”, responsável:", ["é sempre adjetivo.", "funciona como substantivo, porque nomeia a pessoa.", "é verbo.", "é artigo."], "B"),
("“Marina é a mais dedicada da sala.” O grau é:", ["comparativo de igualdade.", "superlativo relativo de superioridade.", "superlativo absoluto.", "comparativo de inferioridade."], "B"),
("Para flexionar o adjetivo, o primeiro passo é:", ["ignorar o substantivo.", "achar o substantivo e ver gênero e número.", "contar as vírgulas.", "trocar o adjetivo por verbo."], "B"),
])

add("Pronomes", [
("O pronome pessoal do caso reto funciona, em geral, como:", ["objeto depois de preposição.", "sujeito.", "vocativo.", "adjunto adverbial."], "B"),
("Assinale a série de pronomes retos.", ["me, te, se", "eu, tu, ele", "mim, ti, si", "meu, teu, seu"], "B"),
("Em “Lia saiu. Ela voltou tarde.”, ela:", ["é pronome oblíquo.", "retoma Lia.", "indica a pessoa que fala.", "é possessivo."], "B"),
("A forma adequada é:", ["Este recado é para eu.", "Este recado é para mim.", "Este recado é para me.", "Este recado é para lhe."], "B"),
("Você pede verbo na:", ["1ª pessoa.", "2ª pessoa, como tu.", "3ª pessoa.", "1ª pessoa do plural."], "C"),
("Depois de preposição, usa-se pronome oblíquo:", ["átono, como me.", "tônico, como mim.", "reto, como eu, em qualquer caso.", "possessivo."], "B"),
("Em “Este caderno é meu.”, este é pronome:", ["pessoal.", "demonstrativo.", "indefinido.", "interrogativo."], "B"),
("Aquele indica, em geral:", ["algo perto de quem fala.", "algo perto de quem ouve.", "algo longe dos dois interlocutores.", "posse."], "C"),
("Esse, essa e isso indicam, no espaço:", ["o que está com quem fala.", "o que está perto de quem ouve.", "o que está longe dos dois.", "uma pergunta."], "B"),
("O possessivo concorda com:", ["quem possui, sempre no masculino.", "o substantivo possuído.", "o verbo apenas.", "a pontuação."], "B"),
("Em “Nossa sala está limpa.”, nossa é:", ["artigo.", "pronome possessivo.", "verbo.", "numeral."], "B"),
("Meu indica posse de:", ["tu.", "eu.", "ele, obrigatoriamente.", "vocês, apenas."], "B"),
("“Alguém esqueceu a mochila.” Alguém é pronome:", ["pessoal.", "demonstrativo.", "indefinido.", "interrogativo."], "C"),
("Ninguém, tudo e nada são pronomes:", ["demonstrativos.", "indefinidos.", "pessoais retos.", "numerais."], "B"),
("Em “Qual é o seu nome?”, qual é:", ["possessivo.", "demonstrativo.", "interrogativo.", "artigo."], "C"),
("Quem, que, qual e quanto, quando abrem pergunta, são:", ["artigos.", "pronomes interrogativos.", "verbos.", "advérbios de modo apenas."], "B"),
("Em “Meu caderno sumiu.”, meu:", ["substitui o verbo.", "acompanha o substantivo caderno.", "é sujeito oculto.", "é pontuação."], "B"),
("O pronome pode:", ["apenas conjugar verbo.", "substituir ou acompanhar o substantivo.", "existir só no plural.", "marcar só o acento."], "B"),
("“Não sei quantos faltam.” Quantos é:", ["possessivo.", "interrogativo em pergunta indireta.", "artigo.", "demonstrativo de distância."], "B"),
("Quando o possuidor de seu não fica claro, o texto deve:", ["apagar o substantivo.", "repetir o nome para evitar ambiguidade.", "trocar seu por artigo.", "usar só vírgula."], "B"),
])

add("Sinônimos e antônimos", [
("Sinônimos são palavras de sentido:", ["contrário.", "semelhante.", "sempre idêntico em qualquer frase.", "igual na grafia."], "B"),
("Antônimos são palavras de sentido:", ["semelhante.", "contrário.", "igual.", "apenas técnico."], "B"),
("Um sinônimo de veloz é:", ["lento.", "rápido.", "pesado.", "parado."], "B"),
("Um antônimo de entrar é:", ["penetrar.", "sair.", "chegar.", "voltar para dentro."], "B"),
("Um antônimo de claro, falando da noite, é:", ["luminoso.", "escuro.", "bonito.", "curto."], "B"),
("Assinale o par de sinônimos.", ["subir / descer", "iniciar / começar", "abrir / fechar", "alegre / triste"], "B"),
("Assinale o par de antônimos.", ["casa / moradia", "gentil / grosseiro", "feliz / contente", "rápido / veloz"], "B"),
("O antônimo de possível com prefixo é:", ["despossível.", "impossível.", "reposível.", "possívelmente."], "B"),
("O antônimo de correto com prefixo é:", ["descorreto.", "incorreto.", "recorreto.", "correteza."], "B"),
("Desaparecer é antônimo de aparecer porque:", ["as palavras são sinônimas.", "o prefixo des- indica sentido contrário.", "aparecer é substantivo.", "não há relação."], "B"),
("Lar e casa são sinônimos, mas a troca nem sempre cabe porque:", ["têm grafia igual.", "lar costuma sugerir família e afeto.", "casa é antônimo de lar.", "lar só existe no plural."], "B"),
("Um sinônimo de enorme é:", ["mínimo.", "imenso.", "estreito.", "baixo."], "B"),
("Um antônimo de generoso, nesse sentido, é:", ["bondoso.", "egoísta.", "alegre.", "amigo."], "B"),
("Começo e início são:", ["antônimos.", "sinônimos.", "homônimos perfeitos apenas.", "parônimos obrigatórios."], "B"),
("Na frase “A prova foi fácil.”, um sinônimo de fácil é:", ["difícil.", "simples.", "longa.", "errada."], "B"),
("Certa, no sentido de acertada, opõe-se a:", ["correta.", "errada.", "clara.", "breve."], "B"),
("O contrário de ligar é:", ["religar.", "desligar.", "ligar novamente.", "conexão."], "B"),
("Para escolher um sinônimo, o estudante deve:", ["trocar a palavra e reler a frase.", "escolher a palavra mais longa.", "ignorar o contexto.", "procurar só o antônimo."], "A"),
])

add("Homônimos e parônimos", [
("Homônimos perfeitos têm:", ["grafias diferentes e sentidos iguais.", "mesma grafia, mesmo som e sentidos diferentes.", "apenas sons parecidos.", "sentido contrário."], "B"),
("Manga da camisa e manga, a fruta, são:", ["parônimos.", "homônimos perfeitos.", "antônimos.", "sinônimos."], "B"),
("Cela e sela são:", ["homófonos.", "sinônimos.", "a mesma grafia.", "antônimos."], "A"),
("Colher, o talher, e colher, o verbo, são:", ["homógrafos.", "homófonos de grafias diferentes.", "parônimos.", "sinônimos."], "A"),
("Comprimento e cumprimento são:", ["homônimos perfeitos.", "parônimos.", "sinônimos.", "a mesma palavra."], "B"),
("O mecânico fez o ______ do carro.", ["concerto", "conserto", "conceito", "conselho"], "B"),
("A orquestra fez um belo ______.", ["conserto", "concerto", "concelho", "comprimento"], "B"),
("Qual é o ______ desta ponte?", ["cumprimento", "comprimento", "cumprimento, porque houve saudação", "complemento"], "B"),
("Depois do almoço, tirei uma ______.", ["cesta", "sexta", "sesta", "festa"], "C"),
("Imigrar significa:", ["sair do país.", "entrar em outro país para viver.", "viajar por um dia.", "mudar de sala."], "B"),
("A ______ do suspeito foi detalhada.", ["discrição", "descrição", "distinção", "discussão"], "B"),
("Tráfego refere-se a:", ["comércio ilegal.", "circulação de veículos.", "uma saudação.", "um acento."], "B"),
("Acento e assento são:", ["sinônimos.", "homófonos.", "antônimos.", "verbos."], "B"),
("O rapaz tirou o chapéu em ______.", ["comprimento", "cumprimento", "complemento", "comprido"], "B"),
("Cavalheiro é:", ["quem anda a cavalo.", "homem cortês.", "um tipo de sela.", "o dono do estábulo."], "B"),
("O pano ______ a água.", ["absolveu", "absorveu", "observou", "absolveu, porque perdoou a água"], "B"),
("Emigrar é:", ["entrar no país.", "sair do país de origem.", "ficar na mesma cidade.", "voltar no mesmo dia."], "B"),
("Parônimos são palavras:", ["iguais na escrita e no som.", "parecidas, mas não iguais, com sentidos diferentes.", "de sentido contrário apenas.", "sempre sinônimas."], "B"),
])

add("Acentuação gráfica", [
("A sílaba tônica é a sílaba:", ["mais fraca.", "pronunciada com mais força.", "sempre final.", "que nunca recebe acento."], "B"),
("Café é palavra:", ["paroxítona.", "oxítona.", "proparoxítona.", "monossílaba."], "B"),
("Caderno é palavra:", ["oxítona.", "paroxítona.", "proparoxítona.", "monossílaba."], "B"),
("Lâmpada é palavra:", ["oxítona.", "paroxítona.", "proparoxítona.", "monossílaba átona."], "C"),
("Toda proparoxítona:", ["fica sem acento.", "é acentuada.", "termina em l.", "é oxítona."], "B"),
("Qual palavra deve ser acentuada?", ["caju", "sofa", "funil", "aqui"], "B"),
("Fácil recebe acento por ser:", ["oxítona.", "paroxítona terminada em l.", "proparoxítona.", "monossílabo."], "B"),
("Pé recebe acento porque é:", ["paroxítona.", "monossílabo tônico terminado em e.", "proparoxítona.", "oxítona de três sílabas."], "B"),
("História recebe acento por ser paroxítona terminada em:", ["ditongo oral.", "l.", "nh.", "r."], "A"),
("Saída recebe acento porque:", ["é proparoxítona.", "o i tônico está em hiato e sozinho na sílaba.", "termina em ditongo aberto.", "é monossílabo."], "B"),
("Rainha não acentua o i porque:", ["é oxítona.", "o i vem antes de nh.", "é monossílabo.", "não tem sílaba tônica."], "B"),
("A forma atual é:", ["vôo", "voo", "ênjoo", "lêem"], "B"),
("No ditongo, as vogais:", ["ficam em sílabas diferentes.", "ficam na mesma sílaba.", "nunca aparecem juntas.", "são sempre consoantes."], "B"),
("No hiato, as vogais:", ["ficam na mesma sílaba.", "ficam em sílabas diferentes.", "formam sempre tritongo.", "desaparecem na fala."], "B"),
("Paraguai tem, na última sílaba:", ["hiato.", "tritongo.", "apenas uma vogal.", "encontro consonantal."], "B"),
("País recebe acento no i porque:", ["é proparoxítona.", "o i tônico forma hiato e vem seguido de s.", "termina em ditongo.", "é monossílabo."], "B"),
("Pôde, com acento, indica:", ["presente.", "pretérito perfeito.", "futuro.", "infinitivo."], "B"),
("A classificação em oxítona, paroxítona e proparoxítona depende:", ["só do acento gráfico.", "da posição da sílaba tônica.", "do número de letras.", "da primeira sílaba."], "B"),
])

add("Verbo: modos, formas nominais, pessoa e número", [
("O verbo se flexiona em:", ["apenas gênero.", "pessoa, número, tempo e modo.", "apenas grau.", "apenas artigo."], "B"),
("“Nós cantamos” está na:", ["1ª pessoa do singular.", "3ª pessoa do singular.", "1ª pessoa do plural.", "2ª pessoa do singular."], "C"),
("O infinitivo termina em:", ["-ar, -er ou -ir.", "somente -ando.", "-mente.", "-ção."], "A"),
("Verbo regular:", ["muda o radical em todas as pessoas.", "mantém o radical e segue o modelo.", "não se conjuga.", "existe só no infinitivo."], "B"),
("Qual verbo é irregular?", ["cantar", "correr", "trazer", "abrir"], "C"),
("O indicativo apresenta o fato como:", ["ordem.", "certo ou real.", "dúvida obrigatória.", "desejo apenas."], "B"),
("O subjuntivo apresenta, em geral:", ["certeza absoluta.", "dúvida, desejo ou hipótese.", "somente ordem.", "nome da ação."], "B"),
("O imperativo apresenta:", ["fato passado certo.", "ordem, pedido ou conselho.", "somente hipótese.", "substantivo."], "B"),
("“Talvez ela chegue.” O modo é:", ["indicativo.", "subjuntivo.", "imperativo.", "gerúndio."], "B"),
("“Feche a porta.” O modo é:", ["indicativo.", "subjuntivo de dúvida.", "imperativo.", "infinitivo."], "C"),
("Cantar, vender e partir estão no:", ["gerúndio.", "infinitivo.", "particípio.", "imperativo."], "B"),
("Cantando, vendendo e partindo estão no:", ["infinitivo.", "gerúndio.", "particípio.", "presente do indicativo."], "B"),
("Cantado e vendido estão no:", ["infinitivo.", "gerúndio.", "particípio.", "futuro."], "C"),
("O particípio de fazer é:", ["fazido.", "feito.", "fazendo.", "fazer."], "B"),
("Em “Vi as crianças brincando.”, brincando é:", ["infinitivo.", "gerúndio.", "particípio.", "imperativo."], "B"),
("“Eu faço” mostra que fazer é:", ["regular nessa forma.", "irregular nessa forma.", "substantivo.", "adjetivo."], "B"),
("Ser e ir são anômalos porque:", ["não têm infinitivo.", "mudam muito de radical.", "são sempre regulares.", "não indicam tempo."], "B"),
("A pessoa e o número do verbo aparecem, em grande parte:", ["só no acento.", "na terminação e no pronome que acompanha a forma.", "somente na vírgula.", "apenas no artigo."], "B"),
])

add("Tempos do modo indicativo", [
("O indicativo expressa fato:", ["apenas duvidoso.", "dado como certo ou real.", "sempre ordenado.", "sempre hipotético."], "B"),
("O indicativo tem:", ["três tempos.", "seis tempos.", "dois tempos.", "um tempo."], "B"),
("“Agora eu leio.” está no:", ["pretérito.", "presente.", "futuro.", "mais-que-perfeito."], "B"),
("“Ontem estudei.” está no:", ["presente.", "pretérito perfeito.", "futuro do pretérito.", "imperfeito."], "B"),
("“Quando criança, eu brincava.” Brincava está no:", ["pretérito perfeito.", "pretérito imperfeito.", "futuro.", "presente."], "B"),
("“A aula já começara.” está no:", ["presente.", "pretérito mais-que-perfeito.", "futuro do presente.", "imperfeito."], "B"),
("“Amanhã viajarei.” está no:", ["futuro do pretérito.", "futuro do presente.", "pretérito.", "presente."], "B"),
("“Ele disse que chegaria.” Chegaria está no:", ["futuro do presente.", "futuro do pretérito.", "presente.", "perfeito."], "B"),
("O pretérito imperfeito indica, com frequência:", ["fato futuro.", "hábito ou continuidade no passado.", "ordem.", "verdade só do futuro."], "B"),
("A forma composta de começara é:", ["começará", "tinha começado", "começaria", "começa"], "B"),
("“O Sol nasce a leste.” O presente indica:", ["fato de ontem.", "verdade permanente.", "ordem.", "hipótese."], "B"),
("A terminação típica de eu, no futuro do presente, é:", ["-va", "-rei", "-ria", "-ra"], "B"),
("O pretérito perfeito faz a narrativa:", ["parar no costume.", "avançar, porque a ação terminou.", "virar ordem.", "apagar o passado."], "B"),
("O pretérito imperfeito, no conto, costuma:", ["encerrar todas as ações.", "mostrar o que acontecia ou era costume.", "indicar só o futuro.", "substituir o ponto final."], "B"),
("“Tínhamos estudado” é:", ["futuro do presente.", "pretérito mais-que-perfeito composto.", "presente.", "imperativo."], "B"),
("Viajaria diferencia-se de viajarei porque:", ["as duas formas são presente.", "viajaria é futuro do pretérito.", "viajaria é presente.", "não há diferença."], "B"),
("Para identificar o tempo, o estudante observa:", ["somente o sujeito.", "a forma do verbo e as marcas de tempo.", "apenas a pontuação.", "somente as sílabas."], "B"),
("A troca de tempo verbal no texto:", ["nunca muda o sentido.", "muda o modo como o fato é apresentado.", "apaga o sujeito.", "serve só para o plural."], "B"),
])

add("Frase, oração, período e determinantes", [
("Frase é:", ["somente um verbo.", "enunciado de sentido completo.", "sempre período composto.", "palavra sem sentido."], "B"),
("Oração é unidade organizada em torno de:", ["adjetivo apenas.", "verbo ou locução verbal.", "vírgula.", "substantivo sem verbo."], "B"),
("“Silêncio!” é:", ["oração com verbo obrigatório.", "frase nominal.", "período composto.", "locução verbal."], "B"),
("Período simples tem:", ["duas orações.", "uma oração.", "nenhum verbo.", "apenas vírgulas."], "B"),
("Período composto tem:", ["uma oração.", "duas ou mais orações.", "somente frase nominal.", "sujeito sem verbo."], "B"),
("“Vou estudar à noite.” é simples porque:", ["há duas orações.", "vou estudar é uma locução verbal.", "não há verbo.", "há vírgula."], "B"),
("“Maria, minha amiga, trouxe o bolo.” é:", ["composto por causa das vírgulas.", "simples.", "composto porque há dois sujeitos.", "frase sem verbo."], "B"),
("Em “Cheguei, abri a janela e olhei a rua.” há:", ["uma oração.", "três orações.", "duas orações.", "nenhuma oração."], "B"),
("Para achar a oração, o estudante procura:", ["a vírgula.", "o verbo ou a locução verbal.", "o adjetivo apenas.", "o número de letras."], "B"),
("Determinante do substantivo é a palavra que:", ["substitui o ponto final.", "acompanha o nome e o precisa.", "sempre é verbo.", "apaga o substantivo."], "B"),
("Em “o livro”, o determinante é:", ["livro.", "o, artigo.", "um verbo.", "a vírgula."], "B"),
("Em “dois cadernos”, dois é:", ["artigo.", "numeral que indica quantidade.", "verbo.", "pronome pessoal reto."], "B"),
("Em “meu livro”, meu é:", ["artigo.", "pronome possessivo que determina o substantivo.", "numeral.", "verbo."], "B"),
("Em “este caderno”, este é:", ["artigo indefinido.", "pronome demonstrativo.", "numeral.", "conjunção."], "B"),
("Em “algum aluno”, algum é:", ["artigo definido.", "pronome indefinido.", "verbo.", "preposição."], "B"),
("A concordância correta é:", ["os menina estudiosos.", "os meninos estudiosos.", "a meninos estudiosa.", "as menino estudioso."], "B"),
("O artigo indefinido aparece em:", ["o livro.", "um livro.", "este livro.", "meu livro."], "B"),
("O período pode terminar com:", ["somente vírgula.", "ponto, interrogação ou exclamação.", "somente dois-pontos.", "apenas travessão."], "B"),
])

add("Período composto por coordenação", [
("Na coordenação, as orações são:", ["sempre dependentes.", "independentes.", "sem verbo.", "uma só oração."], "B"),
("Oração coordenada assindética:", ["começa sempre por mas.", "não traz conectivo.", "não tem verbo.", "é frase nominal."], "B"),
("“Cheguei, abri a janela e olhei.” As duas primeiras orações são:", ["subordinadas.", "coordenadas assindéticas.", "nominais.", "sem verbo."], "B"),
("A conjunção e indica relação:", ["adversativa.", "aditiva.", "alternativa.", "conclusiva."], "B"),
("A conjunção mas indica relação:", ["aditiva.", "adversativa.", "alternativa.", "explicativa apenas."], "B"),
("Antes de mas, a vírgula:", ["é proibida.", "é usada.", "substitui o verbo.", "apaga a oração."], "B"),
("“Leia ou peça ajuda.” A relação é:", ["aditiva.", "alternativa.", "conclusiva.", "explicativa."], "B"),
("“Não estudei, logo errei.” Logo introduz oração:", ["aditiva.", "conclusiva.", "alternativa.", "assindética."], "B"),
("“Saí quando a chuva parou.” O período é:", ["coordenado, só porque há dois verbos.", "subordinado, porque uma oração depende da outra.", "simples.", "nominal."], "B"),
("Assinale o período composto por coordenação.", ["A professora explicou a lição.", "A professora explicou a lição e os alunos anotaram.", "Quando explicou, os alunos anotaram.", "Silêncio!"], "B"),
("A oração coordenada sindética:", ["nunca tem verbo.", "é ligada por conjunção.", "não tem sentido.", "proíbe vírgula."], "B"),
("“Corri, pois estava atrasado.” Pois introduz, nesse uso:", ["soma.", "explicação.", "escolha.", "ordem."], "B"),
("A vírgula em “Entrei, sentei, abri o livro.”", ["cria os verbos.", "separa orações coordenadas sem conectivo.", "apaga o período.", "liga sujeito e verbo."], "B"),
("“Ou você revisa, ou deixa a dúvida.” Há relação:", ["aditiva.", "alternativa.", "conclusiva.", "de tempo."], "B"),
("Para reconhecer a coordenação, deve-se:", ["contar só vírgulas.", "ver se cada oração é independente.", "procurar só o sujeito.", "ignorar conjunções."], "B"),
("“Queria sair, mas a chuva começou.” Mas liga orações:", ["subordinadas sem verbo.", "coordenadas adversativas.", "nominais.", "sem sentido."], "B"),
("No 6º ano, a vírgula sem conectivo pode separar:", ["sílabas de uma palavra.", "orações coordenadas assindéticas.", "apenas letras.", "o artigo do substantivo sempre."], "B"),
("“Estudei e revisei.” O período é composto por:", ["subordinação, porque e indica dependência.", "coordenação.", "uma frase nominal.", "ausência de verbo."], "B"),
])

add("Pontuação", [
("A vírgula marca:", ["o fim absoluto do texto, sempre.", "pausa curta e separação de elementos.", "somente pergunta.", "somente emoção."], "B"),
("A enumeração correta é:", ["Comprei pão leite café.", "Comprei pão, leite, café e açúcar.", "Comprei, pão leite e café.", "Comprei pão, leite, café, e, açúcar."], "B"),
("Em “Pedro, feche a porta.”, a vírgula isola:", ["o verbo.", "o vocativo.", "o objeto.", "o sujeito oculto."], "B"),
("Na ordem direta, sujeito e verbo:", ["são separados por vírgula.", "não são separados por vírgula.", "exigem dois-pontos.", "exigem travessão."], "B"),
("“Ontem, visitamos o museu.” A vírgula isola:", ["o verbo.", "a expressão de tempo.", "o sujeito.", "o ponto."], "B"),
("Os dois-pontos em “Leve três itens: lápis, borracha e régua.” introduzem:", ["pergunta.", "enumeração.", "ordem sem lista.", "o fim do texto."], "B"),
("No diálogo, o travessão:", ["substitui todas as vírgulas.", "marca o início da fala.", "indica plural.", "apaga a exclamação."], "B"),
("“Que notícia boa!” A exclamação indica:", ["pergunta.", "emoção ou ênfase.", "enumeração.", "sujeito."], "B"),
("O vocativo bem pontuado está em:", ["João venha aqui.", "João, venha aqui.", "João venha, aqui.", "João venha aqui,"], "B"),
("“A professora avisou: a prova será sexta.” Os dois-pontos:", ["encerram o texto.", "anunciam o aviso.", "isolam vocativo.", "marcam pergunta."], "B"),
("A frase com exclamação de alerta é:", ["A aula terminou.", "Cuidado com o degrau!", "Onde está o caderno?", "Hoje é segunda."], "B"),
("Antes de mas:", ["nunca há vírgula.", "usa-se vírgula.", "usa-se só travessão.", "usa-se exclamação."], "B"),
("“Não, espere.” indica:", ["proibição de esperar.", "resposta negativa e, depois, ordem de esperar.", "pergunta.", "enumeração."], "B"),
("Depois da exclamação, a frase seguinte começa com:", ["minúscula.", "maiúscula.", "vírgula.", "travessão obrigatório."], "B"),
("A frase que pede ponto final é:", ["Socorro!", "Que dia bom!", "A reunião terminou às dez.", "Cuidado!"], "C"),
("“A menina perguntou: — Posso entrar?” usa:", ["vírgula no lugar dos dois-pontos.", "dois-pontos e travessão.", "somente ponto antes da fala.", "exclamação no lugar da pergunta."], "B"),
("A pontuação ajuda o leitor a:", ["ignorar o sentido.", "perceber pausas, listas, falas e emoções.", "contar sílabas.", "trocar todos os verbos."], "B"),
("Em “Na cidade, o trânsito parou.”, a vírgula separa:", ["o verbo do objeto.", "a expressão de lugar deslocada.", "dois sujeitos.", "a exclamação."], "B"),
])

add("Discurso direto, indireto e coesão", [
("Coesão referencial ocorre quando o texto:", ["repete o nome sem necessidade.", "retoma um nome por pronome ou expressão equivalente.", "apaga os verbos.", "usa só frases nominais."], "B"),
("Em “Caio pegou o livro e o guardou.”, o retoma:", ["Caio.", "o livro.", "a ação.", "o narrador."], "B"),
("O discurso direto apresenta:", ["a fala só relatada, sem marca.", "a fala do personagem, como foi dita.", "somente pensamento sem verbo.", "lista sem pontuação."], "B"),
("O discurso indireto:", ["repete a fala entre travessões.", "relata a fala pela voz do narrador.", "não pode ter verbo de dizer.", "usa sempre exclamação."], "B"),
("Assinale o discurso direto.", ["Paulo disse que chegaria cedo.", "Paulo disse: — Chegarei cedo.", "Paulo chegou cedo.", "A chegada de Paulo."], "B"),
("Assinale o discurso indireto.", ["— Chegarei cedo — disse Paulo.", "Paulo disse que chegaria cedo.", "Paulo disse: “Chegarei cedo.”", "— Chegarei cedo."], "B"),
("Ao passar “Chegarei cedo” para o indireto, o verbo fica, em geral:", ["chegarei.", "chegaria.", "chegar.", "chegando."], "B"),
("No discurso direto, o travessão:", ["separa sílabas.", "marca a fala do personagem.", "indica plural.", "substitui o sujeito."], "B"),
("“Lia disse que estava cansada.” O trecho está em:", ["discurso direto.", "discurso indireto.", "enumeração.", "frase nominal."], "B"),
("Em “Os alunos terminaram. Eles entregaram o caderno.”, eles:", ["apresenta personagem novo.", "retoma os alunos.", "é artigo.", "marca fala direta."], "B"),
("A passagem do direto para o indireto exige, com frequência:", ["manter o travessão.", "mudar pessoa e tempo e retirar a marca da fala.", "apagar o verbo de dizer.", "trocar o texto por lista."], "B"),
("“Ana perguntou se eu tinha visto o caderno.” Está em:", ["discurso direto.", "discurso indireto.", "frase nominal.", "enumeração."], "B"),
("Depois do verbo de dizer, no discurso direto, usa-se com frequência:", ["só vírgula e minúscula.", "dois-pontos.", "somente reticências.", "nenhum sinal."], "B"),
("Sinônimo ajuda a coesão porque:", ["sempre inverte o sentido.", "retoma a ideia com palavra de sentido semelhante.", "apaga o referente.", "substitui a pontuação."], "B"),
("“O menino gritou: — Socorro!” A fala está em:", ["discurso indireto.", "discurso direto.", "oração sem pontuação.", "futuro."], "B"),
("Bia disse ontem: “Estou feliz.” O relato adequado é:", ["Bia disse que estou feliz.", "Bia disse que estava feliz.", "Bia disse estou feliz, e isso já é indireto.", "Bia feliz que disse."], "B"),
("O pronome, para manter a coesão, deve:", ["retomar um termo identificável.", "aparecer sem referente possível.", "substituir todos os verbos.", "ser sempre interrogativo."], "A"),
("Homonímia no texto exige:", ["ignorar o contexto.", "ler a frase para saber qual sentido vale.", "trocar toda palavra pelo antônimo.", "apagar o pronome."], "B"),
])

def _espalhar_gabarito():
    import random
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

_espalhar_gabarito()
