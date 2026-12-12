# -*- coding: utf-8 -*-
"""Simulado de Português do 8º ano: 200 questões."""

import random

SIMULADO = []


def add(assunto, items):
    for enun, alts, gab in items:
        SIMULADO.append({"enunciado": enun, "alts": alts, "gab": gab, "assunto": assunto})


add("Interpretação textual e inferência", [
    ("Inferir é:", ["deduzir informação implícita a partir de pistas do texto.", "copiar a primeira frase.", "ignorar o contexto.", "responder só pelo título."], "A"),
    ("A inferência precisa:", ["apoiar-se em pistas do texto.", "contradizer o texto.", "dispensar a leitura.", "valer mais do que qualquer pista."], "A"),
    ("“João acorda antes do sol, pega dois ônibus lotados e ainda sorri.” Infere-se:", ["que ele enfrenta a rotina sem perder a esperança.", "que ele não trabalha.", "que os ônibus estão vazios.", "que ele desistiu de tudo."], "A"),
    ("No texto de João, o sorriso contrasta com:", ["a rotina cansativa.", "um dia de folga sem ônibus.", "a ausência de trabalho.", "uma festa sem cansaço."], "A"),
    ("Personagem simbólico pode representar:", ["a luta de um grupo social.", "apenas uma regra de acento.", "um objeto sem sentido.", "uma conjunção."], "A"),
    ("“Marina guarda o troco para o caderno da irmã.” Infere-se:", ["cuidado e renúncia.", "descaso com a irmã.", "que ela não precisa estudar.", "que o caderno já foi comprado por outra pessoa, sem pista."], "A"),
    ("Compreensão literal localiza:", ["o que está explícito.", "somente o que o leitor inventa.", "apenas a opinião sem texto.", "uma conclusão sem pista."], "A"),
    ("“A sala silenciou e ninguém olhou o professor.” Infere-se:", ["constrangimento ou recusa de falar.", "comemoração ruidosa.", "que a sala estava vazia, necessariamente.", "que todos responderam juntos."], "A"),
    ("“Mesmo machucado, terminou a corrida.” Infere-se:", ["persistência.", "desistência antes da largada.", "cancelamento da prova.", "que ele não correu."], "A"),
    ("Alternativa que contradiz o texto:", ["não serve como inferência.", "é sempre a melhor.", "vale se for curta.", "substitui a leitura."], "A"),
    ("“Releu o bilhete e guardou-o.” Infere-se que o bilhete:", ["é importante para ele.", "não foi lido.", "foi rasgado na hora.", "não existe."], "A"),
    ("Observar a postura emocional ajuda a:", ["inferir como o personagem enfrenta o que o texto mostra.", "apagar os fatos.", "dispensar o texto.", "contar sílabas."], "A"),
    ("“Apertou o casaco, mas não pediu para voltar.” Infere-se:", ["frio e continuidade.", "calor e volta imediata.", "que ela não estava ali.", "que o casaco foi tirado."], "A"),
    ("“O homem da enxada”, em canção, pode simbolizar:", ["o trabalhador do campo.", "somente uma vírgula.", "um pronome.", "uma preposição."], "A"),
    ("“Sorriu, embora as mãos tremessem.” Infere-se:", ["nervosismo contido.", "calma total, sem tremor.", "ausência de plateia, necessariamente.", "que o sorriso apaga o tremor do texto."], "A"),
    ("Antes das alternativas, convém:", ["ler o texto inteiro.", "marcar a primeira sem ler.", "ignorar palavras de contraste.", "ler só o título."], "A"),
    ("“A tela ficou acesa até tarde.” Pode-se inferir:", ["que o sono foi adiado.", "que a pessoa dormiu cedo, com certeza.", "que não havia tela.", "que a luz do texto não importa."], "A"),
    ("Pista e conclusão devem:", ["combinar entre si.", "ser independentes do texto.", "contradizer-se sempre.", "dispensar releitura."], "A"),
    ("Informação implícita:", ["não aparece dita com todas as letras.", "está sempre copiada no título.", "não pode ser deduzida.", "é só a data."], "A"),
    ("Leitura global evita:", ["conclusão precipitada.", "a compreensão.", "o uso de pistas.", "a interpretação."], "A"),
])

add("Oração subordinada substantiva subjetiva", [
    ("A subjetiva exerce função de:", ["sujeito da oração principal.", "objeto direto.", "vocativo.", "adjunto adverbial de lugar."], "A"),
    ("“É preciso que todos colaborem.” A oração com que é:", ["subjetiva.", "adversativa.", "causal.", "adjetiva."], "A"),
    ("Conjunções integrantes comuns:", ["que e se.", "mas e porém.", "e e nem.", "quando e onde, só de tempo e lugar."], "A"),
    ("“É necessário estudar.” A oração é:", ["reduzida de infinitivo.", "desenvolvida com que.", "coordenada.", "sem verbo."], "A"),
    ("Desenvolvida de “É preciso estudar”:", ["É preciso que estudemos.", "É preciso estudar, porque.", "Estudar é, mas preciso.", "É preciso estudando."], "A"),
    ("“É fundamental que tenhamos paciência.” A oração com que é:", ["subjetiva.", "explicativa.", "adversativa.", "adjetiva restritiva."], "A"),
    ("O sujeito de “é bom” em “É bom que você descanse” é:", ["que você descanse.", "você, sozinho.", "bom.", "que, sozinho."], "A"),
    ("Em “é preciso”, o verbo:", ["fica no singular.", "vai para o plural são preciso.", "desaparece.", "vira imperativo."], "A"),
    ("Trocar a oração por “isso” testa:", ["se ela ocupa lugar de nome, como sujeito.", "se a frase não tem verbo.", "a regência do relativo.", "o plural do adjetivo."], "A"),
    ("“Convém chegar cedo.” Desenvolvida:", ["Convém que cheguemos cedo.", "Convém chegar, mas cedo.", "Chegar convém porque.", "Convém chegando."], "A"),
    ("“Parece que vai chover.” A oração é:", ["subjetiva.", "objeto direto.", "adversativa.", "vocativo."], "A"),
    ("Ao desenvolver a reduzida, o verbo costuma ir ao:", ["subjuntivo.", "infinitivo, sem mudança.", "particípio apenas.", "gerúndio obrigatório."], "A"),
    ("“É certo que o prazo termina hoje.” Há:", ["oração subjetiva.", "só período simples.", "oração adversativa.", "adjunto adnominal."], "A"),
    ("Que, em “Convém que a porta fique fechada”, é:", ["conjunção integrante.", "pronome relativo de porta.", "preposição.", "artigo."], "A"),
    ("Subordinada depende:", ["da oração principal.", "de nenhuma outra oração.", "apenas da vírgula.", "do título."], "A"),
    ("“É urgente que o aviso seja lido.” Classificação:", ["subjetiva.", "causal.", "adversativa.", "explicativa."], "A"),
    ("“É bom revisar.” Mantém o sentido:", ["É bom que revisemos.", "Revisar porque é bom, como causa.", "É bom, mas revisar.", "O texto revisa que."], "A"),
    ("“É possível que eles venham.” Venham está no:", ["subjuntivo.", "infinitivo.", "particípio.", "imperativo."], "A"),
    ("“É proibido fumar aqui.” A oração reduzida é:", ["subjetiva.", "adversativa.", "causal desenvolvida.", "explicativa com porque."], "A"),
    ("Expressões que costumam pedir subjetiva:", ["é preciso, é necessário, convém.", "mas, porém, contudo.", "quando e enquanto.", "ali e lá."], "A"),
])

add("Orações causais e explicativas", [
    ("“Não saí porque choveu.” A oração com porque é:", ["causal.", "explicativa de ordem.", "adversativa.", "subjetiva."], "A"),
    ("“Entre, porque vai chover.” A oração é:", ["explicativa.", "causal de fato já ocorrido do mesmo modo.", "adversativa.", "adjetiva."], "A"),
    ("Causal indica:", ["o motivo real do fato.", "oposição.", "soma.", "lugar."], "A"),
    ("Explicativa costuma justificar:", ["ordem, pedido ou suposição.", "o sujeito da principal.", "somente tempo.", "um adjetivo."], "A"),
    ("“Hoje valorizo cada conquista, porque enfrentei derrotas.” Classificação:", ["causal.", "explicativa com imperativo.", "adversativa.", "subjetiva."], "A"),
    ("“Feche a porta, porque está frio.” A segunda oração:", ["explica a ordem.", "é o sujeito.", "marca oposição.", "é objeto direto."], "A"),
    ("“Ele faltou porque estava doente.” A doença é:", ["causa da falta.", "ordem.", "oposição.", "sujeito de faltou."], "A"),
    ("Explicativa:", ["Não grite, porque o bebê dorme.", "Não saí porque choveu.", "Saí quando parou.", "O livro que li."], "A"),
    ("“Já que você terminou, guarde o material.” A oração inicial é:", ["causal.", "adversativa.", "subjetiva.", "adjetiva."], "A"),
    ("A diferença entre os dois usos depende:", ["da relação de sentido.", "só do tamanho.", "da palavra mas.", "do número de adjetivos."], "A"),
    ("“Não demore, que o ônibus vem.” Classificação:", ["explicativa.", "causal de fato narrado.", "adversativa.", "subjetiva."], "A"),
    ("“O chão está molhado porque choveu.” Classificação:", ["causal.", "explicativa com ordem.", "adversativa.", "subjetiva."], "A"),
    ("“Estude, pois a prova é amanhã.” Pois:", ["explica o conselho.", "é sujeito.", "marca oposição.", "é adjunto."], "A"),
    ("Na causal, a principal traz:", ["o fato ou a consequência.", "só um vocativo.", "uma lista sem verbo.", "apenas o título."], "A"),
    ("“Visto que o sinal fechou, os carros pararam.” Classificação:", ["causal.", "adversativa.", "explicativa de ordem.", "subjetiva."], "A"),
    ("Par correto:", ["Não saí porque choveu: causal. Entre, porque vai chover: explicativa.", "As duas são adversativas.", "As duas são subjetivas.", "A primeira é explicativa e a segunda causal."], "A"),
    ("“Uma vez que o prazo acabou, não aceitaremos trabalhos.” Classificação:", ["causal.", "adversativa.", "adjetiva.", "subjetiva."], "A"),
    ("“Talvez ela não venha, porque não confirmou.” A segunda:", ["justifica a suposição.", "é objeto direto.", "marca oposição.", "não se relaciona."], "A"),
    ("Para distinguir os usos de porque, pergunte:", ["se há causa de um fato ou justificativa de ordem, pedido ou suposição.", "só se a frase é longa.", "se há adjetivo plural.", "se a palavra abre o caderno."], "A"),
    ("“O menino não foi à escola porque estava com febre.” A febre é:", ["causa da falta.", "ordem para faltar.", "oposição.", "sujeito."], "A"),
])

add("Complemento nominal e adjunto adnominal", [
    ("Complemento nominal completa:", ["substantivo abstrato, adjetivo ou advérbio.", "somente verbo transitivo direto.", "conjunção.", "interjeição."], "A"),
    ("Adjunto adnominal:", ["caracteriza ou especifica substantivo.", "é sempre o sujeito.", "só existe com verbo de ligação.", "substitui o verbo."], "A"),
    ("“Certeza de que vencerei.” O termo é:", ["complemento nominal.", "objeto direto sem preposição.", "sujeito.", "vocativo."], "A"),
    ("“O sabor do bolo.” Do bolo é:", ["adjunto adnominal.", "complemento nominal passivo de bolo.", "objeto indireto.", "sujeito."], "A"),
    ("“Necessidade de apoio.” De apoio é:", ["complemento nominal.", "adjunto, porque apoio pratica a necessidade.", "sujeito.", "verbo."], "A"),
    ("“Caderno de história.” De história é:", ["adjunto adnominal.", "complemento nominal de caderno concreto.", "objeto indireto.", "predicativo."], "A"),
    ("“Fiel aos amigos.” Aos amigos é:", ["complemento nominal do adjetivo.", "adjunto de ela.", "objeto direto.", "sujeito."], "A"),
    ("“Casa de madeira.” De madeira é:", ["adjunto adnominal de matéria.", "complemento de foi.", "objeto indireto.", "predicativo."], "A"),
    ("“Medo de altura.” De altura é:", ["complemento nominal.", "adjunto de agente.", "sujeito.", "verbo."], "A"),
    ("“Livro do aluno.” Do aluno indica posse e é:", ["adjunto adnominal.", "complemento passivo.", "objeto direto.", "predicativo."], "A"),
    ("“Leitura da carta.” Da carta é complemento nominal porque:", ["a carta é lida, sentido passivo.", "a carta pratica a leitura.", "carta é verbo.", "não há preposição."], "A"),
    ("“Destruição da ponte.” Da ponte é:", ["complemento nominal.", "adjunto de agente.", "sujeito.", "verbo."], "A"),
    ("“Chegada do trem.” Do trem é:", ["adjunto adnominal, agente.", "complemento passivo.", "objeto direto.", "sujeito de atrasou."], "A"),
    ("“Longe de casa.” De casa completa:", ["o advérbio e é complemento nominal.", "o sujeito.", "o verbo como objeto direto.", "uma conjunção."], "A"),
    ("“Caderno de desenho.” De desenho é:", ["adjunto adnominal.", "complemento de comprei.", "sujeito.", "predicativo."], "A"),
    ("“Confiança no grupo.” No grupo é:", ["complemento nominal.", "adjunto de matéria.", "sujeito.", "verbo."], "A"),
    ("“Resposta do professor.” Do professor, como agente, é:", ["adjunto adnominal.", "complemento passivo.", "objeto indireto.", "sujeito."], "A"),
    ("Termo que é adjunto:", ["a capa do livro.", "necessidade de ajuda.", "medo do escuro.", "fiel ao combinado."], "A"),
    ("Sentido passivo do complemento nominal:", ["o termo recebe a ação do nome.", "o termo sempre pratica a ação.", "não há preposição.", "o termo é o verbo."], "A"),
    ("Para separar CN e AA, veja se o termo:", ["completa um nome ou apenas o caracteriza.", "está colorido.", "tem ponto final.", "aparece em tirinha."], "A"),
])

add("Formação de palavras e humor", [
    ("Festa → festeiro é:", ["derivação sufixal.", "só prefixal.", "justaposição.", "abreviação."], "A"),
    ("Feliz → infelizmente é:", ["derivação prefixal e sufixal.", "só sufixal.", "só prefixal.", "primitiva."], "A"),
    ("Sufixo vem:", ["depois do radical.", "antes do radical.", "no lugar do verbo.", "entre frases."], "A"),
    ("Carnaval → carnavalesco é:", ["derivação sufixal.", "prefixal.", "redução.", "sigla."], "A"),
    ("Feliz → infeliz é:", ["derivação prefixal.", "sufixal.", "composição.", "onomatopeia."], "A"),
    ("Neologismo é:", ["palavra nova.", "palavra que nunca muda.", "erro de digitação apenas.", "regra de pontuação."], "A"),
    ("Descarnavalize gera humor porque:", ["inventa um verbo de tirar a alegria da festa.", "é primitiva.", "é conjunção.", "é pronome relativo."], "A"),
    ("Desfazer é:", ["derivação prefixal.", "sufixal.", "composição com hífen.", "sigla."], "A"),
    ("Felizmente é:", ["sufixal.", "prefixal.", "prefixal e sufixal.", "regressiva."], "A"),
    ("Pedra → pedreiro é:", ["sufixal.", "prefixal.", "abreviação.", "empréstimo sem mudança."], "A"),
    ("Neologismo bem formado:", ["usa regras da língua para sentido novo.", "não pode ter afixo.", "é frase sem verbo.", "apaga o humor."], "A"),
    ("Incapaz nega capaz por:", ["prefixo in-.", "sufixo aumentativo.", "conjunção.", "pronome."], "A"),
    ("Carnavalescos nomeia:", ["pessoas ligadas ao carnaval.", "verbo no imperativo.", "preposição.", "advérbio."], "A"),
    ("Primeiro passo da análise:", ["achar a origem e o acréscimo.", "contar vírgulas.", "ignorar prefixo.", "trocar o verbo sem analisar."], "A"),
    ("Prefixo vem:", ["antes do radical.", "depois do radical.", "só no fim da frase.", "no lugar do sujeito."], "A"),
    ("Festejar, em relação a festa, é palavra:", ["derivada por sufixo.", "primitiva.", "sigla.", "abreviação."], "A"),
    ("O humor da palavra inventada depende:", ["da forma reconhecível e do sentido inesperado.", "de não haver radical.", "de não haver contexto.", "de ser artigo."], "A"),
    ("Des- em descarnavalize indica:", ["negação ou reversão, com efeito cômico.", "plural.", "tempo verbal apenas.", "gênero feminino."], "A"),
    ("-ize, em descarnavalize, ajuda a formar:", ["um verbo.", "um artigo.", "uma preposição.", "um numeral."], "A"),
    ("Palavra primitiva:", ["não deriva de outra da mesma língua, na análise escolar.", "sempre tem prefixo.", "sempre tem sufixo.", "é sempre neologismo."], "A"),
])

add("Regência e pronome relativo", [
    ("Se o verbo pede preposição, ela fica:", ["antes do relativo.", "depois do ponto.", "só no título.", "nunca, na norma-padrão."], "A"),
    ("Norma-padrão de “o livro que eu gostei”:", ["o livro de que eu gostei.", "o livro que eu gostei.", "o livro por eu gostei.", "o livro cujo eu gostei."], "A"),
    ("“A ajuda ___ preciso.” Forma adequada:", ["de que", "que", "por que", "cujo"], "A"),
    ("“O filme ___ assisti”, no sentido de ver:", ["a que", "que", "de que", "cuja"], "A"),
    ("“A pessoa ___ confio.” Forma adequada:", ["em quem", "que", "de quem", "cujo"], "A"),
    ("“A cidade ___ moro.” Forma correta:", ["em que", "que, na norma-padrão", "por que", "cujo"], "A"),
    ("“O livro do qual gostei” equivale a:", ["o livro de que gostei.", "o livro que gostei.", "o livro cujo gostei.", "o livro onde gostei."], "A"),
    ("Pelo qual contrai:", ["por + o qual.", "de + o qual.", "em + o qual.", "a + o qual."], "A"),
    ("“Tudo que passou”, com passar por, corrige-se para:", ["tudo por que passou.", "tudo que passou, sem preposição.", "tudo cujo passou.", "tudo onde passou."], "A"),
    ("Que relativo:", ["retoma antecedente e não varia.", "é sempre integrante.", "nunca inicia oração.", "substitui a preposição."], "A"),
    ("“O assunto que mais preciso” corrige-se para:", ["o assunto de que mais preciso.", "o assunto que mais preciso.", "o assunto cujo preciso.", "o assunto onde preciso."], "A"),
    ("“Os amigos ___ viajei.” Forma adequada:", ["com quem", "que", "de quem", "cujo"], "A"),
    ("“A rua ___ passei.” Forma adequada:", ["por que", "que", "de que", "cuja"], "A"),
    ("Cujo indica:", ["posse.", "lugar.", "tempo.", "causa."], "A"),
    ("Onde relativo retoma:", ["lugar.", "posse.", "pessoa, sempre.", "causa."], "A"),
    ("Frase de acordo com a norma:", ["o problema de que falei.", "o problema que falei, nesse sentido.", "o problema cujo falei.", "o problema onde falei, sem lugar."], "A"),
    ("“A música que gosto” é desvio porque:", ["gostar pede de.", "gostar não pede preposição.", "música não pode ser antecedente.", "que nunca é relativo."], "A"),
    ("“O cargo a que aspira” está correto porque:", ["aspirar, no sentido de desejar, pede a.", "aspirar nunca pede preposição.", "que substitui a preposição.", "não há relativo."], "A"),
    ("A dica “passar por algo” mostra:", ["a preposição antes do relativo.", "que não há pronome.", "que a frase é pergunta.", "que o verbo sai."], "A"),
    ("Antes de usar só que, verifique:", ["se o verbo pede preposição.", "se há adjetivo.", "se está em itálico.", "se há exclamação."], "A"),
])

add("Predicação e transitividade verbal", [
    ("VTD pede complemento:", ["sem preposição obrigatória.", "sempre com de.", "só depois de verbo de ligação.", "sem relação com o verbo."], "A"),
    ("“Dezembro desenha novos caminhos.” Desenha é:", ["VTD.", "intransitivo.", "de ligação.", "VTI."], "A"),
    ("Objeto direto responde a:", ["o quê? ou quem?", "onde?, sempre.", "de quem?, sempre com preposição.", "quando o verbo não tem sentido."], "A"),
    ("“Preciso de ajuda.” O verbo é:", ["VTI.", "VTD.", "intransitivo.", "de ligação."], "A"),
    ("“O bebê dormiu.” O verbo é:", ["intransitivo.", "VTD.", "VTI.", "de ligação."], "A"),
    ("“A sala estava silenciosa.” Estava é:", ["de ligação.", "VTD.", "VTI.", "intransitivo de ação."], "A"),
    ("“Entregou o livro à colega.” O verbo é:", ["transitivo direto e indireto.", "intransitivo.", "de ligação.", "só VTI."], "A"),
    ("“Gosto de música.” De música é:", ["objeto indireto.", "objeto direto.", "predicativo.", "vocativo."], "A"),
    ("“Apague as mágoas.” As mágoas é:", ["objeto direto.", "objeto indireto.", "sujeito.", "adjunto adverbial."], "A"),
    ("“Obedecem às regras.” O verbo é:", ["VTI.", "VTD.", "intransitivo.", "de ligação."], "A"),
    ("“Ilumine nossos dias.” O verbo é:", ["VTD.", "intransitivo.", "de ligação.", "VTI."], "A"),
    ("Verbo de ligação:", ["liga o sujeito a uma característica.", "pede sempre objeto direto.", "pede sempre objeto indireto.", "não aparece no predicado nominal."], "A"),
    ("“Traga paz.” Paz é:", ["objeto direto.", "objeto indireto.", "sujeito.", "predicativo."], "A"),
    ("“Confio em você.” O verbo é:", ["VTI.", "VTD.", "intransitivo.", "de ligação."], "A"),
    ("“Assistir ao filme”, na norma-padrão, é:", ["VTI.", "intransitivo.", "de ligação.", "VTD sem preposição."], "A"),
    ("“Explicou a regra aos alunos.” Os complementos são:", ["objeto direto e objeto indireto.", "dois sujeitos.", "dois predicativos.", "dois vocativos."], "A"),
    ("“Correram no parque.” Correram é:", ["intransitivo.", "VTD.", "de ligação.", "VTI."], "A"),
    ("“Maria parece cansada.” Cansada é:", ["predicativo do sujeito.", "objeto direto.", "objeto indireto.", "sujeito."], "A"),
    ("No verso do ano novo, traga, apague e ilumine são:", ["VTD.", "intransitivos.", "de ligação.", "VTI."], "A"),
    ("Para classificar a transitividade, localize:", ["o verbo e o complemento.", "só os adjetivos.", "só a preposição, sem o verbo.", "as sílabas."], "A"),
])

add("Linguagem verbal e não verbal em tirinhas", [
    ("Linguagem verbal na tirinha é:", ["texto de balões e legendas.", "só a expressão do rosto.", "só o cenário.", "o número da página."], "A"),
    ("Linguagem não verbal inclui:", ["gesto, postura, expressão e cenário.", "só a vírgula.", "só o título.", "a regra de regência."], "A"),
    ("Humor da tirinha do equilíbrio nasce:", ["do contraste entre a fala confiante e a queda.", "da concordância entre fala e cena.", "de uma regra de crase.", "de um objeto direto."], "A"),
    ("“Sou um gênio do equilíbrio” e a queda formam:", ["ironia.", "confirmação da fala.", "ausência de humor.", "apenas linguagem verbal."], "A"),
    ("Na tirinha do atraso, a fala “nunca me atraso” contrasta com:", ["o relógio depois da hora.", "a pontualidade confirmada.", "a ausência de ação.", "um balão vazio."], "A"),
    ("Quebra de expectativa é:", ["o desfecho que contraria o que a fala fazia esperar.", "a repetição da mesma ideia.", "a falta de imagem.", "uma regra de acento."], "A"),
    ("Na biblioteca, o grito “que silêncio” é cômico porque:", ["contradiz o pedido de silêncio.", "confirma o silêncio.", "não há linguagem verbal.", "o cenário não tem placa."], "A"),
    ("A previsão de sol seguida de chuva mostra:", ["contraste entre fala e imagem.", "confirmação da previsão.", "ausência de cenário.", "só linguagem verbal."], "A"),
    ("Ler só o primeiro balão é insuficiente porque:", ["o desfecho visual pode mudar o sentido.", "a imagem nunca importa.", "a tirinha não tem sequência.", "o humor está só no título."], "A"),
    ("Linguagem mista combina:", ["palavras e imagens.", "somente números.", "somente contas.", "nenhuma leitura."], "A"),
    ("“Estou calmo” com mãos tremendo sugere:", ["que o corpo desmente a fala.", "calma real.", "ausência de não verbal.", "que a fala deve ser ignorada sempre."], "A"),
    ("A placa de silêncio funciona como:", ["cenário que participa do sentido.", "objeto direto.", "conjunção.", "sujeito do verbo."], "A"),
    ("A ordem dos quadrinhos importa porque:", ["o sentido se constrói na sequência.", "cada quadro é independente sempre.", "o último nunca altera a leitura.", "não há sequência."], "A"),
    ("Expressão de surpresa é:", ["linguagem não verbal.", "conjunção integrante.", "objeto indireto.", "regra de crase."], "A"),
    ("Leitura completa exige:", ["palavras, imagens e a relação entre elas.", "só a última palavra.", "só o nome do autor.", "ignorar as expressões."], "A"),
    ("Ironia ocorre quando:", ["o sentido contraria o que se afirma à primeira vista.", "fala e imagem dizem o mesmo, sem contraste.", "não há personagem.", "o texto é lista de verbos."], "A"),
    ("O relógio às 7:00, na tirinha do atraso,", ["prepara o contraste com o horário final.", "prova atraso desde o início.", "substitui a fala.", "indica falta de cenário."], "A"),
    ("“Cadê o sol?” reforça:", ["a quebra da previsão.", "que a previsão estava certa.", "que não há humor.", "que não há linguagem verbal."], "A"),
    ("Postura corporal pode:", ["informar o que a fala não diz.", "substituir sempre a leitura.", "apagar o balão.", "ser ignorada na tirinha."], "A"),
    ("Cruzar balão e imagem é a dica para:", ["entender humor e ironia da tirinha.", "classificar complemento nominal.", "achar o objeto direto.", "separar sílabas."], "A"),
])

add("Orações coordenadas adversativas", [
    ("Adversativa expressa:", ["oposição ou ressalva.", "só soma.", "só causa.", "só tempo."], "A"),
    ("Conjunção adversativa:", ["porém.", "e.", "porque.", "que integrante."], "A"),
    ("“Somos dedicados, mas podemos melhorar.” Mas introduz:", ["ressalva.", "causa.", "sujeito.", "lugar."], "A"),
    ("“Choveu, mas fomos ao parque.” Relação:", ["adversidade.", "adição.", "explicação de ordem.", "comparação."], "A"),
    ("No entanto pode equivaler a:", ["mas.", "e.", "porque.", "quando."], "A"),
    ("“Estudou e passou.” E marca:", ["adição.", "oposição.", "causa.", "condição."], "A"),
    ("Frase adversativa:", ["Queria sair, porém choveu.", "Queria sair e saiu.", "Saiu porque o tempo abriu.", "Saiu quando parou."], "A"),
    ("Orações coordenadas são:", ["independentes.", "sempre sujeito.", "sempre sem verbo.", "sempre reduzidas."], "A"),
    ("“O treino foi cansativo, contudo trouxe resultados.” Contudo marca:", ["adversidade.", "causa.", "adição.", "tempo."], "A"),
    ("“Texto claro, no entanto há trecho confuso.” No entanto marca:", ["ressalva.", "causa.", "adição simples.", "tempo."], "A"),
    ("“Não venceu, mas lutou.” A segunda oração:", ["contrasta com a derrota.", "é a causa da derrota.", "é o sujeito.", "soma sem contraste."], "A"),
    ("Contudo é:", ["conjunção adversativa.", "artigo.", "preposição.", "pronome reto."], "A"),
    ("Par correto:", ["e = adição; mas = adversidade.", "e = adversidade; mas = adição.", "mas = causa; porque = oposição.", "porém = tempo."], "A"),
    ("“Tentou; entretanto, não conseguiu.” Entretanto indica:", ["oposição.", "causa.", "lugar.", "posse."], "A"),
    ("Quebra de expectativa na adversativa:", ["a segunda ideia não confirma a expectativa.", "as ideias são iguais.", "não há conectivo.", "o verbo some."], "A"),
    ("“Dia frio, todavia brincaram.” Relação:", ["oposição.", "causa.", "adição.", "tempo."], "A"),
    ("Portanto marca:", ["conclusão.", "adversidade.", "adição.", "explicação de ordem."], "A"),
    ("No exemplo do treino, o resultado positivo:", ["opõe-se ao cansaço, sem apagá-lo.", "é a causa do cansaço.", "anula o treino.", "é só soma com e."], "A"),
    ("Antes de classificar, pergunte se a segunda oração:", ["soma, opõe, explica ou conclui.", "tem muitas letras.", "tem adjetivo no título.", "é tirinha, sempre."], "A"),
    ("“Estudou bastante, porém não revisou.” Porém liga:", ["ideias em contraste.", "causa e consequência.", "sujeito e verbo.", "adjetivo e substantivo."], "A"),
])

add("Predicativo do sujeito e adjunto adnominal", [
    ("Predicativo do sujeito:", ["caracteriza o sujeito com verbo de ligação.", "fica sempre colado ao nome, sem verbo.", "é o verbo de ação.", "substitui o sujeito."], "A"),
    ("Adjunto adnominal:", ["liga-se diretamente ao substantivo.", "só aparece depois de estar.", "é objeto indireto.", "não pode ser adjetivo."], "A"),
    ("“Os alunos estão felizes.” Felizes é:", ["predicativo.", "adjunto adnominal.", "objeto direto.", "sujeito."], "A"),
    ("“Alunos felizes estudam mais.” Felizes é:", ["adjunto adnominal.", "predicativo.", "objeto indireto.", "vocativo."], "A"),
    ("Verbos de ligação frequentes:", ["ser, estar, parecer, ficar.", "correr, pular, dormir.", "ler e escrever, sempre.", "trazer e apagar, como ação."], "A"),
    ("“A sopa ficou fria.” Fria é:", ["predicativo.", "adjunto de ficou.", "objeto direto.", "sujeito."], "A"),
    ("“Comprei uma sopa fria.” Fria é:", ["adjunto adnominal.", "predicativo.", "sujeito.", "objeto indireto."], "A"),
    ("“A menina parece animada.” Animada é:", ["predicativo.", "adjunto.", "objeto direto.", "sujeito."], "A"),
    ("“A menina animada chegou.” Animada é:", ["adjunto adnominal.", "predicativo.", "objeto indireto.", "verbo."], "A"),
    ("“Os viajantes parecem tranquilos.” Tranquilos é:", ["predicativo.", "adjunto.", "objeto direto.", "sujeito."], "A"),
    ("“Viajantes tranquilos aproveitam o passeio.” Tranquilos é:", ["adjunto adnominal.", "predicativo.", "objeto indireto.", "sujeito."], "A"),
    ("Núcleo do predicado nominal:", ["o predicativo.", "o objeto direto.", "o adjunto de lugar.", "a conjunção."], "A"),
    ("“Este livro é interessante.” Interessante é:", ["predicativo.", "adjunto de é.", "objeto direto.", "sujeito."], "A"),
    ("“Li um livro interessante.” Interessante é:", ["adjunto adnominal.", "predicativo.", "sujeito.", "objeto indireto."], "A"),
    ("A função do adjetivo depende:", ["da relação com o nome e do verbo de ligação.", "só do gênero.", "do número de vírgulas.", "do tamanho da palavra."], "A"),
    ("Sujeito de “Os viajantes parecem tranquilos”:", ["os viajantes.", "tranquilos.", "parecem.", "o passeio."], "A"),
    ("“A sala silenciosa impressionou.” Silenciosa é:", ["adjunto adnominal.", "predicativo.", "objeto direto.", "sujeito."], "A"),
    ("“A sala estava silenciosa.” Silenciosa é:", ["predicativo.", "adjunto.", "objeto direto.", "sujeito."], "A"),
    ("Sem verbo de ligação intermediando, o adjetivo junto ao nome tende a ser:", ["adjunto adnominal.", "sempre predicativo.", "objeto indireto.", "conjunção."], "A"),
    ("Para não confundir as funções, identifique primeiro:", ["o verbo.", "só o artigo.", "a última letra.", "o número da página."], "A"),
])


def _espalhar():
    letras = "ABCD"
    rng = random.Random(8)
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


if len(SIMULADO) != 200:
    raise SystemExit(f"simulado tem {len(SIMULADO)}")
_espalhar()
