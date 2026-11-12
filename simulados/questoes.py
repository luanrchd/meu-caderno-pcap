# -*- coding: utf-8 -*-
"""Banco de questões do Simulado-Palpite PC-AP 2026 (Oficial Investigador, estilo Cesgranrio).

Cada questão: n, tópico, P (estimativa, em %, de o tópico aparecer em ao menos
uma questão da disciplina na prova real), base (E edital, B banca, P policial,
C cargo), enunciado (HTML), 5 alternativas, gabarito e comentário.
"""

TEXTO_LP = [
    "Durante muito tempo, investigar um crime significou, sobretudo, ouvir pessoas e percorrer lugares. "
    "O bom investigador era aquele que conhecia as ruas, os apelidos e os silêncios de um bairro. Esse saber "
    "não perdeu valor, mas já não basta: hoje, boa parte da vida — e, portanto, boa parte dos delitos — "
    "acontece em telas, aplicativos e sistemas que registram cada movimento.",
    "Há quem veja nesse cenário a promessa de uma polícia infalível. Bastaria cruzar bancos de dados, e os "
    "culpados apareceriam como por encanto. A realidade é menos generosa. Dados não falam sozinhos: precisam "
    "ser coletados com método, preservados com rigor e interpretados com cautela. Uma planilha repleta de "
    "registros duplicados ou incompletos pode conduzir a conclusões tão equivocadas quanto um boato de esquina.",
    "Além disso, a abundância de informações cria um risco silencioso. Quanto mais fácil se torna vigiar, "
    "maior é a tentação de vigiar a todos, o tempo todo. Em uma sociedade democrática, a eficiência da "
    "investigação não pode ser obtida à custa da intimidade de quem nada deve. Por isso, a lei impõe limites, "
    "exige autorização judicial em certos casos e pune o agente que os ultrapassa.",
    "O desafio, portanto, não é escolher entre a tecnologia e os direitos, mas fazê-los caminhar juntos. "
    "O investigador do nosso tempo precisa dominar ferramentas digitais sem abandonar a desconfiança metódica "
    "que sempre caracterizou o ofício. Afinal, a máquina aponta padrões; cabe ao ser humano perguntar se eles "
    "fazem sentido.",
]

DISCIPLINAS = [
    # (nome, primeira, última)
    ("LÍNGUA PORTUGUESA", 1, 8),
    ("RACIOCÍNIO LÓGICO-MATEMÁTICO", 9, 16),
    ("NOÇÕES DE ESTATÍSTICA E ANÁLISE DE DADOS", 17, 24),
    ("NOÇÕES DE CONTABILIDADE E ANÁLISE FINANCEIRA", 25, 32),
    ("NOÇÕES DE INFORMÁTICA", 33, 44),
    ("DIREITO PENAL E LEGISLAÇÃO PENAL ESPECIAL", 45, 52),
    ("DIREITO PROCESSUAL PENAL E LEGISLAÇÃO PROCESSUAL PENAL ESPECIAL", 53, 60),
    ("DIREITO CONSTITUCIONAL", 61, 65),
    ("DIREITO ADMINISTRATIVO", 66, 70),
    ("DIREITOS HUMANOS", 71, 74),
    ("HISTÓRIA DO AMAPÁ, GEOGRAFIA DO AMAPÁ E LEGISLAÇÃO INSTITUCIONAL", 75, 80),
]

Q = []


def q(n, topico, p, base, enun, alts, gab, com):
    assert len(alts) == 5, n
    assert gab in "ABCDE", n
    Q.append(dict(n=n, topico=topico, p=p, base=base, enun=enun, alts=alts, gab=gab, com=com))


# ───────────────────────── LÍNGUA PORTUGUESA ─────────────────────────
q(1, "Compreensão global: tese do texto", 95, "E·B",
  "A tese defendida no texto é a de que",
  ["a investigação baseada em pessoas e lugares tornou-se obsoleta diante dos recursos digitais",
   "o cruzamento de bancos de dados garante, por si só, a identificação dos autores de crimes",
   "o uso de dados na investigação exige método, limites legais e julgamento humano",
   "a ampliação da vigilância sobre todos os cidadãos é o preço inevitável da eficiência policial",
   "a legislação que protege a intimidade representa obstáculo ao trabalho do investigador"],
  "C",
  "O texto afirma que dados precisam de método (§2), de limites legais (§3) e de julgamento humano (§4). "
  "(A) contraria “Esse saber não perdeu valor”; (B) é a ideia que o autor rebate no §2.")

q(2, "Inferência a partir de trecho", 85, "B",
  "No parágrafo 2, ao aproximar a planilha com registros falhos de um “boato de esquina”, o autor sugere que",
  ["dados de má qualidade são tão pouco confiáveis quanto informações não verificadas",
   "as fontes humanas são sempre menos seguras do que as fontes digitais",
   "os boatos devem ser tratados como registros oficiais pela investigação",
   "as planilhas eletrônicas são instrumentos inadequados ao trabalho policial",
   "a quantidade de registros compensa eventuais falhas de preenchimento"],
  "A",
  "A comparação (“tão equivocadas quanto”) iguala o dado mal coletado à informação sem verificação. "
  "(B) e (D) generalizam (“sempre”, “inadequados”) o que o texto não diz.")

q(3, "Coesão referencial: referente de pronome", 75, "E·B",
  "No trecho “a lei impõe limites, exige autorização judicial em certos casos e pune o agente que "
  "<b><u>os</u></b> ultrapassa” (parágrafo 3), o pronome destacado retoma o termo",
  ["casos", "todos", "delitos", "limites", "registros"],
  "D",
  "“Os” retoma “limites”: pune-se o agente que ultrapassa os limites impostos pela lei. “Casos” é o "
  "distrator mais próximo, mas não se “ultrapassam casos”.")

q(4, "Pontuação: emprego da vírgula", 70, "E·B",
  "A vírgula está empregada de acordo com a norma-padrão em:",
  ["Os investigadores, analisaram os registros durante a madrugada.",
   "A delegada solicitou, os dados à operadora de telefonia.",
   "Quando o sistema foi restabelecido, os peritos retomaram a análise.",
   "Os arquivos que foram apagados, puderam ser recuperados.",
   "O relatório apontou, que havia registros duplicados na base."],
  "C",
  "Oração adverbial anteposta à principal pede vírgula. Em (A) e (D) a vírgula separa sujeito e verbo; "
  "em (B) e (E), verbo e complemento.")

q(5, "Concordância verbal", 75, "E·B",
  "A concordância verbal está de acordo com a norma-padrão em:",
  ["Fazem dois anos que o sistema foi implantado na delegacia.",
   "Haviam muitas inconsistências nos registros analisados.",
   "Chegou ao setor de inteligência os relatórios solicitados.",
   "Devem haver outras cópias desses arquivos no servidor.",
   "Existem, na base de dados, registros que precisam ser corrigidos."],
  "E",
  "“Existir” concorda com o sujeito “registros”. “Fazer” (tempo) e “haver” (existir) são impessoais: "
  "“Faz dois anos”, “Havia inconsistências”, “Deve haver cópias”. Em (C), sujeito posposto no plural: “Chegaram”.")

q(6, "Crase", 80, "E·B",
  "O acento grave indicativo de crase está corretamente empregado em:",
  ["O investigador referiu-se à testemunhas ouvidas na véspera.",
   "A equipe chegou à delegacia antes do amanhecer.",
   "O acesso aos dados ficou restrito à partir de ontem.",
   "A perita começou à analisar os arquivos apreendidos.",
   "O relatório foi entregue à ela no fim do expediente."],
  "B",
  "“Chegar a” + “a delegacia” = “à delegacia”. Não há crase antes de plural sem artigo (A: seria “às”), "
  "em “a partir de” (C), antes de verbo (D) nem antes de pronome pessoal (E).")

q(7, "Vozes do verbo: ativa para passiva", 45, "E",
  "No trecho “a lei impõe limites” (parágrafo 3), a transposição para a voz passiva analítica, mantidos "
  "o tempo e o modo verbais, resulta em",
  ["limites são impostos pela lei",
   "limites foram impostos pela lei",
   "limites serão impostos pela lei",
   "limites eram impostos pela lei",
   "limites seriam impostos pela lei"],
  "A",
  "“Impõe” está no presente do indicativo; na passiva, o auxiliar “ser” assume esse tempo: “são impostos”. "
  "As demais mudam o tempo verbal.")

q(8, "Colocação pronominal", 60, "E·B",
  "A colocação do pronome átono está de acordo com a norma-padrão em:",
  ["Me informaram que o laudo ficaria pronto hoje.",
   "Não entregaram-nos os registros solicitados.",
   "Os dados que enviaram-me estavam incompletos.",
   "Ninguém se manifestou durante a reunião.",
   "Entregarei-lhe o relatório amanhã cedo."],
  "D",
  "Pronome indefinido (“ninguém”) atrai a próclise. Não se inicia período com pronome átono (A); "
  "negação (B) e pronome relativo (C) exigem próclise; futuro do presente pede mesóclise: “Entregar-lhe-ei” (E).")

# ───────────────────────── RLM ─────────────────────────
q(9, "Negação de proposição condicional", 70, "E·B·P",
  "Considere a proposição: “Se o suspeito estava na cidade, então o álibi é falso.”<br>"
  "A negação dessa proposição é:",
  ["Se o suspeito não estava na cidade, então o álibi não é falso.",
   "O suspeito estava na cidade e o álibi não é falso.",
   "O suspeito não estava na cidade ou o álibi não é falso.",
   "O suspeito não estava na cidade e o álibi é falso.",
   "Se o álibi é falso, então o suspeito estava na cidade."],
  "B",
  "~(p → q) ≡ p ∧ ~q: mantém a primeira e nega a segunda. (A) é a inversa; (E) é a recíproca; "
  "(C) aplica De Morgan a uma conjunção que não existe.")

q(10, "Equivalência lógica: contrapositiva", 70, "E·B·P",
  "A proposição “Se o servidor acessou o sistema, então o acesso foi registrado” é logicamente equivalente a:",
  ["Se o acesso foi registrado, então o servidor acessou o sistema.",
   "Se o servidor não acessou o sistema, então o acesso não foi registrado.",
   "O servidor acessou o sistema e o acesso foi registrado.",
   "O servidor acessou o sistema ou o acesso não foi registrado.",
   "Se o acesso não foi registrado, então o servidor não acessou o sistema."],
  "E",
  "p → q ≡ ~q → ~p (contrapositiva). A outra equivalência seria “o servidor NÃO acessou o sistema ou o acesso "
  "foi registrado” (~p ∨ q); (D) troca as negações.")

q(11, "Lógica de argumentação: todo, algum, nenhum", 65, "E·B",
  "Considere verdadeiras as premissas a seguir.<br>"
  "• Todo perito é servidor público.<br>• Nenhum servidor público é estagiário.<br>• Algum analista é estagiário.<br>"
  "A partir dessas premissas, conclui-se, necessariamente, que",
  ["nenhum analista é perito",
   "algum perito é analista",
   "algum analista não é perito",
   "todo estagiário é analista",
   "nenhum analista é servidor público"],
  "C",
  "O analista que é estagiário não é servidor público; logo, não é perito. Isso garante “algum analista não é "
  "perito”. Nada impede que outros analistas sejam peritos, o que derruba (A) e (E).")

q(12, "Valores lógicos e conectivos (tabela-verdade)", 55, "E",
  "Considere as proposições p: “O laudo foi concluído” e q: “O inquérito foi relatado”. "
  "Sabendo-se que p é verdadeira e q é falsa, é verdadeira a proposição composta",
  ["p ∧ q", "p → q", "p ↔ q", "~p ∨ q", "q → p"],
  "E",
  "Condicional só é falsa quando o antecedente é V e o consequente é F. Em q → p, o antecedente é F: "
  "proposição verdadeira. (B) é exatamente o caso V → F.")

q(13, "Porcentagem: variações sucessivas", 80, "E·B",
  "O número de ocorrências de furto registradas em um município aumentou 20% de 2023 para 2024 e diminuiu "
  "25% de 2024 para 2025. Em relação a 2023, o número de ocorrências registradas em 2025",
  ["diminuiu 10%", "diminuiu 5%", "diminuiu 15%", "aumentou 5%", "manteve-se inalterado"],
  "A",
  "1,20 × 0,75 = 0,90: redução de 10%. O erro típico é somar os percentuais (+20 − 25 = −5%).")

q(14, "Regra de três composta", 70, "E·B",
  "Seis investigadores, trabalhando 8 horas por dia, analisam 240 registros em 5 dias. Mantido o mesmo ritmo, "
  "quatro investigadores, trabalhando 6 horas por dia, analisarão 360 registros em quantos dias?",
  ["10", "12", "15", "18", "20"],
  "C",
  "240 registros em 6 × 8 × 5 = 240 horas-homem: 1 registro por hora-homem. 360 registros ÷ (4 × 6) "
  "horas-homem por dia = 15 dias.")

q(15, "Análise combinatória: combinações", 80, "E·B",
  "Uma força-tarefa será composta por 3 investigadores e 2 peritos, escolhidos entre 6 investigadores e "
  "4 peritos disponíveis. O número de composições distintas dessa força-tarefa é",
  ["26", "120", "252", "720", "1.440"],
  "B",
  "A ordem não importa: C(6,3) × C(4,2) = 20 × 6 = 120. (A) soma em vez de multiplicar; (E) usa arranjo "
  "(6·5·4 × 4·3); (C) é C(10,5), que ignora a separação por cargo.")

q(16, "Divisão inversamente proporcional", 60, "E",
  "Uma gratificação de R$ 12.000,00 será dividida entre três servidores em partes inversamente proporcionais "
  "aos seus números de faltas no período: 2, 3 e 6. O servidor com 3 faltas receberá, em reais,",
  ["2.000,00", "3.000,00", "3.272,73", "4.000,00", "6.000,00"],
  "D",
  "Partes proporcionais a 1/2, 1/3 e 1/6, isto é, 3 : 2 : 1 (6 partes de 2.000). Quem tem 3 faltas recebe "
  "2 partes = 4.000. (C) é a divisão diretamente proporcional.")

# ───────────────────────── ESTATÍSTICA ─────────────────────────
q(17, "Medidas de posição em tabela de frequências", 90, "E·B",
  "A tabela apresenta a distribuição do número de boletins de ocorrência de roubo registrados por dia em uma "
  "delegacia, ao longo de 20 dias."
  "<table class='dados'><tr><th>Boletins por dia</th><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td></tr>"
  "<tr><th>Número de dias</th><td>2</td><td>5</td><td>7</td><td>4</td><td>2</td></tr></table>"
  "A média e a mediana do número diário de boletins são, respectivamente,",
  ["1,95 e 2", "1,95 e 1,5", "2,00 e 2", "2,00 e 2,5", "2,05 e 2"],
  "A",
  "Média = (0·2 + 1·5 + 2·7 + 3·4 + 4·2) ÷ 20 = 39 ÷ 20 = 1,95. Mediana: 10º e 11º valores; as frequências "
  "acumuladas são 2, 7 e 14, logo ambos valem 2.")

q(18, "Medidas de dispersão: coeficiente de variação", 80, "E·B",
  "Os tempos de atendimento de ocorrências em uma unidade policial têm média de 20 minutos e desvio-padrão de "
  "4 minutos. Após a mudança de um procedimento, todos os tempos passaram a ser acrescidos de 5 minutos. "
  "O coeficiente de variação dos novos tempos é",
  ["9%", "16%", "20%", "25%", "36%"],
  "B",
  "Somar constante desloca a média (25) e não altera o desvio-padrão (4). CV = 4 ÷ 25 = 16%. "
  "(C) é o CV antigo; (E) soma 5 também ao desvio-padrão.")

q(19, "Probabilidade condicional e Teorema de Bayes", 80, "E·B",
  "Um sistema de monitoramento classifica transações bancárias como suspeitas. Sabe-se que 10% das transações "
  "analisadas são fraudulentas, que o sistema sinaliza 90% das transações fraudulentas e que sinaliza, "
  "indevidamente, 10% das transações legítimas. Se uma transação foi sinalizada pelo sistema, a probabilidade "
  "de que ela seja fraudulenta é de",
  ["9%", "18%", "50%", "81%", "90%"],
  "C",
  "P(fraude e sinal) = 0,10 × 0,90 = 0,09. P(legítima e sinal) = 0,90 × 0,10 = 0,09. "
  "P(fraude | sinal) = 0,09 ÷ 0,18 = 50%. (E) confunde P(sinal | fraude) com P(fraude | sinal).")

q(20, "Análise exploratória: valores atípicos (outliers)", 60, "E·C",
  "Em um conjunto de dados sobre o número diário de boletins de ocorrência, o primeiro quartil é 12 e o "
  "terceiro quartil é 20. Pelo critério de 1,5 vez o intervalo interquartil, é classificado como valor "
  "atípico (outlier) o dia em que foram registrados",
  ["1 boletim", "8 boletins", "26 boletins", "31 boletins", "34 boletins"],
  "E",
  "IQR = 20 − 12 = 8; 1,5 × 8 = 12. Limites: 12 − 12 = 0 e 20 + 12 = 32. Só 34 fica fora do intervalo [0; 32].")

q(21, "Correlação: sinal, força e causalidade", 65, "E·C",
  "Um analista calculou o coeficiente de correlação linear de Pearson entre o número de câmeras de "
  "monitoramento instaladas por bairro e o número de furtos registrados, obtendo r = −0,85. "
  "Esse resultado indica que",
  ["a instalação de câmeras é, comprovadamente, a causa da redução dos furtos",
   "não existe associação linear entre as duas variáveis analisadas",
   "há associação linear positiva e forte entre as duas variáveis analisadas",
   "há associação linear negativa e forte, o que não basta para afirmar causalidade",
   "os furtos são 85% menos frequentes nos bairros com mais câmeras"],
  "D",
  "Sinal negativo: uma variável cresce enquanto a outra diminui; módulo próximo de 1: associação forte. "
  "Correlação não prova causa (item 7.2 do edital). r não é percentual de redução (E).")

q(22, "Taxas e indicadores: taxa por 100 mil habitantes", 55, "E·C·P",
  "Em determinado ano, o município X, com 150.000 habitantes, registrou 45 homicídios, e o município Y, com "
  "60.000 habitantes, registrou 24 homicídios. As taxas de homicídios por 100 mil habitantes dos municípios "
  "X e Y são, respectivamente,",
  ["45 e 24", "30 e 40", "40 e 30", "3 e 4", "300 e 400"],
  "B",
  "X: 45 ÷ 150.000 × 100.000 = 30. Y: 24 ÷ 60.000 × 100.000 = 40. Y tem menos casos e taxa maior: "
  "é para isso que a taxa serve.")

q(23, "Qualidade de dados", 50, "E·C",
  "Ao auditar uma base de boletins de ocorrência, um analista encontrou um registro em que a data do fato é "
  "posterior à data de lavratura do próprio boletim. Em termos de qualidade de dados, esse problema "
  "caracteriza um dado",
  ["ausente", "duplicado", "inconsistente", "anonimizado", "agregado"],
  "C",
  "Dado inconsistente contradiz uma regra lógica ou outro campo do registro. Ausente é campo vazio; duplicado "
  "é o mesmo registro repetido. O edital cita ainda o dado discrepante, que destoa muito do restante do conjunto.")

q(24, "Regressão linear: interpretação do coeficiente", 45, "E",
  "Um modelo de regressão linear simples foi ajustado para relacionar o número mensal de furtos (y) em um "
  "bairro ao número semanal de rondas (x), obtendo-se ŷ = 80 − 2,5x. De acordo com o modelo, cada ronda "
  "semanal adicional está associada, em média, a",
  ["uma redução de 2,5 furtos mensais",
   "um aumento de 2,5 furtos mensais",
   "uma redução de 80 furtos mensais",
   "uma redução de 2,5% nos furtos mensais",
   "um total de 77,5 furtos mensais"],
  "A",
  "O coeficiente angular (−2,5) é a variação média de y para cada unidade a mais de x. 80 é o intercepto "
  "(previsão para x = 0). A variação é em unidades, não em percentual (D).")

# ───────────────────────── CONTABILIDADE ─────────────────────────
q(25, "Equação patrimonial e situação líquida", 75, "E·B",
  "Uma empresa apresentava, em determinada data, os seguintes saldos, em reais: Caixa, 20.000; Bancos, 80.000; "
  "Estoques, 150.000; Veículos, 250.000; Fornecedores, 300.000; Empréstimos a pagar, 320.000. "
  "Com base exclusivamente nesses saldos, a situação líquida da empresa é",
  ["positiva, no valor de 120.000",
   "nula",
   "negativa (passivo a descoberto), no valor de 120.000",
   "positiva, no valor de 500.000",
   "negativa (passivo a descoberto), no valor de 620.000"],
  "C",
  "Ativo = 20 + 80 + 150 + 250 = 500 mil. Passivo exigível = 300 + 320 = 620 mil. "
  "SL = 500 − 620 = −120 mil: passivo a descoberto.")

q(26, "Fatos contábeis: permutativo, modificativo, misto", 65, "E·B",
  "Uma empresa quitou, antecipadamente, uma duplicata de R$ 10.000,00 junto a um fornecedor, obtendo desconto "
  "de R$ 500,00 e pagando R$ 9.500,00 em dinheiro. Esse evento caracteriza um fato contábil",
  ["permutativo", "modificativo aumentativo", "modificativo diminutivo", "misto aumentativo", "misto diminutivo"],
  "D",
  "Há permuta (sai Caixa 9.500, baixa-se Fornecedores 10.000) e, ao mesmo tempo, aumento do PL pela receita de "
  "500 (desconto obtido): fato misto aumentativo.")

q(27, "Regime de competência × regime de caixa", 55, "E·B",
  "Em dezembro, uma empresa prestou serviços no valor de R$ 30.000,00, dos quais recebeu R$ 10.000,00 no "
  "próprio mês e o restante em janeiro. No mesmo mês, incorreu em despesa de salários de R$ 12.000,00, paga "
  "em janeiro, e em despesa de aluguel de R$ 3.000,00, paga em dezembro. Os resultados de dezembro apurados "
  "pelo regime de competência e pelo regime de caixa são, respectivamente, em reais,",
  ["15.000,00 e 7.000,00", "7.000,00 e 15.000,00", "15.000,00 e 10.000,00",
   "18.000,00 e 7.000,00", "27.000,00 e 10.000,00"],
  "A",
  "Competência: 30.000 − 12.000 − 3.000 = 15.000 (fato gerador). Caixa: 10.000 recebidos − 3.000 pagos = 7.000. "
  "(B) é a inversão exata.")

q(28, "Indicadores de liquidez", 70, "E·B",
  "O balanço patrimonial de uma empresa apresenta, em reais: Ativo Circulante, 400.000 (dos quais 150.000 em "
  "Estoques); Ativo Não Circulante, 600.000; Passivo Circulante, 250.000; Passivo Não Circulante, 350.000; "
  "Patrimônio Líquido, 400.000. Os índices de liquidez corrente e de liquidez seca são, respectivamente,",
  ["1,00 e 1,60", "1,60 e 1,00", "1,60 e 0,60", "1,67 e 1,00", "2,50 e 1,60"],
  "B",
  "Liquidez corrente = AC ÷ PC = 400 ÷ 250 = 1,60. Liquidez seca = (AC − Estoques) ÷ PC = 250 ÷ 250 = 1,00.")

q(29, "Compatibilidade entre renda e evolução patrimonial", 55, "E·C",
  "Em uma análise de evolução patrimonial, verificou-se que um investigado declarou rendimentos líquidos de "
  "R$ 96.000,00 em determinado ano e teve despesas comprovadas de R$ 60.000,00 no mesmo período. Seu patrimônio "
  "passou de R$ 200.000,00, no início do ano, para R$ 380.000,00, no fim do ano. O acréscimo patrimonial sem "
  "lastro nos rendimentos declarados é, em reais, de",
  ["36.000,00", "84.000,00", "120.000,00", "144.000,00", "180.000,00"],
  "D",
  "Acréscimo patrimonial = 380 − 200 = 180 mil. Sobra de renda disponível = 96 − 60 = 36 mil. "
  "A descoberto: 180 − 36 = 144 mil. (B) esquece as despesas.")

q(30, "Fracionamento de operações financeiras", 50, "E·C",
  "Em um mesmo dia, um investigado realizou diversos depósitos em espécie, em agências diferentes, todos em "
  "valores ligeiramente inferiores ao limite a partir do qual a instituição financeira seria obrigada a "
  "comunicar a operação. Essa prática, voltada a burlar os mecanismos de controle, denomina-se",
  ["circularidade de recursos", "interposição de pessoas", "confusão patrimonial",
   "mescla de recursos", "fracionamento de operações"],
  "E",
  "Fracionar é dividir um valor em várias operações menores para ficar abaixo dos limites de registro ou "
  "comunicação. Circularidade é o dinheiro voltar à origem; interposição é usar terceiros.")

q(31, "Circularidade de recursos", 50, "E·C",
  "Na análise de extratos bancários, constatou-se que a empresa Alfa transferiu R$ 200.000,00 para a empresa "
  "Beta, que repassou o valor à empresa Gama, a qual, dias depois, devolveu quantia equivalente à empresa Alfa, "
  "sem que houvesse qualquer operação comercial entre elas. Esse padrão de movimentação é típico de",
  ["fracionamento de operações", "circularidade de recursos", "interposição de pessoas",
   "passivo a descoberto", "fato permutativo"],
  "B",
  "O traço decisivo é o retorno do valor à origem, sem causa econômica: circularidade. Interposição de pessoas "
  "é o uso de terceiros (“laranjas”, empresas de fachada) para ocultar o real titular.")

q(32, "Relatório de Inteligência Financeira (RIF)", 65, "E·C",
  "No âmbito da prevenção à lavagem de dinheiro, o Relatório de Inteligência Financeira (RIF) é",
  ["documento produzido pelo COAF e encaminhado às autoridades competentes quando há indícios de ilícitos",
   "laudo pericial contábil elaborado por perito oficial, com valor de prova plena do crime de lavagem",
   "decisão judicial que determina o afastamento dos sigilos bancário e fiscal do investigado",
   "relatório elaborado por instituição financeira e remetido diretamente à autoridade policial",
   "demonstração contábil obrigatória que evidencia a origem e a aplicação dos recursos da empresa"],
  "A",
  "O COAF (unidade de inteligência financeira) analisa as comunicações dos setores obrigados e dissemina o RIF "
  "às autoridades (Lei 9.613/98, art. 15). É peça de inteligência, ponto de partida da investigação, não prova pronta.")

# ───────────────────────── INFORMÁTICA ─────────────────────────
q(33, "Windows 11: atalhos de teclado", 70, "E·B",
  "No Windows 11, ao se ausentar de sua mesa, um servidor deseja bloquear rapidamente a estação de trabalho, "
  "exigindo nova autenticação para o retorno. O atalho de teclado que executa essa ação é",
  ["Windows + D", "Windows + E", "Windows + L", "Windows + R", "Windows + V"],
  "C",
  "Win + L bloqueia a sessão. Win + D mostra a área de trabalho; Win + E abre o Explorador de Arquivos; "
  "Win + R abre Executar; Win + V abre o histórico da área de transferência.")

q(34, "Gerenciamento de arquivos e pastas", 55, "E·B",
  "No Explorador de Arquivos do Windows 11, um usuário selecionou um arquivo armazenado no disco local e "
  "pressionou a combinação de teclas Shift + Delete, confirmando a operação. Como resultado, o arquivo foi",
  ["movido para a Lixeira, de onde pode ser restaurado",
   "compactado e mantido na pasta de origem",
   "ocultado, mas permanece na pasta de origem",
   "enviado para a área de transferência",
   "excluído permanentemente, sem passar pela Lixeira"],
  "E",
  "Shift + Delete exclui sem enviar à Lixeira. Só Delete é que move o arquivo para a Lixeira (A).")

q(35, "Excel 365: funções condicionais", 85, "E·B",
  "Em uma planilha do Microsoft Excel 365, as células A1 a A5 contêm, respectivamente, os valores 10, 25, 30, "
  "15 e 40. O resultado da fórmula <span class='mono'>=SOMASE(A1:A5;\"&gt;20\")</span> é",
  ["3", "25", "70", "95", "120"],
  "D",
  "SOMASE soma apenas as células que atendem ao critério: 25 + 30 + 40 = 95. (A) é o resultado de CONT.SE; "
  "(E) é a soma de todas as células.")

q(36, "Word 365: revisão de documentos", 55, "E",
  "No Microsoft Word 365, um relatório será revisado por vários servidores, e o autor deseja que cada inserção "
  "ou exclusão fique registrada, para posteriormente aceitá-la ou rejeitá-la. O recurso adequado e a guia em "
  "que ele se encontra são, respectivamente,",
  ["Novo Comentário — guia Inserir",
   "Controlar Alterações — guia Revisão",
   "Restringir Edição — guia Layout",
   "Pincel de Formatação — guia Página Inicial",
   "Marca-d’água — guia Design"],
  "B",
  "Controlar Alterações (guia Revisão) registra inserções e exclusões, que depois podem ser aceitas ou rejeitadas. "
  "Comentário apenas anota, sem alterar o texto.")

q(37, "Navegadores: navegação anônima", 60, "E·B",
  "Ao utilizar a janela de navegação anônima do Google Chrome ou a navegação InPrivate do Microsoft Edge, o usuário",
  ["evita que o histórico e os cookies da sessão permaneçam salvos no dispositivo após o fechamento da janela",
   "torna seu endereço IP invisível para os sites que visitar durante a sessão",
   "impede que o provedor de acesso à internet registre os sites acessados",
   "fica protegido contra a instalação de códigos maliciosos durante a sessão",
   "impede que o administrador da rede corporativa monitore sua navegação"],
  "A",
  "O modo anônimo só deixa de guardar dados localmente (histórico, cookies, formulários). Não oculta o IP nem "
  "impede o registro pelo provedor, pelo empregador ou pelos sites.")

q(38, "Correio eletrônico: campos de destinatário", 55, "E·B",
  "Um servidor precisa enviar a mesma mensagem a vários destinatários externos, de modo que nenhum deles "
  "visualize os endereços dos demais. No Microsoft Outlook, os endereços devem ser inseridos no campo",
  ["Para", "Cc", "Cco", "Assunto", "Responder a"],
  "C",
  "Cco (cópia carbono oculta) esconde os endereços dos demais destinatários. Em “Para” e “Cc”, todos os "
  "endereços ficam visíveis.")

q(39, "Procedimentos de backup", 65, "E·B",
  "Uma delegacia adota a seguinte rotina: backup completo aos domingos e backup diferencial de segunda-feira "
  "a sábado. Na quinta-feira pela manhã, antes da execução do backup do dia, o servidor de arquivos apresentou "
  "falha total. Para restaurar os dados com a menor perda possível, é necessário utilizar",
  ["apenas o backup diferencial de quarta-feira",
   "apenas o backup completo de domingo",
   "o backup completo de domingo e o diferencial de segunda-feira",
   "o backup completo de domingo e os diferenciais de segunda, terça e quarta-feira",
   "o backup completo de domingo e o diferencial de quarta-feira"],
  "E",
  "O diferencial copia tudo o que mudou desde o último completo; basta o completo mais o último diferencial. "
  "(D) descreve a restauração de backups incrementais.")

q(40, "Armazenamento em nuvem e ferramentas de produtividade", 50, "E",
  "No Google Drive, um investigador compartilhou uma planilha com um colega e deseja que ele possa visualizar "
  "o conteúdo e inserir comentários, sem alterar os dados. O nível de permissão a ser atribuído é",
  ["Leitor", "Comentarista", "Editor", "Proprietário", "Administrador"],
  "B",
  "Leitor apenas visualiza; Comentarista visualiza e comenta; Editor altera o conteúdo.")

q(41, "Redes: protocolos e serviços TCP/IP", 70, "E·B",
  "Quando um usuário digita o endereço de um site no navegador, um serviço da arquitetura TCP/IP converte o "
  "nome de domínio no endereço IP correspondente. Esse serviço é o",
  ["DHCP", "FTP", "SMTP", "DNS", "HTTPS"],
  "D",
  "DNS resolve nomes em endereços IP. DHCP distribui endereços IP aos dispositivos da rede; SMTP envia e-mails; "
  "FTP transfere arquivos.")

q(42, "Segurança da informação: princípios", 75, "E·B·C",
  "Ao receber a cópia de um arquivo apreendido, um perito calculou seu código hash e verificou que ele difere "
  "do código registrado no momento da apreensão, o que indica que o conteúdo foi alterado. O princípio da "
  "segurança da informação comprometido nessa situação é a",
  ["integridade", "confidencialidade", "disponibilidade", "autenticidade", "irretratabilidade"],
  "A",
  "Integridade é a garantia de que a informação não foi alterada indevidamente; o hash serve para verificá-la. "
  "Autenticidade diz respeito à origem (autoria) da informação.")

q(43, "Criptografia assimétrica e assinatura digital", 65, "E·B",
  "Em um sistema de criptografia assimétrica, para assinar digitalmente um documento e para permitir que o "
  "destinatário confira essa assinatura, utilizam-se, respectivamente,",
  ["a chave pública do remetente e a chave privada do remetente",
   "a chave pública do destinatário e a chave privada do destinatário",
   "a chave privada do destinatário e a chave pública do destinatário",
   "a chave privada do remetente e a chave privada do destinatário",
   "a chave privada do remetente e a chave pública do remetente"],
  "E",
  "Assina-se com a chave privada de quem assina; confere-se com a chave pública do mesmo titular. "
  "(B) descreve o sigilo: cifra-se com a pública do destinatário, que decifra com a própria privada.")

q(44, "Códigos maliciosos (malware)", 80, "E·B·C",
  "Os computadores de uma repartição tiveram seus arquivos cifrados por um código malicioso, e uma mensagem na "
  "tela passou a exigir pagamento em criptomoedas para a liberação dos dados. Esse tipo de código malicioso é "
  "denominado",
  ["spyware", "adware", "ransomware", "keylogger", "rootkit"],
  "C",
  "Ransomware sequestra os dados (em regra, cifrando-os) e exige resgate. Spyware e keylogger espionam; "
  "rootkit esconde a presença do invasor.")

# ───────────────────────── DIREITO PENAL ─────────────────────────
q(45, "Lei penal no tempo: abolitio criminis", 55, "E·P",
  "Marcos foi condenado, por sentença transitada em julgado, pela prática de determinado crime e cumpre pena. "
  "Posteriormente, entra em vigor lei que deixa de considerar criminoso o fato por ele praticado. "
  "Nessa situação, de acordo com o Código Penal,",
  ["a lei nova não alcança Marcos, pois a condenação já transitou em julgado",
   "a lei nova apenas reduz a pena de Marcos, mantidos os efeitos penais da condenação",
   "cessam a execução da pena e também todos os efeitos civis da condenação",
   "cessam a execução da pena e os efeitos penais da sentença condenatória",
   "a aplicação da lei nova depende de revisão criminal julgada procedente"],
  "D",
  "Art. 2º, caput, CP: ninguém pode ser punido por fato que lei posterior deixa de considerar crime, cessando "
  "a execução e os efeitos penais da sentença. Os efeitos civis permanecem (C).")

q(46, "Tentativa, desistência voluntária e arrependimento eficaz", 60, "E·P",
  "Paulo, com intenção de matar, desfere um golpe de faca em Renato, atingindo-o no braço. Embora pudesse "
  "prosseguir na agressão, Paulo, por vontade própria, interrompe a execução e deixa o local. Renato sofre "
  "apenas lesões leves. Nessa situação, ocorreu",
  ["tentativa de homicídio, respondendo Paulo com a pena reduzida de um a dois terços",
   "desistência voluntária, respondendo Paulo apenas pelos atos já praticados",
   "arrependimento eficaz, respondendo Paulo apenas pelos atos já praticados",
   "arrependimento posterior, respondendo Paulo com a pena reduzida de um a dois terços",
   "crime impossível, não respondendo Paulo por qualquer crime"],
  "B",
  "Art. 15, CP: quem voluntariamente desiste de prosseguir na execução só responde pelos atos já praticados "
  "(aqui, lesão corporal). No arrependimento eficaz, a execução já terminou e o agente impede o resultado.")

q(47, "Crimes contra o patrimônio: golpes digitais", 75, "E·P·C",
  "Utilizando um perfil falso em aplicativo de mensagens, Caio fez-se passar pelo filho de Lúcia e a convenceu "
  "a transferir, ela própria, R$ 3.000,00 via Pix para uma conta por ele indicada. Nessa situação, Caio "
  "praticou o crime de",
  ["furto qualificado mediante fraude por meio de dispositivo eletrônico",
   "invasão de dispositivo informático",
   "extorsão",
   "apropriação indébita",
   "estelionato, na modalidade fraude eletrônica"],
  "E",
  "A vítima, enganada, entrega o valor por conta própria: estelionato; pelo meio usado, fraude eletrônica "
  "(art. 171, § 2º-A, CP). No furto mediante fraude, a fraude serve para o agente subtrair sem que a vítima perceba.")

q(48, "Crimes contra a Administração Pública", 75, "E·P",
  "Um investigador de polícia, valendo-se do cargo, exige de um comerciante o pagamento de R$ 5.000,00 para "
  "não registrar irregularidade constatada em seu estabelecimento. Intimidado, o comerciante entrega o valor. "
  "Nessa situação, o investigador praticou o crime de",
  ["concussão", "corrupção passiva", "prevaricação", "peculato", "excesso de exação"],
  "A",
  "Art. 316, CP: exigir vantagem indevida em razão da função. Na corrupção passiva (art. 317), o verbo é "
  "solicitar, receber ou aceitar promessa.")

q(49, "Crimes informáticos: invasão de dispositivo (art. 154-A)", 70, "E·C",
  "Acerca do crime de invasão de dispositivo informático, previsto no art. 154-A do Código Penal, com a "
  "redação dada pela Lei nº 14.155/2021, assinale a opção correta.",
  ["A configuração do crime exige a violação indevida de mecanismo de segurança do dispositivo.",
   "O crime somente se configura se o dispositivo estiver conectado à rede de computadores.",
   "O crime pode configurar-se ainda que o dispositivo não esteja conectado à rede de computadores.",
   "A pena cominada à forma simples do crime é de detenção, de três meses a um ano, e multa.",
   "A ação penal é pública incondicionada em qualquer hipótese."],
  "C",
  "O tipo fala em dispositivo “conectado ou não à rede”. A Lei 14.155/2021 retirou a exigência de violação de "
  "mecanismo de segurança (A) e elevou a pena para reclusão de 1 a 4 anos (D). Em regra, a ação depende de "
  "representação (art. 154-B).")

q(50, "Lavagem de dinheiro (Lei nº 9.613/1998)", 65, "E·C·P",
  "De acordo com a Lei nº 9.613/1998, o processo e o julgamento do crime de lavagem de dinheiro",
  ["dependem do trânsito em julgado da condenação pela infração penal antecedente",
   "somente são possíveis se a infração antecedente constar de rol taxativo previsto na Lei",
   "ficam prejudicados se extinta a punibilidade da infração penal antecedente",
   "independem do processo e do julgamento da infração penal antecedente",
   "exigem que a infração antecedente seja punida com reclusão superior a quatro anos"],
  "D",
  "Art. 2º, II: o processo e o julgamento da lavagem independem dos da infração antecedente; bastam indícios "
  "suficientes de sua existência (§ 1º). Desde 2012 não há rol de crimes antecedentes.")

q(51, "Organização criminosa (Lei nº 12.850/2013)", 60, "E·P",
  "Nos termos da Lei nº 12.850/2013, considera-se organização criminosa a associação estruturalmente ordenada "
  "e caracterizada pela divisão de tarefas, ainda que informalmente, com o objetivo de obter vantagem de "
  "qualquer natureza, formada por",
  ["três ou mais pessoas, mediante a prática de infrações penais cujas penas máximas sejam superiores a quatro "
   "anos, ou que sejam de caráter transnacional",
   "quatro ou mais pessoas, mediante a prática de infrações penais cujas penas máximas sejam superiores a quatro "
   "anos, ou que sejam de caráter transnacional",
   "quatro ou mais pessoas, mediante a prática de infrações penais cujas penas máximas sejam iguais ou superiores "
   "a quatro anos, ou que sejam de caráter transnacional",
   "quatro ou mais pessoas, mediante a prática de infrações penais cujas penas mínimas sejam superiores a quatro "
   "anos, ou que sejam de caráter transnacional",
   "cinco ou mais pessoas, mediante a prática de infrações penais cujas penas máximas sejam superiores a quatro "
   "anos, ou que sejam de caráter transnacional"],
  "B",
  "Art. 1º, § 1º: 4 ou mais pessoas; penas máximas superiores a 4 anos, ou caráter transnacional. "
  "Três ou mais pessoas é o número da associação criminosa (art. 288, CP).")

q(52, "Abuso de autoridade (Lei nº 13.869/2019)", 40, "E·P·C",
  "De acordo com a Lei nº 13.869/2019 (Lei de Abuso de Autoridade), as condutas nela descritas constituem "
  "crime, entre outras hipóteses, quando praticadas pelo agente",
  ["com dolo ou culpa, independentemente de qualquer finalidade específica de agir",
   "em razão de divergência na interpretação de lei ou na avaliação de fatos e provas",
   "exclusivamente no exercício de função de natureza policial ou jurisdicional",
   "somente quando delas resultar prejuízo patrimonial comprovado à vítima",
   "com a finalidade específica de prejudicar outrem ou beneficiar a si mesmo ou a terceiro"],
  "E",
  "Art. 1º, § 1º: exige-se finalidade específica (prejudicar outrem, beneficiar a si ou a terceiro, mero "
  "capricho ou satisfação pessoal). A divergência de interpretação não configura abuso (§ 2º).")

# ───────────────────────── PROCESSO PENAL ─────────────────────────
q(53, "Inquérito policial: prazos de conclusão", 85, "E·P",
  "De acordo com o art. 10 do Código de Processo Penal, o inquérito policial deverá terminar no prazo de "
  "______ dias, se o indiciado estiver preso, e no prazo de ______ dias, quando estiver solto.<br>"
  "As lacunas são preenchidas, correta e respectivamente, por:",
  ["10 — 30", "30 — 10", "5 — 30", "15 — 30", "10 — 60"],
  "A",
  "Art. 10, CPP: 10 dias com o indiciado preso (contados da execução da ordem de prisão) e 30 dias com o "
  "indiciado solto.")

q(54, "Cadeia de custódia: etapas (art. 158-B)", 75, "E·C·P",
  "Nos termos do art. 158-B do Código de Processo Penal, a etapa da cadeia de custódia que consiste na "
  "descrição detalhada do vestígio conforme se encontra no local de crime ou no corpo de delito, e a sua "
  "posição na área de exames, podendo ser ilustrada por fotografias, filmagens ou croqui, denomina-se",
  ["reconhecimento", "isolamento", "fixação", "coleta", "acondicionamento"],
  "C",
  "Art. 158-B, III. Ordem das etapas: reconhecimento, isolamento, fixação, coleta, acondicionamento, "
  "transporte, recebimento, processamento, armazenamento e descarte.")

q(55, "Prova ilícita e fonte independente", 55, "E·P",
  "Durante uma investigação, policiais obtiveram, mediante interceptação telefônica realizada sem autorização "
  "judicial, a informação de que drogas estavam guardadas em um galpão. Paralelamente, e sem qualquer relação "
  "com a interceptação, uma testemunha procurou a delegacia e indicou o mesmo galpão, o que levou à "
  "representação por busca e apreensão, deferida pelo juiz. Nessa situação, a apreensão das drogas é",
  ["inadmissível, pois todo fato revelado por prova ilícita não pode mais ser provado",
   "inadmissível, por se tratar de prova ilícita por derivação",
   "admissível, pois a ilicitude da interceptação foi convalidada pela decisão judicial",
   "admissível, pois obtida por fonte independente da prova ilícita",
   "admissível, desde que o investigado confirme os fatos em interrogatório"],
  "D",
  "Art. 157, § 1º, CPP: as provas derivadas das ilícitas são inadmissíveis, salvo quando não evidenciado o nexo "
  "de causalidade ou quando puderem ser obtidas por fonte independente. A interceptação continua ilícita.")

q(56, "Prisão em flagrante: espécies", 70, "E·P",
  "Após praticar um roubo, Tiago fugiu do local e passou a ser perseguido, logo após, por policiais, de forma "
  "ininterrupta, sendo alcançado e preso seis horas depois, em situação que fazia presumir ser ele o autor da "
  "infração. Nessa situação, a prisão de Tiago caracteriza flagrante",
  ["próprio", "impróprio", "presumido", "preparado", "esperado"],
  "B",
  "Art. 302, III, CPP: é perseguido, logo após, em situação que faça presumir ser autor da infração — flagrante "
  "impróprio. No presumido (IV), o agente é encontrado, logo depois, com instrumentos, armas ou objetos.")

q(57, "Interceptação telefônica (Lei nº 9.296/1996)", 65, "E·C·P",
  "De acordo com a Lei nº 9.296/1996, a interceptação de comunicações telefônicas",
  ["pode ser determinada pela autoridade policial, em caso de urgência, com posterior comunicação ao juiz",
   "é admitida para a apuração de infração penal punida, no máximo, com pena de detenção",
   "não poderá exceder o prazo de trinta dias, vedada a renovação em qualquer hipótese",
   "é admitida ainda que a prova possa ser produzida por outros meios disponíveis",
   "não poderá exceder o prazo de quinze dias, renovável por igual tempo, se indispensável"],
  "E",
  "Art. 5º: prazo de 15 dias, renovável por igual tempo, comprovada a indispensabilidade. Depende de ordem "
  "judicial (art. 1º) e não cabe se a prova puder ser feita por outros meios ou se o fato for punido, no "
  "máximo, com detenção (art. 2º).")

q(58, "Lei nº 12.850/2013: meios de obtenção da prova", 60, "E·C·P",
  "Em investigação sobre organização criminosa, a equipe policial, ciente de que um carregamento de mercadoria "
  "ilícita seria transportado, retardou a abordagem, mantendo a ação sob observação e acompanhamento, a fim de "
  "efetuar as prisões no momento mais eficaz à formação de provas e à obtenção de informações. Nos termos da "
  "Lei nº 12.850/2013, esse meio de obtenção da prova denomina-se",
  ["ação controlada", "infiltração de agentes", "colaboração premiada", "captação ambiental", "flagrante preparado"],
  "A",
  "Art. 8º: ação controlada é retardar a intervenção policial para que ela ocorra no momento mais eficaz. "
  "Deve ser previamente comunicada ao juiz (§ 1º). A infiltração exige autorização judicial (art. 10).")

q(59, "Marco Civil da Internet: guarda de registros", 55, "E·C",
  "De acordo com a Lei nº 12.965/2014 (Marco Civil da Internet), o provedor de conexão deve manter os registros "
  "de conexão, sob sigilo, pelo prazo de ______, e o provedor de aplicações de internet deve manter os registros "
  "de acesso a aplicações pelo prazo de ______.<br>As lacunas são preenchidas, correta e respectivamente, por:",
  ["6 meses — 1 ano", "1 ano — 1 ano", "1 ano — 6 meses", "2 anos — 1 ano", "6 meses — 3 meses"],
  "C",
  "Art. 13: registros de conexão por 1 ano. Art. 15: registros de acesso a aplicações por 6 meses. "
  "A disponibilização dos registros depende de ordem judicial.")

q(60, "Prisão temporária (Lei nº 7.960/1989)", 50, "E·P",
  "De acordo com a Lei nº 7.960/1989, a prisão temporária, nos crimes não hediondos,",
  ["pode ser decretada de ofício pelo juiz, pelo prazo de cinco dias, prorrogável por igual período",
   "pode ser decretada pela autoridade policial, com comunicação imediata ao juiz competente",
   "terá o prazo de dez dias, prorrogável por igual período em caso de extrema necessidade",
   "terá o prazo de cinco dias, prorrogável por igual período em caso de extrema e comprovada necessidade",
   "pode ser decretada em qualquer fase da investigação policial ou do processo penal"],
  "D",
  "Art. 2º: decretada pelo juiz, mediante representação da autoridade policial ou requerimento do MP (nunca de "
  "ofício), por 5 dias, prorrogáveis por igual período. Só cabe na fase de investigação. Hediondos: 30 + 30 dias.")

# ───────────────────────── CONSTITUCIONAL ─────────────────────────
q(61, "Inviolabilidade domiciliar (art. 5º, XI)", 65, "E·P",
  "Munidos de mandado judicial de busca e apreensão, policiais civis chegam à residência de um investigado às "
  "23 horas. Não há situação de flagrante delito, desastre ou necessidade de prestar socorro, e o morador não "
  "autoriza a entrada. De acordo com a Constituição Federal, os policiais",
  ["podem ingressar imediatamente, pois a determinação judicial autoriza a entrada a qualquer hora",
   "não podem ingressar naquele momento, devendo cumprir a determinação judicial durante o dia",
   "podem ingressar imediatamente, desde que acompanhados de duas testemunhas",
   "somente podem ingressar com nova autorização judicial específica para o período noturno",
   "podem ingressar imediatamente, se houver fundada suspeita de destruição de provas"],
  "B",
  "Art. 5º, XI: sem consentimento, só se entra em caso de flagrante delito, desastre ou para prestar socorro "
  "(a qualquer hora) ou, durante o dia, por determinação judicial.")

q(62, "Sigilo das comunicações (art. 5º, XII)", 55, "E·C·P",
  "De acordo com o art. 5º, XII, da Constituição Federal, o sigilo das comunicações telefônicas pode ser "
  "afastado, nas hipóteses e na forma que a lei estabelecer,",
  ["por ordem judicial ou da autoridade policial, para fins de investigação criminal",
   "por ordem judicial, para fins de instrução de processo civil ou penal",
   "por requisição do Ministério Público, para fins de investigação criminal",
   "por ordem judicial, para fins de processo administrativo disciplinar",
   "por ordem judicial, para fins de investigação criminal ou instrução processual penal"],
  "E",
  "Texto literal do inciso XII: “por ordem judicial, nas hipóteses e na forma que a lei estabelecer para fins de "
  "investigação criminal ou instrução processual penal”.")

q(63, "Segurança pública: polícias civis (art. 144, § 4º)", 80, "E·P·C",
  "De acordo com o art. 144, § 4º, da Constituição Federal, às polícias civis, dirigidas por delegados de "
  "polícia de carreira, incumbem, ressalvada a competência da União,",
  ["as funções de polícia judiciária e a apuração de infrações penais, exceto as militares",
   "as funções de polícia judiciária e a apuração de infrações penais, inclusive as militares",
   "as funções de polícia ostensiva e a preservação da ordem pública",
   "as funções de polícia judiciária da União e a apuração de infrações penais",
   "as funções de patrulhamento ostensivo das rodovias estaduais"],
  "A",
  "Texto literal do § 4º. Polícia ostensiva e preservação da ordem pública cabem às polícias militares (§ 5º).")

q(64, "Remédios constitucionais: mandado de segurança", 60, "E·P",
  "Um cidadão requereu a uma repartição pública estadual certidão necessária à defesa de direito seu, e o "
  "pedido foi ilegalmente negado pela autoridade competente. Nessa situação, o remédio constitucional cabível "
  "para assegurar a obtenção da certidão é o(a)",
  ["habeas corpus", "habeas data", "mandado de injunção", "mandado de segurança", "ação popular"],
  "D",
  "O direito de certidão (art. 5º, XXXIV, b) é líquido e certo e não é amparado por HC nem por HD: cabe MS "
  "(art. 5º, LXIX). O habeas data serve para conhecer ou retificar dados pessoais em bancos de dados.")

q(65, "Administração Pública: concurso público (art. 37)", 60, "E·P",
  "De acordo com o art. 37 da Constituição Federal, o prazo de validade do concurso público será de",
  ["até um ano, prorrogável uma vez, por igual período",
   "até dois anos, improrrogável",
   "até dois anos, prorrogável uma vez, por igual período",
   "até dois anos, prorrogável por até dois períodos iguais",
   "até quatro anos, improrrogável"],
  "C",
  "Art. 37, III: até dois anos, prorrogável uma vez, por igual período.")

# ───────────────────────── ADMINISTRATIVO ─────────────────────────
q(66, "Poderes administrativos: abuso de poder", 65, "E·P",
  "Um delegado de polícia, competente para determinar a remoção de servidores por necessidade do serviço, "
  "remove um investigador para unidade distante com o único objetivo de puni-lo por desavença pessoal. "
  "Nessa situação, o ato de remoção apresenta vício caracterizado como",
  ["excesso de poder", "desvio de finalidade", "usurpação de função", "omissão administrativa",
   "abuso do poder regulamentar"],
  "B",
  "O agente é competente, mas busca fim diverso do interesse público: desvio de finalidade (desvio de poder). "
  "No excesso de poder, o agente vai além da competência que possui.")

q(67, "Atos administrativos: anulação × revogação", 70, "E·P",
  "A extinção de um ato administrativo ilegal é denominada ______ e produz, em regra, efeitos ______; já a "
  "extinção de um ato válido, por razões de conveniência e oportunidade, é denominada ______ e produz efeitos "
  "______.<br>As lacunas são preenchidas, correta e respectivamente, por:",
  ["revogação — <i>ex tunc</i> — anulação — <i>ex nunc</i>",
   "anulação — <i>ex nunc</i> — revogação — <i>ex tunc</i>",
   "revogação — <i>ex nunc</i> — anulação — <i>ex tunc</i>",
   "cassação — <i>ex tunc</i> — revogação — <i>ex nunc</i>",
   "anulação — <i>ex tunc</i> — revogação — <i>ex nunc</i>"],
  "E",
  "Anulação: ato ilegal, efeitos retroativos (<i>ex tunc</i>). Revogação: ato válido, por conveniência e "
  "oportunidade, efeitos dali em diante (<i>ex nunc</i>).")

q(68, "Responsabilidade civil do Estado (art. 37, § 6º)", 55, "E·P",
  "Durante o deslocamento para uma diligência, o motorista de uma viatura da Polícia Civil, por imprudência, "
  "colide com o veículo de um particular, causando-lhe danos materiais. Nessa situação, de acordo com o "
  "art. 37, § 6º, da Constituição Federal,",
  ["o Estado responde objetivamente pelos danos, assegurado o direito de regresso contra o agente nos casos de "
   "dolo ou culpa",
   "o Estado responde subjetivamente pelos danos, cabendo ao particular comprovar a culpa do agente público",
   "o agente responde direta e objetivamente perante o particular, excluída a responsabilidade do Estado",
   "o Estado responde objetivamente pelos danos, vedado o direito de regresso contra o agente público",
   "o Estado somente responde pelos danos se ficar comprovado o dolo do agente público"],
  "A",
  "Responsabilidade objetiva do Estado (independe de culpa) e responsabilidade subjetiva do agente, cobrada em "
  "ação de regresso se houver dolo ou culpa.")

q(69, "LGPD: hipóteses de não aplicação (art. 4º)", 55, "E·C",
  "Nos termos do art. 4º da Lei nº 13.709/2018 (LGPD), a Lei NÃO se aplica ao tratamento de dados pessoais "
  "realizado para fins exclusivos de",
  ["proteção do crédito", "execução de contrato", "tutela da saúde", "segurança pública",
   "execução de políticas públicas"],
  "D",
  "Art. 4º, III: segurança pública, defesa nacional, segurança do Estado e atividades de investigação e "
  "repressão de infrações penais. As demais são bases legais de tratamento (art. 7º), às quais a LGPD se aplica.")

q(70, "Lei de Acesso à Informação: classificação e prazos", 40, "E",
  "De acordo com a Lei nº 12.527/2011 (Lei de Acesso à Informação), os prazos máximos de restrição de acesso "
  "às informações classificadas como ultrassecreta, secreta e reservada são, respectivamente, de",
  ["30, 20 e 10 anos", "25, 15 e 10 anos", "25, 15 e 5 anos", "20, 10 e 5 anos", "15, 10 e 5 anos"],
  "C",
  "Art. 24, § 1º: ultrassecreta, 25 anos; secreta, 15 anos; reservada, 5 anos.")

# ───────────────────────── DIREITOS HUMANOS ─────────────────────────
q(71, "Uso da força: princípios", 65, "E·C·P",
  "Entre os princípios que orientam o uso da força pelos agentes responsáveis pela aplicação da lei, aquele "
  "segundo o qual o nível de força empregado deve ser compatível com a gravidade da ameaça enfrentada e com o "
  "objetivo legítimo a ser alcançado denomina-se",
  ["legalidade", "necessidade", "proporcionalidade", "responsabilização", "conveniência"],
  "C",
  "Proporcionalidade: a intensidade da força acompanha a gravidade da ameaça. Necessidade: só se usa a força "
  "quando outros meios não bastam. Os quatro princípios do edital: legalidade, necessidade, proporcionalidade "
  "e responsabilização.")

q(72, "Pacto de São José da Costa Rica: liberdade pessoal", 60, "E·P",
  "De acordo com a Convenção Americana sobre Direitos Humanos (Pacto de São José da Costa Rica), toda pessoa "
  "detida ou retida deve ser conduzida,",
  ["sem demora, à presença de um juiz ou outra autoridade autorizada pela lei a exercer funções judiciais",
   "no prazo de até trinta dias, à presença de um juiz ou tribunal competente para julgá-la",
   "sem demora, à presença de um membro do Ministério Público com atribuição criminal",
   "sem demora, à presença da autoridade policial responsável pela condução da investigação",
   "sempre que possível, à presença de um defensor público ou de advogado por ela indicado"],
  "A",
  "Art. 7.5 da Convenção. É o fundamento convencional da audiência de custódia.")

q(73, "Convenção contra a Tortura", 50, "E·P",
  "Nos termos da Convenção contra a Tortura e Outros Tratamentos ou Penas Cruéis, Desumanos ou Degradantes,",
  ["a ameaça ou o estado de guerra podem ser invocados como justificação para a tortura",
   "a definição de tortura alcança atos de particulares praticados sem qualquer participação de agente público",
   "as dores ou os sofrimentos decorrentes unicamente de sanções legítimas são considerados tortura",
   "o Estado pode extraditar pessoa para país onde haja razões substanciais para crer que será torturada",
   "a ordem de um funcionário superior não poderá ser invocada como justificação para a tortura"],
  "E",
  "Art. 2.3: ordem superior não justifica a tortura. Nenhuma circunstância excepcional a justifica (art. 2.2). "
  "A definição exige participação ou aquiescência de agente público e exclui sanções legítimas (art. 1º); "
  "o art. 3º veda a extradição em (D).")

q(74, "Teoria geral: características dos direitos humanos", 50, "E·P",
  "A característica dos direitos humanos segundo a qual os direitos civis e políticos e os direitos econômicos, "
  "sociais e culturais formam um conjunto único, de modo que a violação de um deles compromete a realização "
  "dos demais, denomina-se",
  ["universalidade", "indivisibilidade", "imprescritibilidade", "irrenunciabilidade", "historicidade"],
  "B",
  "Indivisibilidade (e interdependência): os direitos formam um todo. Universalidade: pertencem a todas as "
  "pessoas. Imprescritibilidade: não se perdem pelo decurso do tempo.")

# ───────────────────────── AMAPÁ + LEGISLAÇÃO ─────────────────────────
q(75, "História: Contestado franco-brasileiro e Laudo Suíço", 70, "E",
  "A disputa entre Brasil e França pela região situada entre os rios Oiapoque e Araguari, conhecida como "
  "Contestado franco-brasileiro, foi resolvida em 1900, em favor do Brasil, por meio do",
  ["Tratado de Utrecht", "Tratado de Madri", "Tratado de Petrópolis", "Laudo Suíço", "Tratado de Santo Ildefonso"],
  "D",
  "O Laudo Suíço (1º/12/1900), arbitragem do governo suíço com o Barão do Rio Branco na defesa brasileira, "
  "fixou a fronteira no rio Oiapoque. O Tratado de Utrecht (1713) já apontava esse limite, mas a França o contestava.")

q(76, "História: Território Federal e estadualização", 60, "E",
  "O Território Federal do Amapá foi criado em ______, no governo de Getúlio Vargas, por desmembramento do "
  "estado do ______, e foi transformado em estado pela ______.<br>"
  "As lacunas são preenchidas, correta e respectivamente, por:",
  ["1943 — Amazonas — Constituição de 1988",
   "1943 — Pará — Constituição de 1988",
   "1943 — Pará — Constituição de 1967",
   "1962 — Pará — Constituição de 1988",
   "1900 — Pará — Constituição de 1946"],
  "B",
  "Decreto-Lei nº 5.812, de 13/9/1943, desmembrou a área do Pará. A Constituição de 1988 (ADCT, art. 14) "
  "transformou o Território em Estado.")

q(77, "Geografia: limites e fronteira internacional", 55, "E·C",
  "O estado do Amapá possui fronteira internacional com",
  ["a Guiana Francesa e o Suriname",
   "a Guiana Francesa, apenas",
   "a Guiana Francesa e a Guiana",
   "o Suriname e a Guiana",
   "a Guiana Francesa, o Suriname e a Guiana"],
  "A",
  "Fronteira com a Guiana Francesa (norte) e o Suriname (noroeste). No Brasil, o Amapá limita-se apenas com o "
  "Pará e é banhado pelo oceano Atlântico.")

q(78, "Geografia: unidades de conservação", 45, "E",
  "Criada em 2002 e situada, em sua maior parte, no oeste do Amapá, em área de fronteira com a Guiana Francesa "
  "e o Suriname, a unidade de conservação considerada uma das maiores áreas protegidas de floresta tropical do "
  "mundo é o(a)",
  ["Parque Nacional do Cabo Orange",
   "Reserva Biológica do Lago Piratuba",
   "Estação Ecológica de Maracá-Jipioca",
   "Floresta Nacional do Amapá",
   "Parque Nacional Montanhas do Tumucumaque"],
  "E",
  "O Parque Nacional Montanhas do Tumucumaque (2002) é o maior parque nacional do Brasil. O Cabo Orange fica "
  "no litoral norte, na foz do Oiapoque.")

q(79, "Lei nº 14.735/2023: cargos da polícia civil", 75, "E·C",
  "De acordo com a Lei nº 14.735/2023 (Lei Orgânica Nacional das Polícias Civis), o quadro de servidores da "
  "polícia civil é integrado pelos cargos efetivos de delegado de polícia, de oficial investigador de polícia "
  "e, se o órgão central de perícia oficial de natureza criminal estiver integrado na estrutura da polícia "
  "civil, de",
  ["escrivão de polícia", "agente de polícia", "papiloscopista policial", "perito oficial criminal",
   "médico-legista"],
  "D",
  "Art. 19 da Lei 14.735/2023: delegado de polícia, oficial investigador de polícia e perito oficial criminal "
  "(este, se a perícia integrar a polícia civil). Os antigos cargos de agente e escrivão foram reunidos no de "
  "oficial investigador.")

q(80, "Regime disciplinar do servidor estadual (Lei nº 0066/1993)", 60, "E",
  "Um Oficial Investigador da Polícia Civil do Amapá, já punido com advertência, reincide na mesma falta "
  "disciplinar. Considerando o regime disciplinar dos servidores públicos civis do Estado do Amapá "
  "(Lei nº 0066/1993), a penalidade cabível, nessa situação, é a de",
  ["demissão", "advertência", "disponibilidade", "destituição de cargo em comissão", "suspensão"],
  "E",
  "A reincidência em falta punida com advertência leva à suspensão. ATENÇÃO: questão construída por "
  "espelhamento do art. 130 da Lei 8.112/90, porque não consegui abrir o texto da lei estadual. Confira o "
  "artigo correspondente na Lei 0066/1993 antes de memorizar.")

# ───────────────────────── tópicos reserva ─────────────────────────
RESERVA = {
    "LÍNGUA PORTUGUESA": "regência verbal (60%); reescrita e frases corretas × incorretas (55%); tempos e modos verbais (45%); "
                         "acentuação e ortografia (35%); adequação da linguagem e pronomes de tratamento (35%)",
    "RACIOCÍNIO LÓGICO-MATEMÁTICO": "Leis de De Morgan (55%); diagramas de conjuntos (45%); arranjos e permutações (45%)",
    "NOÇÕES DE ESTATÍSTICA E ANÁLISE DE DADOS": "união e independência de eventos (55%); frequência relativa e acumulada (50%); "
                                                 "quartis e percentis (45%); tipos de variáveis, população e amostra (40%); "
                                                 "visualização de dados (35%); análise espacial (30%)",
    "NOÇÕES DE CONTABILIDADE E ANÁLISE FINANCEIRA": "estrutura do balanço patrimonial (60%); DRE (55%); débito, crédito e "
                                                     "natureza das contas (50%); endividamento (50%); análise vertical e horizontal (45%); "
                                                     "interposição de pessoas e ocultação de bens (45%); DFC (40%)",
    "NOÇÕES DE INFORMÁTICA": "phishing e engenharia social (65%); PROCV, PROCX e SE (60%); firewall e antivírus (55%); "
                             "certificado digital (50%); autenticação, logs e controle de acesso (50%); Teams e Meet (40%); "
                             "intranet e topologias (40%); PowerPoint (30%)",
    "DIREITO PENAL E LEGISLAÇÃO PENAL ESPECIAL": "peculato e corrupção (60%); crimes contra a pessoa (55%); furto × roubo (55%); "
                                                  "Lei de Drogas (50%); Lei Maria da Penha (50%); concurso de pessoas (45%); "
                                                  "dolo e culpa (45%); princípios (40%)",
    "DIREITO PROCESSUAL PENAL E LEGISLAÇÃO PROCESSUAL PENAL ESPECIAL": "prisão preventiva e cautelares diversas (55%); "
                                                                         "busca e apreensão (50%); colaboração premiada (50%); "
                                                                         "reconhecimento de pessoas (45%); infiltração de agentes (45%); "
                                                                         "sigilos bancário e fiscal (45%); captação ambiental (40%)",
    "DIREITO CONSTITUCIONAL": "garantias do preso e direito ao silêncio (55%); habeas corpus (50%); estabilidade e acumulação "
                              "de cargos (50%); princípios fundamentais (40%)",
    "DIREITO ADMINISTRATIVO": "atributos do ato administrativo (55%); poder de polícia (55%); agentes públicos (45%); "
                              "princípios (45%); improbidade administrativa (40%); administração direta e indireta (40%)",
    "DIREITOS HUMANOS": "Declaração Universal (50%); pessoas privadas de liberdade (45%); direitos humanos na Constituição e "
                        "tratados (45%); Comissão × Corte Interamericana (40%); grupos vulneráveis (35%)",
    "HISTÓRIA DO AMAPÁ, GEOGRAFIA DO AMAPÁ E LEGISLAÇÃO INSTITUCIONAL": "Lei Orgânica da PC-AP (55%); manganês, ICOMI e ciclos "
                                                                          "econômicos (50%); municípios e divisão político-administrativa (40%); "
                                                                          "clima e hidrografia (40%); Amazônia Legal e faixa de fronteira (40%)",
}

REDACAO_TEMAS = [
    ("Inteligência artificial e tecnologia na segurança pública (tema deste simulado)", 30),
    ("Golpes digitais e crimes cibernéticos", 25),
    ("Proteção de dados e segurança da informação", 15),
    ("Crime organizado e criminalidade contemporânea", 12),
    ("Questões ambientais e desenvolvimento socioeconômico", 10),
    ("Outros recortes dos eixos do edital", 8),
]
