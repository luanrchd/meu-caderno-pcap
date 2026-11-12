# -*- coding: utf-8 -*-
"""Gera o PDF do Simulado-Palpite PC-AP 2026.

Uso: python3 gerar_simulado.py  (requer Node + Playwright/Chromium para imprimir o HTML)
"""
import collections
import os
import subprocess
from math import comb

from questoes import DISCIPLINAS, Q, REDACAO_TEMAS, RESERVA, TEXTO_LP

AQUI = os.path.dirname(os.path.abspath(__file__))
HTML = os.path.join(AQUI, "simulado-palpite-pcap-2026.html")
PDF = os.path.join(AQUI, "simulado-palpite-pcap-2026.pdf")

# ───────── verificações ─────────
assert [x["n"] for x in Q] == list(range(1, 81)), "numeração"
gab = "".join(x["gab"] for x in Q)
cont = collections.Counter(gab)
assert all(cont[l] == 16 for l in "ABCDE"), cont
for i in range(len(gab) - 3):
    assert len(set(gab[i:i + 4])) > 1, f"4 letras iguais seguidas a partir da questão {i + 1}"


def correta(n):
    x = Q[n - 1]
    return x["alts"]["ABCDE".index(x["gab"])]


# contas das questões numéricas
assert abs(1.20 * 0.75 - 0.90) < 1e-9 and correta(13) == "diminuiu 10%"
assert 360 / (4 * 6 * (240 / (6 * 8 * 5))) == 15 and correta(14) == "15"
assert comb(6, 3) * comb(4, 2) == 120 and correta(15) == "120"
partes = [1 / 2, 1 / 3, 1 / 6]
assert round(12000 * partes[1] / sum(partes), 2) == 4000 and correta(16) == "4.000,00"
vals = [0] * 2 + [1] * 5 + [2] * 7 + [3] * 4 + [4] * 2
assert sum(vals) / 20 == 1.95 and (vals[9] + vals[10]) / 2 == 2 and correta(17) == "1,95 e 2"
assert round(4 / 25, 6) == 0.16 and correta(18) == "16%"
assert abs(0.1 * 0.9 / (0.1 * 0.9 + 0.9 * 0.1) - 0.5) < 1e-9 and correta(19) == "50%"
assert (12 - 1.5 * 8, 20 + 1.5 * 8) == (0, 32) and correta(20) == "34 boletins"
assert (round(45 * 100000 / 150000, 6), round(24 * 100000 / 60000, 6)) == (30, 40) and correta(22) == "30 e 40"
assert (20 + 80 + 150 + 250) - (300 + 320) == -120 and "120.000" in correta(25)
assert (30000 - 12000 - 3000, 10000 - 3000) == (15000, 7000) and correta(27) == "15.000,00 e 7.000,00"
assert (400 / 250, (400 - 150) / 250) == (1.6, 1.0) and correta(28) == "1,60 e 1,00"
assert (380 - 200) - (96 - 60) == 144 and correta(29) == "144.000,00"
assert 25 + 30 + 40 == 95 and correta(35) == "95"

# cobertura esperada
esperado = {}
for nome, a, b in DISCIPLINAS:
    ps = [x["p"] for x in Q if a <= x["n"] <= b]
    esperado[nome] = (sum(ps) / 100, len(ps))
tot = sum(v[0] for v in esperado.values())
print("Gabarito:", gab)
print("Cobertura esperada: %.1f de 80 (%.0f%%)" % (tot, tot / 80 * 100))

def bonito(nome):
    """Nome da disciplina em caixa mista, preservando nomes próprios."""
    t = nome.capitalize()
    for a, b in (("amapá", "Amapá"), ("geografia", "Geografia"), ("legislação institucional", "Legislação Institucional")):
        t = t.replace(a, b)
    return t


# ───────── HTML ─────────
CSS = r"""
@page { size: A4; margin: 16mm 14mm 16mm 14mm; }
* { box-sizing: border-box; }
html { font-family: 'Liberation Sans', Arial, 'DejaVu Sans', sans-serif; font-size: 10pt; color: #111; }
body { margin: 0; line-height: 1.28; }
h1, h2, h3 { margin: 0; }
.pagina { break-before: page; }
.capa { text-align: center; }
.capa .faixa { border: 2px solid #111; padding: 14px 10px; margin-top: 4mm; }
.capa h1 { font-size: 21pt; letter-spacing: .5px; }
.capa h2 { font-size: 13pt; font-weight: normal; margin-top: 6px; }
.capa .aviso { margin: 10px 0 0; font-size: 9.5pt; border: 1px solid #111; padding: 6px 8px; background: #eee; }
.capa table { margin: 12px auto 0; border-collapse: collapse; width: 100%; font-size: 9.5pt; }
.capa th, .capa td { border: 1px solid #111; padding: 4px 6px; text-align: left; }
.capa th { background: #ddd; }
.capa td.c, .capa th.c { text-align: center; }
.instr { text-align: left; margin-top: 12px; font-size: 9.6pt; }
.instr h3 { font-size: 10.5pt; margin-bottom: 4px; text-align: center; }
.instr ol { margin: 0; padding-left: 18px; }
.instr li { margin-bottom: 3px; }
.cols { column-count: 2; column-gap: 9mm; column-rule: 1px solid #999; }
.disc { font-weight: bold; text-align: center; background: #ddd; border: 1px solid #111; padding: 4px 6px;
        margin: 0 0 8px; font-size: 10pt; break-after: avoid; }
.disc.meio { margin-top: 12px; }
.q { break-inside: avoid; margin-bottom: 9px; text-align: justify; }
.q .num { font-weight: bold; display: block; margin-bottom: 2px; }
.q .alts { margin: 5px 0 0; }
.q .alt { display: flex; gap: 5px; margin-bottom: 2px; text-align: left; }
.q .alt .l { flex: 0 0 auto; }
.texto { border: 1px solid #111; padding: 7px 9px; margin-bottom: 10px; text-align: justify; }
.texto h3 { text-align: center; font-size: 10.5pt; margin-bottom: 5px; }
.texto p { margin: 0 0 5px; text-indent: 0; }
.texto p b.par { font-size: 8pt; vertical-align: super; margin-right: 3px; }
.texto .fonte { font-size: 8.3pt; text-align: right; margin: 0; }
.lead { font-style: italic; margin: 0 0 8px; break-after: avoid; }
table.dados { border-collapse: collapse; margin: 6px auto; font-size: 9.6pt; }
table.dados th, table.dados td { border: 1px solid #111; padding: 2px 8px; text-align: center; }
table.dados th { background: #e6e6e6; text-align: left; }
.mono { font-family: 'Liberation Mono', 'DejaVu Sans Mono', monospace; font-size: 9.6pt; white-space: nowrap; }
.titulo { font-size: 13pt; font-weight: bold; text-align: center; border-bottom: 2px solid #111; padding-bottom: 4px;
          margin-bottom: 10px; }
.red p { text-align: justify; margin: 0 0 7px; }
.red .tema { border: 2px solid #111; padding: 8px; font-weight: bold; text-align: center; margin: 9px 0; font-size: 10.5pt; }
.red .mot { border: 1px solid #111; padding: 6px 9px; margin-bottom: 7px; }
.red .mot b { display: block; margin-bottom: 2px; }
.folha { width: 100%; border-collapse: collapse; margin-top: 4px; }
.folha td { border-bottom: 1px solid #333; height: 7.55mm; }
.folha td.n { width: 8mm; font-size: 8pt; text-align: center; border-right: 1px solid #333; color: #333; }
.folha tr:first-child td { border-top: 1px solid #333; }
.cartao { display: grid; grid-template-columns: repeat(4, 1fr); gap: 0 7mm; margin-top: 8px; }
.cartao .lin { display: flex; align-items: center; gap: 4px; padding: 2.2px 0; border-bottom: 1px dotted #999; }
.cartao .lin .nq { width: 6.5mm; font-weight: bold; text-align: right; margin-right: 2px; }
.cartao .b { width: 5.3mm; height: 5.3mm; border: 1px solid #111; border-radius: 50%; font-size: 7.3pt;
             display: inline-flex; align-items: center; justify-content: center; }
.gabtab { width: 100%; border-collapse: collapse; font-size: 10pt; margin-bottom: 10px; }
.gabtab td { border: 1px solid #111; text-align: center; padding: 3px 0; width: 5%; }
.gabtab td.n { background: #ddd; font-size: 8.5pt; }
.gabtab td.g { font-weight: bold; }
.com { break-inside: avoid; margin-bottom: 6px; text-align: justify; font-size: 9.4pt; }
.com b.nq { display: inline-block; min-width: 13mm; }
.dh { font-weight: bold; background: #ddd; border: 1px solid #111; padding: 3px 6px; margin: 9px 0 6px;
      font-size: 9.6pt; break-after: avoid; }
table.mapa { width: 100%; border-collapse: collapse; font-size: 8.7pt; margin-bottom: 8px; }
table.mapa th, table.mapa td { border: 1px solid #111; padding: 2.5px 5px; text-align: left; vertical-align: top; }
table.mapa th { background: #ddd; }
table.mapa td.c, table.mapa th.c { text-align: center; white-space: nowrap; }
table.mapa tr.sub td { background: #eee; font-weight: bold; }
table.mapa tr { break-inside: avoid; }
.nota { font-size: 9.4pt; text-align: justify; margin: 0 0 6px; }
.nota li { margin-bottom: 3px; }
ul.nota, ol.nota { padding-left: 18px; }
.caixa { border: 1px solid #111; padding: 7px 9px; margin: 8px 0; background: #f2f2f2; font-size: 9.4pt; }
"""


def faixa(n):
    for nome, a, b in DISCIPLINAS:
        if a <= n <= b:
            return nome, a, b


def html_questao(x):
    alts = "".join(
        f"<div class='alt'><span class='l'>({l})</span><span>{t}</span></div>"
        for l, t in zip("ABCDE", x["alts"]))
    return (f"<div class='q'><span class='num'>{x['n']}</span>{x['enun']}"
            f"<div class='alts'>{alts}</div></div>")


partes_html = []

# capa
linhas = "".join(
    f"<tr><td>{bonito(nome)}</td><td class='c'>{a} a {b}</td>"
    f"<td class='c'>{b - a + 1}</td></tr>" for nome, a, b in DISCIPLINAS)
partes_html.append(f"""
<section class='capa'>
  <div class='faixa'>
    <h1>SIMULADO-PALPITE</h1>
    <h2>POLÍCIA CIVIL DO ESTADO DO AMAPÁ · Edital nº 001/2026</h2>
    <h2><b>OFICIAL INVESTIGADOR DE POLÍCIA CIVIL</b></h2>
    <h2>Prova Objetiva (80 questões) e Prova Discursiva (Redação) · formato Cesgranrio</h2>
  </div>
  <p class='aviso'><b>Material de treino.</b> Não é prova oficial e não contém questões da Fundação Cesgranrio.
  As questões foram escritas para este simulado, no formato da banca, sobre os tópicos do edital com maior
  probabilidade estimada de cobrança. O mapa de probabilidades está no fim do caderno.</p>
  <table>
    <tr><th>Disciplina</th><th class='c'>Questões</th><th class='c'>Pontos</th></tr>
    {linhas}
    <tr><th>Total da Prova Objetiva</th><th class='c'>1 a 80</th><th class='c'>80</th></tr>
    <tr><td>Redação (25 a 30 linhas)</td><td class='c'>—</td><td class='c'>100</td></tr>
  </table>
  <div class='instr'>
    <h3>LEIA ATENTAMENTE AS INSTRUÇÕES ABAIXO</h3>
    <ol>
      <li>Este caderno contém o enunciado das 80 questões objetivas, cada uma com cinco alternativas, (A), (B),
      (C), (D) e (E), das quais apenas uma responde adequadamente ao quesito proposto, e a proposta de Redação.</li>
      <li>O tempo disponível para as duas provas é de 5 (cinco) horas e 30 (trinta) minutos, incluído o tempo para
      a marcação do cartão-resposta e para a transcrição da Redação. Se você tem tempo adicional deferido, some-o.</li>
      <li>Cada questão vale 1 ponto. Não há desconto por resposta errada: não deixe questão em branco.</li>
      <li>É eliminado o candidato com menos de 48 pontos na Prova Objetiva, com nota zero em qualquer disciplina
      ou com menos de 60 pontos na Redação.</li>
      <li>Use caneta esferográfica de tinta preta, fabricada em material transparente, como no dia da prova.</li>
      <li>Faça o simulado de uma só vez, sem consulta, no horário da prova real, com o mesmo lanche e as mesmas
      pausas que você pretende usar no dia.</li>
      <li>Só consulte o gabarito e o mapa de probabilidades depois de marcar o cartão-resposta.</li>
    </ol>
  </div>
</section>
""")

# caderno de questões
partes_html.append("<section class='pagina cols'>")
for nome, a, b in DISCIPLINAS:
    classe = "disc" if a == 1 else "disc meio"
    partes_html.append(f"<div class='{classe}'>{nome}</div>")
    if a == 1:
        pars = "".join(f"<p><b class='par'>{i}</b>{t}</p>" for i, t in enumerate(TEXTO_LP, 1))
        partes_html.append(
            "<p class='lead'>Considere o texto a seguir para responder às questões de 1 a 3 e à questão 7.</p>"
            f"<div class='texto'><h3>O rastro que os dados deixam</h3>{pars}"
            "<p class='fonte'>Texto elaborado para este simulado.</p></div>")
    for x in Q[a - 1:b]:
        partes_html.append(html_questao(x))
partes_html.append("</section>")

# redação
linhas_folha = "".join(f"<tr><td class='n'>{i}</td><td></td></tr>" for i in range(1, 31))
partes_html.append(f"""
<section class='pagina red'>
  <div class='titulo'>PROVA DISCURSIVA — REDAÇÃO</div>
  <div class='mot'><b>Texto I</b>Sistemas de reconhecimento facial e de análise automatizada de dados vêm sendo
  adotados por órgãos de segurança pública para localizar foragidos, identificar suspeitos e orientar o
  policiamento. Seus defensores destacam o ganho de rapidez e de alcance das investigações, sobretudo onde o
  efetivo policial é reduzido.</div>
  <div class='mot'><b>Texto II</b>Especialistas alertam que esses sistemas podem errar mais em relação a
  determinados grupos da população e que o tratamento de dados pessoais em larga escala, sem regras claras e
  sem supervisão humana, ameaça a privacidade e a presunção de inocência de pessoas que nada devem à Justiça.</div>
  <p style='font-size:8.5pt;text-align:right'>Textos elaborados para este simulado.</p>
  <p>Com base nos textos motivadores e em seus conhecimentos, redija um texto dissertativo-argumentativo, em
  norma-padrão da língua portuguesa, sobre o tema a seguir.</p>
  <div class='tema'>O uso de inteligência artificial e de reconhecimento facial na segurança pública: entre a
  eficiência da investigação e a proteção dos direitos fundamentais</div>
  <p><b>Instruções:</b> (a) o texto deve ter no mínimo 25 e no máximo 30 linhas; (b) deve apresentar introdução,
  desenvolvimento e conclusão; (c) não copie trechos dos textos motivadores; (d) não assine nem identifique a
  folha de redação; (e) escreva com letra legível, a caneta de tinta preta; (f) textos que fujam ao tema ou ao
  tipo dissertativo-argumentativo recebem nota zero.</p>
  <p><b>Critérios de avaliação (edital):</b> adequação ao tema e ao tipo textual, coesão, argumentação e domínio
  da norma-padrão da língua escrita. Valor: 100 pontos. Nota mínima: 60 pontos.</p>
</section>
<section class='pagina'>
  <div class='titulo'>FOLHA DE REDAÇÃO</div>
  <table class='folha'>{linhas_folha}</table>
</section>
""")

# cartão-resposta
cols = []
for c in range(4):
    lin = "".join(
        f"<div class='lin'><span class='nq'>{n}</span>" + "".join(f"<span class='b'>{l}</span>" for l in "ABCDE") + "</div>"
        for n in range(c * 20 + 1, c * 20 + 21))
    cols.append(f"<div>{lin}</div>")
partes_html.append(f"""
<section class='pagina'>
  <div class='titulo'>CARTÃO-RESPOSTA</div>
  <p class='nota'>Preencha completamente o círculo da alternativa escolhida, a caneta preta. Passe as respostas
  ao fim de cada bloco de disciplinas, conferindo o número da questão antes de marcar. Marcação dupla ou rasura
  anula a questão.</p>
  <div class='cartao'>{''.join(cols)}</div>
  <div class='caixa' style='margin-top:14px'><b>Controle de tempo</b> (anote o horário real em cada ponto):
  início ______ · fim do bloco 1 ______ · fim da redação ______ · fim das exatas ______ ·
  fim das 80 questões ______ · entrega ______</div>
</section>
""")

# gabarito
tab = []
for ini in range(1, 81, 20):
    nums = "".join(f"<td class='n'>{n}</td>" for n in range(ini, ini + 20))
    gabs = "".join(f"<td class='g'>{Q[n - 1]['gab']}</td>" for n in range(ini, ini + 20))
    tab.append(f"<tr>{nums}</tr><tr>{gabs}</tr>")
desemp = "".join(
    f"<tr><td>{bonito(nome)}</td><td class='c'>{a} a {b}</td><td class='c'>{b - a + 1}</td>"
    f"<td class='c'>&nbsp;</td></tr>" for nome, a, b in DISCIPLINAS)
partes_html.append(f"""
<section class='pagina'>
  <div class='titulo'>GABARITO</div>
  <table class='gabtab'>{''.join(tab)}</table>
  <div class='dh'>FOLHA DE DESEMPENHO</div>
  <table class='mapa'>
    <tr><th>Disciplina</th><th class='c'>Questões</th><th class='c'>Total</th><th class='c' style='width:22mm'>Acertos</th></tr>
    {desemp}
    <tr class='sub'><td>Prova Objetiva (mínimo para não ser eliminado: 48)</td><td class='c'>1 a 80</td><td class='c'>80</td><td></td></tr>
  </table>
  <p class='nota'>Para cada erro, anote a causa: (1) não sabia o conteúdo; (2) sabia, mas li errado o comando;
  (3) errei a conta; (4) fiquei entre duas e troquei; (5) faltou tempo. As causas 2, 3 e 4 se corrigem com o
  protocolo de leitura, não com mais estudo.</p>
</section>
""")

# gabarito comentado
partes_html.append("<section class='pagina'><div class='titulo'>GABARITO COMENTADO</div>")
for nome, a, b in DISCIPLINAS:
    partes_html.append(f"<div class='dh'>{nome}</div>")
    for x in Q[a - 1:b]:
        partes_html.append(f"<div class='com'><b class='nq'>{x['n']}. ({x['gab']})</b>{x['com']}</div>")
partes_html.append("""
<div class='dh'>REDAÇÃO — ROTEIRO DE CORREÇÃO</div>
<ul class='nota'>
  <li><b>Tese possível:</b> a tecnologia amplia a capacidade de investigar, mas só é legítima com regras claras,
  supervisão humana e controle externo.</li>
  <li><b>Argumento 1 (eficiência):</b> ganho de rapidez e de alcance na localização de foragidos e no cruzamento
  de dados; dever constitucional do Estado de prestar segurança pública (art. 144 da Constituição).</li>
  <li><b>Argumento 2 (limites):</b> risco de erro e de viés, vigilância em massa e ofensa à intimidade
  (art. 5º, X e XII, da Constituição); a LGPD remete o tratamento de dados para segurança pública a lei
  específica, com medidas proporcionais e estritamente necessárias (art. 4º, III e § 1º).</li>
  <li><b>Conclusão:</b> retome a tese e indique caminhos: regulação específica, auditoria dos sistemas,
  confirmação humana antes de qualquer medida restritiva e capacitação dos agentes.</li>
  <li><b>Confira no seu texto:</b> 25 a 30 linhas; quatro parágrafos; as palavras-chave do tema em todos os
  parágrafos; nenhum trecho copiado dos textos motivadores; nenhuma marca de identificação.</li>
</ul>
</section>
""")

# mapa de probabilidades
partes_html.append(f"""
<section class='pagina'>
  <div class='titulo'>MAPA DE PROBABILIDADES</div>
  <p class='nota'><b>O que o número significa.</b> P é a minha estimativa da chance de o tópico aparecer em pelo
  menos uma questão da disciplina na prova real. É uma estimativa fundamentada, não uma frequência medida: não
  tive acesso a um banco de questões da Cesgranrio para contar ocorrências.</p>
  <p class='nota'><b>De onde vem a estimativa.</b> Quatro fontes, indicadas na coluna Base:</p>
  <ul class='nota'>
    <li><b>E — edital:</b> o tópico é item expresso do conteúdo programático; quanto mais detalhado o item, maior o peso.</li>
    <li><b>B — banca:</b> o tópico é recorrente nas provas da Cesgranrio (bancos, Petrobras, Transpetro, IBGE).</li>
    <li><b>P — policial:</b> o tópico é recorrente em provas de carreiras policiais de outras bancas.</li>
    <li><b>C — cargo:</b> o tópico está ligado ao perfil do edital (rastro financeiro, rastro digital, prova e legalidade).</li>
  </ul>
  <p class='nota'><b>Único dado medido que encontrei:</b> levantamento publicado pelo Qconcursos com 310 questões
  de raciocínio lógico da Cesgranrio (nível médio) aponta 41% de “raciocínio matemático” (aritmética, porcentagem,
  proporção), 26 questões de análise combinatória e 20 de sequências. Sequências não constam deste edital.</p>
  <div class='caixa'><b>Cobertura esperada:</b> a soma das probabilidades indica que cerca de {tot:.0f} dos 80
  tópicos deste simulado ({tot / 80 * 100:.0f}%) devem aparecer na prova real. Considere uma margem de 55% a 70%.
  Isso mede coincidência de tópico e de formato, não de enunciado: nenhuma questão será igual.</div>
  <div class='dh'>PROBABILIDADE POR QUESTÃO</div>
  <table class='mapa'>
    <tr><th class='c'>Nº</th><th>Tópico cobrado</th><th class='c'>P</th><th class='c'>Base</th></tr>
""")
for nome, a, b in DISCIPLINAS:
    e, n = esperado[nome]
    partes_html.append(
        f"<tr class='sub'><td colspan='4'>{nome} — cobertura esperada: {e:.1f} de {n} questões "
        f"({e / n * 100:.0f}%)</td></tr>")
    for x in Q[a - 1:b]:
        partes_html.append(
            f"<tr><td class='c'>{x['n']}</td><td>{x['topico']}</td><td class='c'>{x['p']}%</td>"
            f"<td class='c'>{x['base']}</td></tr>")
partes_html.append("</table></section>")

res = "".join(f"<tr><td>{bonito(nome)}</td><td>{RESERVA[nome]}</td></tr>" for nome, a, b in DISCIPLINAS)
temas = "".join(f"<tr><td>{t}</td><td class='c'>{p}%</td></tr>" for t, p in REDACAO_TEMAS)
partes_html.append(f"""
<section class='pagina'>
  <div class='titulo'>TÓPICOS RESERVA E TEMAS DE REDAÇÃO</div>
  <p class='nota'>Tópicos que ficaram fora do simulado, mas têm chance relevante de aparecer. Use-os na revisão
  das disciplinas em que a cobertura esperada é menor.</p>
  <table class='mapa'><tr><th style='width:34%'>Disciplina</th><th>Tópicos reserva (P estimada)</th></tr>{res}</table>
  <div class='dh'>REDAÇÃO — DISTRIBUIÇÃO ESTIMADA ENTRE OS EIXOS DO EDITAL</div>
  <table class='mapa'><tr><th>Eixo temático</th><th class='c'>P</th></tr>{temas}</table>
  <p class='nota'>Os percentuais dos temas somam 100% e são igualmente estimativas. Treine uma estrutura que
  sirva a qualquer eixo: tese, dois argumentos e repertório jurídico reaproveitável (art. 144 e art. 5º, X e XII,
  da Constituição; LGPD; Marco Civil da Internet).</p>
  <div class='caixa'><b>Limites deste material.</b> (1) A Cesgranrio não tem histórico conhecido de provas
  policiais; em Direito, a previsão se apoia no edital e no padrão de outras bancas. (2) A questão 80 foi
  construída por espelhamento da Lei 8.112/90 e precisa ser conferida na Lei estadual nº 0066/1993. (3) Confira
  na lei seca todo prazo, pena e número antes de memorizar a partir do gabarito comentado.</div>
</section>
""")

doc = f"""<!doctype html><html lang='pt-BR'><head><meta charset='utf-8'>
<title>Simulado-Palpite PC-AP 2026 — Oficial Investigador</title><style>{CSS}</style></head>
<body>{''.join(partes_html)}</body></html>"""
with open(HTML, "w", encoding="utf-8") as f:
    f.write(doc)

JS = r"""
const { chromium } = require('playwright');
(async () => {
  const [html, pdf] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + html);
  await p.pdf({
    path: pdf, format: 'A4', printBackground: true, displayHeaderFooter: true,
    headerTemplate: '<div style="font-size:7.5px;width:100%;text-align:center;color:#444;font-family:Arial">Simulado-Palpite · PC-AP 2026 · Oficial Investigador de Polícia Civil · material de treino</div>',
    footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#444;font-family:Arial"><span class="pageNumber"></span></div>',
    margin: { top: '16mm', bottom: '16mm', left: '14mm', right: '14mm' },
  });
  await b.close();
})();
"""
js_path = os.path.join(AQUI, "_imprimir.js")
with open(js_path, "w") as f:
    f.write(JS)
try:
    subprocess.run(["node", js_path, HTML, PDF], check=True,
                   env={**os.environ, "NODE_PATH": subprocess.run(
                       ["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()})
finally:
    os.remove(js_path)
print("PDF:", PDF)
