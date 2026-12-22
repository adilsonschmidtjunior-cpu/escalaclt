# Guias do EscalaCLT. Executado de dentro do build_site.py (usa page, strip, BASE, EMAIL).

def cta(modelo, texto):
    return f'<p><a class="cta" href="/?modelo={modelo}">{texto} →</a></p><p class="hint">Abre o gerador já preenchido com este exemplo. Depois é só trocar pelos nomes e horários da sua equipe.</p>'

def faq_block(items):
    h = '<h2>Perguntas frequentes</h2>\n<div class="faq">\n' + ''.join(
        f'<details><summary>{q}</summary><p>{a}</p></details>\n' for q, a in items) + '</div>\n'
    return h

def faq_schema(items):
    import re
    clean = lambda t: re.sub('<[^>]+>', '', t)
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": clean(q),
            "acceptedAnswer": {"@type": "Answer", "text": clean(a)}} for q, a in items]}

def related(cur):
    links = [(u, t) for u, t in GUIDES if u != cur]
    return '<h2>Outros guias</h2><ul class="rel">' + ''.join(f'<li><a href="/{u}">{t}</a></li>' for u, t in links) + '</ul>'

GUIDES = [
    ('como-fazer-escala-de-trabalho', 'Como fazer escala de trabalho: passo a passo'),
    ('escala-5x2', 'Escala 5x2: como montar, com exemplo de semana'),
    ('escala-12x36', 'Escala 12x36: regras e como montar'),
    ('folga-domingo-comercio', 'Folga no domingo no comércio: a regra e o rodízio'),
    ('escala-meio-periodo', 'Escala de meio período: regras e exemplo'),
    ('calculo-escala-5x2', 'Cálculo da escala 5x2: horas por dia, folgas no mês e divisor'),
    ('minha-escala-esta-certa', 'Minha escala está certa? Verificador da escala de trabalho'),
    ('escala-6x2', 'Escala 6x2: como funciona e se ainda é permitida'),
    ('escala-4x2', 'Escala 4x2: como funciona e se cabe na lei nova'),
    ('escala-revezamento-3-turnos', 'Escala de revezamento em 3 turnos: como montar'),
    ('escala-mensal-para-imprimir', 'Escala mensal de trabalho para imprimir'),
]

def guide(slug, title, seo_title, desc, sub, body, faq, modelo, cta_txt):
    html = strip(title, sub) + '<main class="band"><div class="wrap doc">' + body + cta(modelo, cta_txt) + faq_block(faq) + related(slug) + \
        '<p class="hint">Este guia usa as regras gerais da CLT e da Constituição em dezembro de 2026. Convenções e acordos coletivos podem ter regras próprias para a sua categoria. Não é orientação jurídica.</p></div></main>'
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": title, "description": desc, "inLanguage": "pt-BR",
         "datePublished": "2026-12-04", "dateModified": "2026-12-04", "mainEntityOfPage": f"{BASE}/{slug}",
         "author": {"@type": "Organization", "name": "EscalaCLT"}, "publisher": {"@type": "Organization", "name": "EscalaCLT"}},
        faq_schema(faq)]}
    page(slug, seo_title, desc, html, '', schema)

# ---------- 1. Pilar: como fazer escala de trabalho ----------
body = '''
<p><b>Resumo:</b> para montar a escala do mês, você precisa de cinco números: o horário da loja em cada dia, os turnos, quantas pessoas cada turno precisa, quantos dias cada pessoa trabalha por semana e a regra de domingos. Com eles, a escala sai em minutos. Abaixo está o passo a passo, com a conta de quantas pessoas você precisa.</p>

<h2>1. Anote o horário de funcionamento de cada dia</h2>
<p>Escreva a hora em que a loja abre e fecha de segunda a domingo. É comum o domingo e os feriados terem horário menor. Esse horário define quantos turnos você precisa: uma loja aberta das 9h às 21h (12 horas) não cabe num turno só, porque ninguém pode trabalhar mais de 8 horas por dia, mais o intervalo.</p>
<p>Marque também os dias em que a loja não abre: feriados estaduais e municipais, aniversário da cidade, inventário. Esses dias não gastam as folgas da semana, porque feriado é um descanso a mais.</p>

<h2>2. Defina os turnos</h2>
<p>O mais comum é ter dois turnos que se cruzam no meio do dia:</p>
<ul>
<li><b>Abertura:</b> começa quando a loja abre. Das 9h às 18h são 8 horas de trabalho e 1 hora de almoço.</li>
<li><b>Fechamento:</b> termina quando a loja fecha. Das 12h às 21h, também 8 horas mais o almoço.</li>
<li><b>Intermediário (opcional):</b> um horário fixo para reforçar o pico, por exemplo das 11h às 20h.</li>
</ul>
<p>O intervalo de almoço não conta como hora trabalhada (CLT, art. 71). Quem faz 8 horas fica 9 horas na loja.</p>

<h2>3. Decida o mínimo de pessoas por turno</h2>
<p>Pense no pior momento de cada turno: quantas pessoas você precisa para atender, cuidar do caixa e repor? Esse é o mínimo. Seja realista: mínimo alto demais faz a conta não fechar e obriga a contratar.</p>

<h2>4. Faça a conta de quantas pessoas você precisa</h2>
<p>Na escala 5x2, cada pessoa trabalha 5 dos 7 dias da semana. Então:</p>
<p style="font-size:19px"><b>pessoas necessárias = (pessoas por dia × 7) ÷ 5</b></p>
<div class="scroll"><table>
<thead><tr><th>Pessoas por dia</th><th>Conta</th><th>Equipe mínima</th></tr></thead>
<tbody>
<tr><td>2 (1 abre, 1 fecha)</td><td>2 × 7 ÷ 5 = 2,8</td><td>3 pessoas</td></tr>
<tr><td>3</td><td>3 × 7 ÷ 5 = 4,2</td><td>5 pessoas</td></tr>
<tr><td>4 (2 abrem, 2 fecham)</td><td>4 × 7 ÷ 5 = 5,6</td><td>6 pessoas</td></tr>
<tr><td>6</td><td>6 × 7 ÷ 5 = 8,4</td><td>9 pessoas</td></tr>
</tbody></table></div>
<p>Arredonde sempre para cima. E reserve uma folga para férias e faltas: com a equipe no limite exato, qualquer atestado deixa um turno descoberto.</p>

<h2>5. Distribua as folgas</h2>
<p>A partir de 16/12/2026, cada pessoa tem direito a 2 folgas remuneradas por semana (Emenda Constitucional 141). Três cuidados ao distribuir:</p>
<ul>
<li><b>Nunca mais de 6 dias seguidos de trabalho.</b> A folga não pode cair depois do sétimo dia (OJ 410 do TST).</li>
<li><b>Espalhe as folgas pela semana.</b> Se todo mundo folga na segunda, a segunda fica vazia e o sábado lotado.</li>
<li><b>Guarde os dias de movimento.</b> Sábado e dias de pagamento costumam pedir a equipe quase inteira.</li>
</ul>

<h2>6. Faça o rodízio de domingos</h2>
<p>No comércio, cada pessoa precisa folgar pelo menos um domingo a cada 3 semanas (Lei 10.101/2000, art. 6º). Com a nova lei, uma das folgas da semana deve cair de preferência no domingo. Veja como montar esse rodízio no <a href="/folga-domingo-comercio">guia de folga no domingo</a>.</p>

<h2>7. Confira antes de publicar</h2>
<ul>
<li>Ninguém passa de 42 horas na semana (40 horas a partir de 16/12/2027).</li>
<li>Entre o fim de um turno e o começo do outro há pelo menos 11 horas de descanso (CLT, art. 66). Fechar às 22h e abrir às 8h no dia seguinte não pode.</li>
<li>Cada turno tem o mínimo de pessoas em todos os dias.</li>
<li>A virada do mês também respeita os 6 dias seguidos.</li>
</ul>
<p>Fazer essas conferências à mão numa planilha é onde mais se erra. O gerador do EscalaCLT faz a escala e confere tudo isso sozinho, inclusive a virada do mês.</p>
'''
faq = [
    ('Com quanto tempo de antecedência devo divulgar a escala?', 'A CLT não fixa um prazo, mas muitas convenções coletivas do comércio pedem a escala do mês com antecedência, e o costume é divulgar antes do início do mês. Confira a convenção da sua categoria.'),
    ('Quantos funcionários preciso para abrir 7 dias por semana?', 'Multiplique as pessoas que você precisa por dia por 7 e divida por 5 (na escala 5x2). Para ter 2 pessoas todos os dias, são pelo menos 3; para 4 pessoas por dia, pelo menos 6.'),
    ('O intervalo de almoço conta nas 8 horas?', 'Não. O intervalo não é hora trabalhada (CLT, art. 71, §2º). Quem trabalha 8 horas com 1 hora de almoço fica 9 horas no trabalho.'),
    ('Posso fazer a escala numa planilha?', 'Pode, mas é fácil errar as regras de 6 dias seguidos, domingos e descanso de 11 horas. O gerador do EscalaCLT monta a escala e você copia o resultado para o Excel ou o Google Sheets.'),
]
guide('como-fazer-escala-de-trabalho', 'Como fazer escala de trabalho: passo a passo',
      'Como fazer escala de trabalho: passo a passo com a conta de funcionários | EscalaCLT',
      'Aprenda a montar a escala de trabalho do mês: turnos, mínimo por turno, quantos funcionários você precisa, folgas, domingos e as regras da nova jornada de 42 horas.',
      'Turnos, quantas pessoas você precisa, folgas e domingos: tudo o que entra na escala do mês, já com a nova jornada de 42 horas.',
      body, faq, 'loja-pequena', 'Montar uma escala de exemplo')

# ---------- 2. Escala 5x2 ----------
D = ['Dom', 'Seg', 'Ter', 'Qua', 'Qui', 'Sex', 'Sáb']
week = [('Ana', [0, 1]), ('Bruno', [1, 2]), ('Carla', [2, 3]), ('Diego', [3, 4]), ('Elisa', [4, 5]), ('Fábio', [5, 6])]
rows = ''.join('<tr><td><b>' + n + '</b></td>' + ''.join('<td class="wk-f">Folga</td>' if i in f else '<td>Trabalha</td>' for i in range(7)) + '</tr>' for n, f in week)
cnt = '<tr><td><b>Trabalhando</b></td>' + ''.join('<td><b>' + str(sum(1 for n, f in week if i not in f)) + '</b></td>' for i in range(7)) + '</tr>'
body = f'''
<p><b>Resumo:</b> na escala 5x2, cada pessoa trabalha 5 dias e folga 2 por semana. Com 8 horas por dia, são 40 horas semanais, dentro do limite de 42 horas que vale a partir de 16/12/2026. Ela passa a ser o padrão do comércio com o fim da escala 6x1.</p>

<h2>Como funciona a escala 5x2</h2>
<ul>
<li><b>5 dias de trabalho e 2 de folga</b> em cada semana. As folgas não precisam ser sábado e domingo: no comércio, normalmente variam.</li>
<li><b>Até 8 horas por dia</b>, sem contar o intervalo. Na transição para as 42 horas, uma decisão do STF de 12/11/2026 permite, até 15/12/2027 e quando não houver acordo coletivo, dividir as 42 horas em 5 dias de até 8h24.</li>
<li><b>No máximo 6 dias seguidos</b> de trabalho, também na passagem de uma semana para a outra.</li>
<li><b>Domingo:</b> no comércio, folga em pelo menos um domingo a cada 3 semanas.</li>
</ul>

<h2>Exemplo de uma semana com 6 pessoas</h2>
<p>Loja aberta todos os dias, precisando de pelo menos 4 pessoas por dia (2 na abertura e 2 no fechamento). Cada pessoa folga 2 dias seguidos, e as folgas andam um dia por pessoa:</p>
<div class="scroll"><table class="wkt">
<thead><tr><th></th>{''.join('<th>' + d + '</th>' for d in D)}</tr></thead>
<tbody>{rows}{cnt}</tbody></table></div>
<p>Todos os dias ficam com 4 ou 5 pessoas, e os dias mais cheios caem no sábado e no domingo, quando a loja mais precisa. Na semana seguinte, as duplas de folga mudam de dia para que cada pessoa tenha um domingo livre a cada 3 semanas.</p>

<h2>Folgas juntas ou separadas?</h2>
<p>A lei não obriga as duas folgas a serem seguidas. Folgas juntas descansam mais, e muita gente prefere. O cuidado é que, se todo mundo tem a dupla no começo da semana, a segunda e a terça ficam vazias. Com o domingo em rodízio e o limite de 6 dias seguidos, as duplas tendem a se concentrar entre domingo e quarta: confira a cobertura desses dias.</p>

<h2>Quantas pessoas a escala 5x2 precisa</h2>
<p>Multiplique as pessoas por dia por 7 e divida por 5: para 4 pessoas por dia, são 5,6, ou seja, 6 pessoas. Com 5 pessoas, a média cai para 3,6 trabalhando por dia, e alguns dias ficam com só 3. Veja a conta completa no <a href="/como-fazer-escala-de-trabalho">passo a passo da escala</a>.</p>
'''
faq = [
    ('Na escala 5x2 a folga precisa ser no sábado e domingo?', 'Não. As 2 folgas podem cair em qualquer dia da semana. No comércio, a regra é ter pelo menos um domingo de folga a cada 3 semanas.'),
    ('Quantas horas por dia na escala 5x2?', 'Até 8 horas de trabalho por dia, mais o intervalo. Cinco dias de 8 horas dão 40 horas, dentro do limite de 42 horas. Até 15/12/2027, sem acordo coletivo, a decisão do STF permite até 8h24 por dia em 5 dias.'),
    ('As duas folgas precisam ser seguidas?', 'Não. A lei exige 2 folgas por semana, mas não diz que precisam ser juntas. O gerador tem a opção Folgas juntas para quem quiser.'),
    ('Posso trabalhar 6 dias numa semana na 5x2?', 'Só com convenção ou acordo coletivo que preveja regime compensatório: aí as folgas podem variar, com média de 2 por semana no mês e pelo menos 1 em toda semana. Sem acordo coletivo, são 2 folgas em toda semana, e ninguém pode trabalhar mais de 6 dias seguidos.'),
]
guide('escala-5x2', 'Escala 5x2: como montar, com exemplo de semana',
      'Escala 5x2: como funciona e como montar (exemplo com 6 pessoas) | EscalaCLT',
      'Escala 5x2 explicada: 5 dias de trabalho e 2 de folga, limite de horas, domingo no comércio, folgas juntas e um exemplo de semana com 6 funcionários.',
      'Cinco dias de trabalho, duas folgas: como distribuir as folgas sem deixar a loja vazia, com um exemplo de semana pronto.',
      body, faq, '5x2', 'Abrir o exemplo da escala 5x2')

# ---------- 3. Escala 12x36 ----------
body = '''
<p><b>Resumo:</b> na escala 12x36, a pessoa trabalha 12 horas seguidas e descansa 36 horas. Ela está no art. 59-A da CLT e precisa de acordo individual escrito, convenção ou acordo coletivo. É comum em hospitais, portarias, segurança e vigilância.</p>

<h2>Como funciona a 12x36</h2>
<ul>
<li><b>Dia sim, dia não:</b> quem trabalha hoje das 7h às 19h volta só depois de amanhã.</li>
<li><b>Precisa estar por escrito.</b> O art. 59-A da CLT exige acordo individual escrito, convenção coletiva ou acordo coletivo. Escala 12x36 "combinada de boca" pode virar hora extra na Justiça.</li>
<li><b>Intervalo:</b> o intervalo para refeição deve ser dado ou indenizado (pago). Com 1 hora de intervalo dentro das 12 horas, são 11 horas de trabalho por plantão.</li>
<li><b>Feriados e descanso semanal</b> já estão incluídos no salário mensal, segundo o parágrafo único do art. 59-A.</li>
</ul>

<h2>Quantas horas por semana dá a 12x36</h2>
<p>Como a pessoa trabalha em dias alternados, ora faz 3 plantões na semana, ora 4. Em média são 3,5 plantões por semana:</p>
<div class="scroll"><table>
<thead><tr><th>Situação</th><th>Média semanal</th></tr></thead>
<tbody>
<tr><td>Intervalo de 1 hora tirado (11 horas de trabalho)</td><td>38,5 horas</td></tr>
<tr><td>Intervalo indenizado (12 horas de trabalho)</td><td>42 horas</td></tr>
</tbody></table></div>

<h2>O que muda com a nova lei (EC 141)</h2>
<p>O art. 59-A não foi alterado, e a 12x36 continua permitida. O decreto que regulamentou a emenda, de 19/11/2026, diz que, se a média mensal passar do limite semanal (42 horas a partir de 16/12/2026 e 40 horas a partir de 16/12/2027), a diferença precisa ser compensada ou paga como hora extra, nas condições da convenção ou acordo coletivo. Na prática:</p>
<ul>
<li>Com intervalo tirado (média de 38,5 horas), a escala fica abaixo dos dois limites.</li>
<li>Com intervalo indenizado (média de 42 horas), fica no limite até 15/12/2027 e passa dos 40 horas depois disso. Converse com o sindicato antes dessa data.</li>
</ul>

<h2>Quantas pessoas para cobrir um posto</h2>
<ul>
<li><b>Só de dia (12 horas):</b> 2 pessoas por posto, uma em cada dia.</li>
<li><b>24 horas (dia e noite):</b> 4 pessoas por posto: duas se revezam de dia e duas de noite.</li>
</ul>
<p>Para cobrir férias e faltas sem horas extras, é comum ter uma pessoa a mais a cada poucos postos.</p>
'''
faq = [
    ('A escala 12x36 acabou com o fim da 6x1?', 'Não. A Emenda Constitucional 141 não mudou o art. 59-A da CLT, e a 12x36 continua permitida com acordo individual escrito, convenção ou acordo coletivo.'),
    ('Na 12x36 o feriado é pago em dobro?', 'O parágrafo único do art. 59-A diz que a remuneração mensal da 12x36 já abrange os feriados. Algumas convenções coletivas preveem pagamento à parte, então confira a da sua categoria.'),
    ('Quantas horas por mês trabalha quem faz 12x36?', 'Em média 15 plantões por mês. Com 11 horas de trabalho por plantão, são cerca de 165 horas; com 12 horas, cerca de 180.'),
    ('Precisa de intervalo na 12x36?', 'Sim. O intervalo para refeição deve ser concedido ou indenizado, como diz o próprio art. 59-A.'),
]
guide('escala-12x36', 'Escala 12x36: regras e como montar',
      'Escala 12x36: como funciona, regras da CLT e o que muda com a nova lei | EscalaCLT',
      'Escala 12x36 explicada: 12 horas de trabalho e 36 de descanso, acordo escrito (art. 59-A da CLT), intervalo, horas por semana, o que muda com a EC 141 e quantas pessoas cobrem um posto.',
      'Doze horas de trabalho, trinta e seis de descanso: o que a CLT exige, quantas horas dá por semana e como fica com a nova jornada.',
      body, faq, '12x36', 'Abrir o exemplo da escala 12x36')

# ---------- 4. Folga no domingo no comércio ----------
body = '''
<p><b>Resumo:</b> no comércio, cada pessoa precisa folgar pelo menos um domingo a cada 3 semanas (Lei 10.101/2000, art. 6º, parágrafo único). Para cumprir isso sem deixar a loja vazia, divida a equipe em 3 grupos e faça cada grupo folgar num domingo.</p>

<h2>O que diz a lei</h2>
<ul>
<li><b>Lei 10.101/2000, art. 6º:</b> o comércio pode abrir aos domingos, desde que o repouso semanal coincida com o domingo pelo menos uma vez a cada 3 semanas. A convenção coletiva pode ter regra mais favorável, como domingo sim, domingo não.</li>
<li><b>Nova lei (EC 141, a partir de 16/12/2026):</b> são 2 folgas por semana, e o decreto de 19/11/2026 diz que uma delas deve ser de preferência no domingo.</li>
<li><b>Feriados no comércio:</b> trabalhar em feriado depende de autorização na convenção coletiva (art. 6º-A da mesma lei). Quem trabalha no feriado recebe em dobro ou ganha outra folga (Súmula 146 do TST). No gerador, marque os feriados estaduais e municipais no calendário do mês e escolha se a loja fecha ou abre.</li>
</ul>

<h2>Como montar o rodízio em 3 grupos</h2>
<p>Separe a equipe em 3 grupos parecidos, com gente de abertura e de fechamento em cada um. Cada grupo folga num domingo:</p>
<div class="scroll"><table>
<thead><tr><th></th><th>1º domingo</th><th>2º domingo</th><th>3º domingo</th><th>4º domingo</th></tr></thead>
<tbody>
<tr><td><b>Grupo A</b></td><td class="wk-f">Folga</td><td>Trabalha</td><td>Trabalha</td><td class="wk-f">Folga</td></tr>
<tr><td><b>Grupo B</b></td><td>Trabalha</td><td class="wk-f">Folga</td><td>Trabalha</td><td>Trabalha</td></tr>
<tr><td><b>Grupo C</b></td><td>Trabalha</td><td>Trabalha</td><td class="wk-f">Folga</td><td>Trabalha</td></tr>
</tbody></table></div>
<p>Com 9 pessoas, 3 folgam em cada domingo e 6 trabalham. Se o domingo tem horário menor, dá para deixar mais gente de folga, desde que nenhum turno fique abaixo do mínimo.</p>

<h2>Os erros mais comuns</h2>
<ul>
<li><b>Esquecer a virada do mês.</b> Quem trabalhou os 2 últimos domingos de um mês precisa folgar no primeiro domingo do mês seguinte.</li>
<li><b>Grupos desequilibrados.</b> Se o grupo de folga leva as duas pessoas que abrem a loja, o domingo fica sem abertura.</li>
<li><b>Trocas sem conferir.</b> Uma troca de folga combinada entre colegas pode criar 3 domingos seguidos para alguém.</li>
</ul>
<p>O gerador do EscalaCLT distribui os domingos em rodízio, intercalando os turnos, e confere a regra também na virada do mês.</p>
'''
faq = [
    ('De quanto em quanto tempo o comerciário folga no domingo?', 'Pelo menos uma vez a cada 3 semanas, pela Lei 10.101/2000. A convenção coletiva da sua cidade pode prever um intervalo menor, como domingo sim, domingo não.'),
    ('A nova lei obriga a folga todo domingo?', 'Não. O decreto de 19/11/2026 diz que uma das 2 folgas semanais deve ser de preferência no domingo, e a regra de pelo menos um domingo a cada 3 semanas continua valendo no comércio.'),
    ('Trabalhar no domingo dá direito a hora extra?', 'Não, se o domingo faz parte da escala e a pessoa tem as folgas da semana em outros dias. Domingo trabalhado sem folga compensatória é pago em dobro (Súmula 146 do TST).'),
    ('Posso trabalhar no feriado no comércio?', 'Só se a convenção coletiva autorizar, conforme o art. 6º-A da Lei 10.101/2000. Quem trabalha recebe o dia em dobro ou ganha outra folga (Súmula 146 do TST).'),
    ('O feriado conta como uma das folgas da semana?', 'Não. Feriado e descanso semanal são direitos separados (Lei 605/1949): numa semana com feriado, a pessoa continua com as folgas normais, e o feriado é um descanso a mais. O gerador já faz essa conta.'),
]
guide('folga-domingo-comercio', 'Folga no domingo no comércio: a regra e o rodízio',
      'Folga no domingo no comércio: regra de 1 a cada 3 semanas e como fazer o rodízio | EscalaCLT',
      'Regra da folga no domingo no comércio (Lei 10.101/2000), o que muda com a nova lei de 2 folgas e como montar o rodízio de domingos em 3 grupos sem deixar a loja vazia.',
      'Um domingo de folga a cada 3 semanas: o que diz a lei e como fazer o rodízio sem deixar a loja descoberta.',
      body, faq, 'domingo', 'Abrir o exemplo com rodízio de domingos')

# ---------- 5. Meio período ----------
body = '''
<p><b>Resumo:</b> o regime de tempo parcial é o contrato de até 30 horas por semana, sem hora extra, ou de até 26 horas, com até 6 horas extras por semana (CLT, art. 58-A). É útil para reforçar os horários de pico sem contratar uma jornada inteira.</p>

<h2>As regras do meio período</h2>
<ul>
<li><b>Até 30 horas por semana sem hora extra,</b> ou até 26 horas com até 6 horas extras semanais, pagas com pelo menos 50% a mais.</li>
<li><b>Intervalo conforme a duração do dia:</b> até 4 horas, não há intervalo obrigatório; de 4 a 6 horas, são 15 minutos; acima de 6 horas, de 1 a 2 horas (CLT, art. 71).</li>
<li><b>Folgas e férias:</b> quem faz meio período também tem descanso semanal e férias de 30 dias.</li>
<li><b>Salário proporcional</b> às horas, em relação a quem faz a mesma função em tempo integral.</li>
</ul>

<h2>Como encaixar o meio período na escala</h2>
<p>O uso mais comum é um turno de pico: por exemplo, das 11h às 15h, no horário de almoço, quando a loja enche. Duas formas de montar 20 horas por semana:</p>
<div class="scroll"><table>
<thead><tr><th>Formato</th><th>Horário</th><th>Intervalo</th><th>Folgas na semana</th></tr></thead>
<tbody>
<tr><td>5 dias de 4 horas</td><td>11h às 15h</td><td>Nenhum</td><td>2</td></tr>
<tr><td>4 dias de 5 horas</td><td>11h às 16h15</td><td>15 minutos</td><td>3</td></tr>
</tbody></table></div>
<p>Cinco dias de 4 horas cobrem mais dias da semana. Quatro dias de 5 horas dão mais folgas a quem trabalha, mas deixam um dia a mais sem esse reforço.</p>

<h2>Cuidado ao contar a cobertura</h2>
<p>Quem faz meio período cobre só uma parte do dia. Na escala, ela conta no turno de pico, não na abertura nem no fechamento. Se você colocar alguém de meio período no fechamento, ela só ajuda nas últimas horas.</p>
<p>No gerador do EscalaCLT, clique em <b>Jornada</b> ao lado do nome e informe as horas por semana e os dias. A ferramenta calcula a carga do dia, aplica o intervalo certo e avisa se alguma semana passar do contrato.</p>
'''
faq = [
    ('Quantas horas pode trabalhar quem é meio período?', 'Até 30 horas por semana sem hora extra, ou até 26 horas com até 6 horas extras por semana (CLT, art. 58-A).'),
    ('Meio período tem direito a intervalo?', 'Depende da duração do dia: até 4 horas não há intervalo obrigatório; de 4 a 6 horas são 15 minutos; acima de 6 horas, de 1 a 2 horas.'),
    ('A nova lei das 42 horas muda o meio período?', 'Os limites do art. 58-A (30 e 26 horas) não mudaram. Quem faz meio período também tem as folgas semanais.'),
    ('Contrato de 20 horas pode ser em 4 dias?', 'Pode. São 5 horas por dia, com 15 minutos de intervalo, e 3 folgas na semana.'),
]
guide('escala-meio-periodo', 'Escala de meio período: regras e exemplo',
      'Escala de meio período (tempo parcial): regras da CLT e exemplo de 20 horas | EscalaCLT',
      'Escala de meio período explicada: limites de 30 e 26 horas (art. 58-A da CLT), intervalo, folgas e como encaixar um contrato de 20 horas no turno de pico.',
      'Até 30 horas por semana: as regras do tempo parcial e como encaixar quem faz meio período no horário de pico.',
      body, faq, 'meio-periodo', 'Abrir o exemplo com meio período')


# ---------- 6. Cálculo da escala 5x2 ----------
body = """
<p><b>Resumo:</b> desde 16/12/2026 o limite é de 42 horas por semana com 2 folgas. Na escala 5x2 isso dá <b>8h24 por dia</b> (42 ÷ 5). A partir de 16/12/2027 o limite cai para 40 horas, ou seja, <b>8 horas por dia</b>. O intervalo para almoço não entra nessa conta.</p>

<h2>Horas por dia na 5x2</h2>
<div class="scroll"><table>
<thead><tr><th>Período</th><th>Limite semanal</th><th>Horas por dia (5 dias)</th><th>Exemplo de horário com 1h de almoço</th></tr></thead>
<tbody>
<tr><td>Até 15/12/2026</td><td>44 horas</td><td>8h48</td><td>9h às 18h48</td></tr>
<tr><td>16/12/2026 a 15/12/2027</td><td>42 horas</td><td>8h24</td><td>9h às 18h24</td></tr>
<tr><td>A partir de 16/12/2027</td><td>40 horas</td><td>8h</td><td>9h às 18h</td></tr>
</tbody></table></div>
<p>As 8h24 por dia valem mesmo sem acordo coletivo durante a transição, por causa da decisão liminar do STF de 12/11/2026. Fora dessa regra de transição, a jornada normal continua limitada a 8 horas por dia, e passar disso exige acordo de compensação ou convenção coletiva.</p>

<h2>Como calcular quem não trabalha o horário cheio</h2>
<p>A conta é sempre a mesma: horas semanais do contrato ÷ 5 dias. Quem tinha 36 horas em 6 dias (6 horas por dia) passa a ter 36 horas em 5 dias, ou seja, 7h12 por dia. Quem tinha 24 horas em 6 dias passa a 4h48 por dia em 5 dias. O salário não muda.</p>
<div class="scroll"><table>
<thead><tr><th>Contrato semanal</th><th>Horas por dia na 5x2</th></tr></thead>
<tbody>
<tr><td>42 horas</td><td>8h24</td></tr>
<tr><td>40 horas</td><td>8h</td></tr>
<tr><td>36 horas</td><td>7h12</td></tr>
<tr><td>30 horas</td><td>6h</td></tr>
<tr><td>24 horas</td><td>4h48</td></tr>
<tr><td>20 horas</td><td>4h</td></tr>
</tbody></table></div>

<h2>Quantas folgas no mês</h2>
<p>São 2 folgas por semana. Num mês, isso dá 8 ou 9 folgas, conforme o número de dias: multiplique os dias do mês por 2 e divida por 7, arredondando para cima.</p>
<div class="scroll"><table>
<thead><tr><th>Dias no mês</th><th>Folgas (mínimo)</th><th>Dias de trabalho (máximo)</th></tr></thead>
<tbody>
<tr><td>28</td><td>8</td><td>20</td></tr>
<tr><td>29</td><td>9</td><td>20</td></tr>
<tr><td>30</td><td>9</td><td>21</td></tr>
<tr><td>31</td><td>9</td><td>22</td></tr>
</tbody></table></div>
<p>Feriados não contam como folga: são um descanso a mais. Num mês com um feriado em que a loja fecha, a pessoa tem as folgas normais e mais o feriado.</p>

<h2>Divisor e valor da hora</h2>
<p>Para calcular o valor da hora (hora extra, faltas, adicional noturno), divide-se o salário mensal pelo divisor, que é a jornada semanal multiplicada por 5:</p>
<ul>
<li><b>44 horas:</b> divisor 220.</li>
<li><b>42 horas:</b> divisor 210.</li>
<li><b>40 horas:</b> divisor 200.</li>
</ul>
<p>Exemplo: com salário de R$ 2.100 e 42 horas semanais, a hora vale R$ 10 (2.100 ÷ 210). Como o salário não pode ser reduzido e a jornada diminuiu, o valor da hora sobe. Confira com o seu contador o divisor usado na sua convenção coletiva.</p>

<h2>Domingos no comércio</h2>
<p>No comércio, cada pessoa precisa folgar pelo menos um domingo a cada 3 semanas (Lei 10.101/2000, art. 6º). Na prática, numa equipe de 6 pessoas, 2 folgam em cada domingo e o rodízio fecha a cada 3 semanas. O gerador faz esse rodízio sozinho.</p>
"""
faq = [
    ('Quantas horas por dia na escala 5x2 com 42 horas?', '8 horas e 24 minutos (42 ÷ 5), sem contar o intervalo de almoço. A partir de 16/12/2027, com 40 horas, passam a ser 8 horas.'),
    ('O intervalo de almoço conta nas 8h24?', 'Não. O intervalo para refeição não é tempo de trabalho (art. 71 da CLT). Com 1 hora de almoço, a pessoa fica 9h24 no local de trabalho.'),
    ('Quantas folgas por mês na escala 5x2?', 'No mínimo 8 num mês de 28 dias e 9 nos meses de 29, 30 e 31 dias. Feriados são descanso a mais e não entram nessa conta.'),
    ('Qual é o divisor para 42 horas semanais?', '210 (42 × 5). Para 44 horas era 220, e para 40 horas será 200.'),
    ('O salário diminui com a jornada menor?', 'Não. A jornada diminui sem redução de salário; o que muda é o valor da hora, que fica maior.'),
]
guide('calculo-escala-5x2', 'Cálculo da escala 5x2: horas por dia, folgas no mês e divisor',
      'Cálculo da escala 5x2: 8h24 por dia, folgas no mês e divisor 210 | EscalaCLT',
      'Como calcular a escala 5x2 com a nova jornada: 8h24 por dia com 42 horas, 8h com 40 horas, quantas folgas por mês, divisor 210 e valor da hora.',
      'Horas por dia, folgas no mês e valor da hora com as 42 horas semanais, em tabelas prontas.',
      body, faq, '5x2', 'Montar uma escala 5x2 agora')

# ---------- 7. Escala 6x2 ----------
body = """
<p><b>Resumo:</b> na escala 6x2 a pessoa trabalha 6 dias e folga 2, num ciclo de 8 dias. Desde 16/12/2026, com a Emenda Constitucional 141, a regra é ter <b>2 folgas em cada semana</b>. A 6x2 não cumpre isso: em 4 semanas (28 dias) dá 7 folgas, quando a regra exige 8. Para a maioria das empresas, a saída é trocar a 6x2 por uma 5x2 em rodízio ou, onde fizer sentido, por uma 4x2.</p>

<h2>Como funciona a 6x2</h2>
<ul>
<li><b>Ciclo de 8 dias:</b> 6 dias de trabalho e 2 de folga. Como o ciclo é maior que uma semana, as folgas caem em dias diferentes a cada semana.</li>
<li><b>Média de 5,25 dias de trabalho por semana</b> (6 dias a cada 8).</li>
<li><b>Semanas com uma folga só:</b> em algumas semanas do calendário a pessoa folga só uma vez, e é aí que a 6x2 esbarra na regra nova.</li>
</ul>

<h2>A 6x2 ainda é permitida?</h2>
<p>Como regra geral, não. A partir de 16/12/2026 são 2 folgas por semana. Escalas com menos folgas em alguma semana só são admitidas excepcionalmente, por convenção ou acordo coletivo, e mesmo assim precisam de média de 2 folgas por semana no mês e pelo menos 1 folga em todas as semanas. Como a 6x2 fica abaixo dessa média, na prática ela deixa de ser viável no formato tradicional.</p>
<p>Se a sua empresa usa 6x2, converse com o sindicato ou com o contador antes de mudar, porque algumas categorias podem ter regras próprias negociadas.</p>

<h2>Alternativas à 6x2</h2>
<div class="scroll"><table>
<thead><tr><th>Escala</th><th>Ciclo</th><th>Folgas por semana</th><th>Horas por dia para 42h</th><th>Observação</th></tr></thead>
<tbody>
<tr><td>5x2</td><td>7 dias</td><td>2 em todas as semanas</td><td>8h24</td><td>Padrão da regra nova. Com rodízio, a loja abre todos os dias.</td></tr>
<tr><td>4x2</td><td>6 dias</td><td>Pelo menos 2 em qualquer semana</td><td>cerca de 9h</td><td>Dias acima de 8 horas precisam de acordo ou convenção coletiva.</td></tr>
<tr><td>12x36</td><td>2 dias</td><td>3 ou 4</td><td>12h por plantão</td><td>Precisa de acordo escrito (art. 59-A da CLT).</td></tr>
<tr><td>6x2</td><td>8 dias</td><td>1 ou 2</td><td>—</td><td>Fica abaixo de 2 folgas por semana.</td></tr>
</tbody></table></div>

<h2>Como trocar a 6x2 por uma 5x2 sem deixar a loja vazia</h2>
<ol>
<li>Liste o horário de funcionamento de cada dia e o mínimo de pessoas em cada turno.</li>
<li>Coloque a equipe no gerador com a escala 5x2: ele distribui 2 folgas por semana para cada pessoa, faz o rodízio dos domingos e avisa os dias em que falta gente.</li>
<li>Se faltar gente em algum dia, veja se dá para reduzir o mínimo nesse horário, contratar meio período para o pico ou juntar as folgas só onde der.</li>
</ol>
"""
faq = [
    ('O que é escala 6x2?', 'É trabalhar 6 dias seguidos e folgar 2, num ciclo de 8 dias. Como o ciclo é maior que a semana, as folgas mudam de dia a cada semana.'),
    ('A escala 6x2 acabou?', 'Como regra geral, deixou de ser viável em 16/12/2026, porque a Emenda Constitucional 141 exige 2 folgas por semana e a 6x2 dá 7 folgas em 4 semanas, quando seriam 8.'),
    ('Qual a diferença entre 6x2 e 5x2?', 'Na 5x2 a pessoa folga 2 dias em todas as semanas. Na 6x2 há semanas com uma folga só, e a média fica em 1,75 folga por semana.'),
    ('O que posso usar no lugar da 6x2?', 'A 5x2 em rodízio é a mais comum. A 4x2 garante sempre 2 folgas por semana, mas os dias passam de 8 horas e precisam de acordo coletivo. A 12x36 serve para plantões e precisa de acordo escrito.'),
]
guide('escala-6x2', 'Escala 6x2: como funciona e se ainda é permitida',
      'Escala 6x2: como funciona e se ainda é permitida com a nova lei | EscalaCLT',
      'Escala 6x2 explicada: ciclo de 8 dias, por que fica abaixo das 2 folgas por semana exigidas desde 16/12/2026 e as alternativas (5x2, 4x2 e 12x36).',
      'Seis dias de trabalho e dois de folga: por que esta escala não cabe na regra nova e o que usar no lugar.',
      body, faq, '5x2', 'Montar uma escala 5x2 com rodízio')

# ---------- Verificador: minha escala está certa? ----------
body = r'''
<p><b>Resumo:</b> preencha o horário de cada dia da sua semana e marque as folgas. O verificador confere as regras gerais da CLT e da lei nova (42 horas e 2 folgas por semana desde 16/12/2026) e mostra o que está certo e o que não bate. Nada do que você digita sai do seu navegador.</p>
<style>
#vf td,#vf th{padding:6px 6px;text-align:left;vertical-align:middle}
#vf input[type=time]{min-width:0;width:100%;max-width:110px;padding:6px 4px}#vf td,#vf th{padding:6px 4px!important}
#vf .iv{width:70px}
#vres li{margin:8px 0;padding:10px 14px;border-radius:10px;border-left:5px solid var(--line);list-style:none;color:var(--ink);font-size:16px;line-height:1.45}
#vres li.ok{border-left-color:#1f9d6b;font-size:15px;color:var(--sub);padding:6px 14px}
#vres li.bad{border-left:6px solid #C2341B;background:light-dark(#FFEDE7,#3a1710);color:light-dark(#7a1a0a,#ffb6a3);font-weight:600}
#vres li.av{border-left:6px solid #F59E0B;background:light-dark(#FFF6DC,#3a2c08);font-weight:600}
#vres{padding:0;margin:12px 0}
.vsum{font:800 clamp(20px,2.6vw,26px)/1.25 var(--fd);margin:20px 0 10px;padding:16px 20px;border-radius:16px;border:2px solid var(--ink)}
.vsum:empty{display:none}
.vsum.bad{background:#FFE3DB;color:#8f1d0b;box-shadow:4px 4px 0 #C2341B}
.vsum.ok{background:#DDF3E6;color:#0b4d27;box-shadow:4px 4px 0 #137A43}
.vsum.av{background:#FFF1C9;color:#6b4800;box-shadow:4px 4px 0 #F59E0B}
.vsum a{display:inline-block;margin-top:6px;font:700 15px var(--ft);color:inherit;text-decoration:underline}
</style>
<div class="scroll"><table id="vf"><thead><tr><th>Dia</th><th>Folga</th><th>Entrada</th><th>Saída</th><th>Intervalo</th></tr></thead><tbody></tbody></table></div>
<p class="hint">Intervalo é o tempo de almoço ou de pausa no meio do dia (h:mm). Se você trabalha em dois períodos (por exemplo, das 5h às 9h e das 13h às 17h), ponha a primeira entrada, a última saída e o tempo parado entre eles como intervalo.</p>
<label style="margin-top:12px">Trabalha no comércio e aos domingos? Quantos domingos seguidos você trabalha antes de folgar um?
<select id="vdom" style="display:block;margin-top:6px"><option value="">Não trabalho aos domingos / não é comércio</option><option value="1">Folgo domingo sim, domingo não</option><option value="2">Trabalho 2 e folgo o 3º</option><option value="3">Trabalho 3 ou mais seguidos</option><option value="9">Nunca folgo no domingo</option></select></label>
<label style="margin-top:12px"><input type="checkbox" id="vac"> Tenho acordo ou convenção coletiva que trata da minha jornada (12x36, banco de horas, intervalo maior)</label>
<div class="vsum" id="vsum"></div>
<ul id="vres"></ul>
<script>
(function(){
const D=["Segunda","Terça","Quarta","Quinta","Sexta","Sábado","Domingo"];
const ex=[["09:00","18:00","1:00",0],["09:00","18:00","1:00",0],["09:00","18:00","1:00",0],["09:00","18:00","1:00",0],["09:00","18:00","1:00",0],["","","",1],["","","",1]];
const tb=document.querySelector("#vf tbody");
tb.innerHTML=D.map((d,i)=>`<tr><td><b>${d.slice(0,3)}</b></td><td><input type="checkbox" data-i="${i}" data-k="f" ${ex[i][3]?"checked":""} aria-label="Folga na ${d}"></td><td><input type="time" data-i="${i}" data-k="e" value="${ex[i][0]}" aria-label="Entrada"></td><td><input type="time" data-i="${i}" data-k="s" value="${ex[i][1]}" aria-label="Saída"></td><td><input class="iv" data-i="${i}" data-k="v" value="${ex[i][2]}" inputmode="numeric" placeholder="1:00" aria-label="Intervalo"></td></tr>`).join("");
const toM=t=>{if(!t)return null;const m=String(t).trim().replace(/[h.]/,":").match(/^(\d{1,2})(?::(\d{1,2}))?$/);return m?(+m[1])*60+(+(m[2]||0)):null};
const fh=m=>{m=Math.round(m);const h=Math.floor(m/60),r=m%60;return h+"h"+(r?String(r).padStart(2,"0"):"")};
function run(){
 const q=(i,k)=>tb.querySelector(`[data-i="${i}"][data-k="${k}"]`);
 const days=D.map((d,i)=>{const f=q(i,"f").checked;tb.querySelectorAll(`[data-i="${i}"]:not([data-k="f"])`).forEach(x=>x.disabled=f);if(f)return{d,f:true};const e=toM(q(i,"e").value),s0=toM(q(i,"s").value);if(e===null||s0===null)return{d,f:false,inc:true};let s=s0;if(s<=e)s+=1440;const v=toM(q(i,"v").value)||0;return{d,f:false,e,s,v,w:s-e-v}});
 const R=[];const ok=t=>R.push(["ok",t]),bad=t=>R.push(["bad",t]),av=t=>R.push(["av",t]);
 const ac=document.getElementById("vac").checked;
 const inc=days.filter(x=>x.inc);if(inc.length){document.getElementById("vsum").className="vsum av";document.getElementById("vsum").textContent="Preencha entrada e saída de "+inc.map(x=>x.d.toLowerCase()).join(", ")+", ou marque como folga.";document.getElementById("vres").innerHTML="";return}
 const wk=days.filter(x=>!x.f),tot=wk.reduce((a,x)=>a+x.w,0),fol=7-wk.length;
 if(tot<=42*60)ok(`Horas na semana: ${fh(tot)}. Dentro do limite de 42h.${tot>40*60?" Atenção: a partir de 16/12/2027 o limite cai para 40h.":""}`);
 else bad(`Horas na semana: ${fh(tot)}. Passa ${fh(tot-42*60)} do limite de 42h. O que passa disso é hora extra (paga com pelo menos 50% a mais) ou banco de horas combinado por escrito.`);
 if(fol>=2)ok(`Folgas na semana: ${fol}. A lei pede 2.`);
 else if(fol===1)bad(`Folgas na semana: 1. Desde 16/12/2026 são 2 folgas por semana; a escala 6x1 acabou. Só acordo coletivo permite uma semana com 1 folga, e mesmo assim com média de 2 por semana no mês.`);
 else bad(`Nenhuma folga na semana. Todo trabalhador tem direito a descanso semanal; desde 16/12/2026 são 2 folgas por semana.`);
 let longD=wk.filter(x=>x.w>8*60+24);
 if(longD.length){const max=Math.max(...longD.map(x=>x.w));if(max>=11*60)(ac?av:bad)(`Jornada de ${fh(max)} em ${longD.map(x=>x.d.toLowerCase()).join(", ")}. Turnos de 12 horas só valem na escala 12x36 (ou parecida) com acordo escrito ou convenção coletiva (CLT, art. 59-A).`);else (ac?av:bad)(`Mais de 8h24 de trabalho em ${longD.map(x=>x.d.toLowerCase()).join(", ")} (até ${fh(max)}). Sem acordo, o normal é até 8h por dia; na transição para as 42h, até 8h24 em 5 dias. Acima disso é hora extra (máximo de 2h por dia).`)}
 else if(wk.length)ok(`Horas por dia: até ${fh(Math.max(...wk.map(x=>x.w)))}. Dentro do normal.`);
 let ivp=[],lg=[];wk.forEach(x=>{if(x.w>360){if(x.v<60)ivp.push(["bad",`${x.d}: ${x.v?fh(x.v):"sem"} intervalo em ${fh(x.w)} de trabalho. Acima de 6h o intervalo mínimo é 1h (CLT, art. 71); só convenção coletiva pode reduzir para 30 min.`]);else if(x.v>120)lg.push(x)}else{if(x.w>240&&x.v<15)ivp.push(["bad",`${x.d}: ${fh(x.w)} de trabalho sem a pausa de 15 minutos obrigatória para jornadas de 4 a 6 horas.`]);if(x.v>120)lg.push(x)}});
 if(lg.length)ivp.push([ac?"av":"bad",`Intervalo de até ${fh(Math.max(...lg.map(x=>x.v)))} em ${lg.map(x=>x.d.toLowerCase()).join(", ")}. O máximo é 2h, salvo acordo escrito ou convenção coletiva (CLT, art. 71).`]);if(ivp.length)ivp.forEach(p=>R.push(p));else if(wk.length)ok("Intervalos dentro da regra.");
 let rp=[];for(let i=0;i<7;i++){const a=days[i],b=days[(i+1)%7];if(a.f||b.f)continue;const gap=b.e+1440-a.s;if(gap<660)rp.push(`${a.d.toLowerCase()} para ${b.d.toLowerCase()}: ${fh(gap)}`)}
 if(rp.length)bad(`Descanso curto entre um dia e outro (${rp.join("; ")}). O mínimo é 11h entre a saída e a próxima entrada (CLT, art. 66).`);else if(wk.length>1)ok("Descanso de pelo menos 11h entre um dia e outro.");
 const dm=document.getElementById("vdom").value;
 if(dm==="1"||dm==="2")ok("Domingos: dentro da regra do comércio (folga em pelo menos 1 domingo a cada 3 semanas).");
 else if(dm==="3"||dm==="9")bad("Domingos: no comércio a folga tem de cair num domingo pelo menos 1 vez a cada 3 semanas (Lei 10.101/2000, art. 6º). A convenção da sua cidade pode exigir até mais.");
 const nb=R.filter(r=>r[0]==="bad").length,na=R.filter(r=>r[0]==="av").length;
 const vs=document.getElementById("vsum");vs.className="vsum "+(nb?"bad":(na?"av":"ok"));vs.innerHTML=(nb?`✖ ${nb} ponto${nb>1?"s":""} da sua escala não bate${nb>1?"m":""} com a lei.<br><a href="#nao-bate">O que fazer ↓</a>`:(na?"⚠ Pode estar certa, mas depende do seu acordo ou convenção.":"✔ Pelas regras gerais, sua escala está certa."));
 const ic={ok:"✔ ",bad:"✖ ",av:"⚠ "};
 R.sort((a,b)=>({bad:0,av:1,ok:2}[a[0]])-({bad:0,av:1,ok:2}[b[0]]));document.getElementById("vres").innerHTML=R.map(r=>`<li class="${r[0]}">${ic[r[0]]}${r[1]}</li>`).join("");
}
document.getElementById("vf").addEventListener("input",run);document.getElementById("vf").addEventListener("change",run);
document.getElementById("vdom").addEventListener("change",run);document.getElementById("vac").addEventListener("change",run);run();
})();
</script>

<h2>Como saber se meus horários de trabalho estão certos?</h2>
<p>Pegue a sua escala da semana e anote, para cada dia, a hora em que entra, a hora em que sai e quanto tempo fica de intervalo. Depois some as horas e conte as folgas. Se a semana passa de 42 horas, se você tem menos de 2 folgas, se sai tarde e volta cedo no dia seguinte (menos de 11 horas de descanso) ou se o almoço passa de 2 horas, tem algo errado. O verificador acima faz essas contas por você.</p>

<h2 id="nao-bate">Algo não bate. E agora?</h2>
<ol>
<li><b>Converse com o RH ou o gerente.</b> Muitas escalas erradas são resto da regra antiga (6x1, 44 horas) que ninguém atualizou depois de 16/12/2026.</li>
<li><b>Procure o sindicato da sua categoria.</b> Ele conhece a convenção coletiva da sua cidade, que pode ter regras próprias de domingo, feriado e intervalo.</li>
<li><b>Faça uma denúncia ao Ministério do Trabalho</b> pelo gov.br (busque "denúncia trabalhista"). Dá para fazer sem se identificar para a empresa.</li>
<li><b>Guarde provas:</b> fotos da escala, registros de ponto e mensagens com horários.</li>
</ol>

<h2>O que o verificador confere</h2>
<ul>
<li><b>Até 42 horas por semana</b> (Emenda Constitucional 141/2026); 40 horas a partir de 16/12/2027.</li>
<li><b>2 folgas por semana.</b> A escala 6x1 deixou de ser permitida em 16/12/2026.</li>
<li><b>Até 8 horas por dia</b> sem acordo; na transição, até 8h24 em 5 dias (decisão do STF de 12/11/2026).</li>
<li><b>Intervalo de 1h a 2h</b> acima de 6 horas de trabalho, e 15 minutos de 4 a 6 horas (CLT, art. 71).</li>
<li><b>11 horas de descanso</b> entre um dia e outro (CLT, art. 66).</li>
<li><b>Domingo no comércio:</b> folga em pelo menos 1 domingo a cada 3 semanas (Lei 10.101/2000).</li>
</ul>
<p>O verificador olha uma semana típica. Se a sua escala muda de semana para semana, confira cada uma, ou monte o mês inteiro no gerador, que confere todas as semanas de uma vez.</p>
'''
faq = [
    ('Como saber se a minha escala de trabalho está certa?', 'Confira cinco pontos: até 42 horas por semana, 2 folgas por semana, até 8 horas por dia (8h24 na transição), intervalo de 1h a 2h e pelo menos 11 horas de descanso entre um dia e outro. No comércio, também folga em 1 domingo a cada 3 semanas. O verificador desta página confere tudo de uma vez.'),
    ('Meus horários de trabalho estão certos?', 'Preencha a entrada, a saída e o intervalo de cada dia no verificador acima. Ele soma as horas da semana, conta as folgas e mostra o que passa da lei.'),
    ('Não assinei nada sobre a escala. Ela vale?', 'A escala não precisa ser assinada, mas precisa seguir a lei. O que exige acordo por escrito são as exceções: banco de horas, intervalo maior que 2 horas, jornada de 12 horas. Sem esse acordo, valem as regras gerais.'),
    ('Trabalho de segunda a sábado com meio período no sábado. Ainda pode?', 'Desde 16/12/2026, não sem acordo coletivo: a lei pede 2 folgas por semana. O mesmo total de horas pode ser dividido em 5 dias, por exemplo 8h24 por dia.'),
    ('O feriado pode contar como uma das folgas?', 'Não. Feriado é um descanso a mais. Quem trabalha no feriado tem direito a outra folga ou ao pagamento em dobro.'),
    ('A escala 12x36 continua valendo?', 'Sim, com acordo individual escrito, convenção ou acordo coletivo (CLT, art. 59-A).'),
]
guide('minha-escala-esta-certa', 'Minha escala está certa? Confira em 1 minuto',
      'Minha escala está certa? Veja se seus horários de trabalho estão certos',
      'Como saber se a sua escala e os seus horários de trabalho estão certos: preencha a semana e o verificador grátis confere 42 horas, 2 folgas, intervalo, 11h de descanso e domingos.',
      'Preencha os horários da sua semana e veja na hora o que está dentro da lei e o que não bate.',
      body, faq, '5x2', 'Montar uma escala certa no gerador')


# ---------- Escala 4x2 ----------
guide('escala-4x2', 'Escala 4x2: como funciona e se cabe na lei nova',
      'Escala 4x2: como funciona, horas por semana e domingos (lei 2026) | EscalaCLT',
      'Escala 4x2: 4 dias de trabalho e 2 de folga em ciclo de 6 dias. Veja quantas horas por dia cabem nas 42 horas, como ficam as folgas e o cuidado com os domingos.',
      'Quatro dias de trabalho, dois de folga, em ciclo de 6 dias. Veja quantas horas por dia cabem e onde a 4x2 pode quebrar a regra dos domingos.',
'''
<p><b>Resumo:</b> na escala 4x2 a pessoa trabalha 4 dias seguidos e folga 2, num ciclo de 6 dias que vai &quot;andando&quot; pela semana. Com até <b>8h24 de trabalho por dia</b>, ela cabe nas 42 horas semanais da lei nova em qualquer semana. Acima disso, só com acordo de compensação. No comércio, é preciso ajustar o ciclo para não passar de 3 domingos seguidos trabalhados.</p>

<h2>Como funciona o ciclo</h2>
<p>O ciclo tem 6 dias: 4 de trabalho e 2 de folga. Como a semana tem 7 dias, as folgas não caem sempre no mesmo dia: a cada semana elas avançam um dia. Exemplo de duas semanas:</p>
<div class="scroll"><table><thead><tr><th></th><th>Seg</th><th>Ter</th><th>Qua</th><th>Qui</th><th>Sex</th><th>Sáb</th><th>Dom</th></tr></thead><tbody>
<tr><td>Semana 1</td><td>Trabalha</td><td>Trabalha</td><td>Trabalha</td><td>Trabalha</td><td class="wk-f">Folga</td><td class="wk-f">Folga</td><td>Trabalha</td></tr>
<tr><td>Semana 2</td><td>Trabalha</td><td>Trabalha</td><td>Trabalha</td><td class="wk-f">Folga</td><td class="wk-f">Folga</td><td>Trabalha</td><td>Trabalha</td></tr>
</tbody></table></div>

<h2>Quantas horas por dia cabem na 4x2</h2>
<p>Em média, a 4x2 tem 4,67 dias de trabalho por semana. Mas o que a lei confere é cada semana, e algumas semanas do ciclo têm <b>5 dias de trabalho</b>. Por isso a conta tem de ser feita pela semana mais cheia:</p>
<div class="scroll"><table><thead><tr><th>Horas de trabalho por dia</th><th>Semana com 5 dias</th><th>Cabe nas 42h?</th></tr></thead><tbody>
<tr><td>8h</td><td>40h</td><td>Sim</td></tr>
<tr><td>8h24</td><td>42h</td><td>Sim, no limite</td></tr>
<tr><td>9h</td><td>45h</td><td>Só com acordo de compensação ou banco de horas</td></tr>
<tr><td>12h</td><td>60h</td><td>Não. Turno de 12h é outra escala (12x36), com acordo escrito</td></tr>
</tbody></table></div>
<p>O intervalo de almoço não conta como hora trabalhada (CLT, art. 71).</p>

<h2>Folgas: a 4x2 cumpre as 2 por semana?</h2>
<p>Sim. Em qualquer sequência de 7 dias do ciclo há pelo menos 2 folgas, e ninguém passa de 4 dias seguidos de trabalho. Nesse ponto, a 4x2 é até mais folgada que a 5x2.</p>

<h2>O cuidado com os domingos no comércio</h2>
<p>No comércio, cada pessoa precisa folgar pelo menos 1 domingo a cada 3 semanas (Lei 10.101/2000). Na 4x2 pura, as folgas caem no domingo em 2 semanas seguidas e depois somem por 4 semanas. Ou seja, a pessoa trabalharia 4 domingos seguidos. A saída é ajustar o ciclo quando chega a 3ª semana sem domingo, trocando uma das folgas para o domingo.</p>

<h2>Como montar no gerador</h2>
<p>O gerador do EscalaCLT não tem o ciclo 4x2 fixo. Ele monta a escala com 2 folgas por semana, já respeitando os domingos e as 11 horas de descanso, o que dá o mesmo resultado de horas. Se a sua equipe quer manter o 4x2, gere a escala e ajuste os dias à mão: basta clicar no dia para trocar entre trabalho e folga.</p>
''',
[('A escala 4x2 é permitida pela CLT?', 'A CLT não proíbe a 4x2. O que vale são os limites: até 8 horas por dia (até 8h24 em 5 dias na transição, sem acordo coletivo), até 42 horas por semana, 2 folgas por semana, 11 horas de descanso entre jornadas e, no comércio, domingo de folga a cada 3 semanas.'),
 ('Quantos dias por mês trabalha quem faz 4x2?', 'Cerca de 20 dias num mês de 30 dias: são 5 ciclos de 6 dias, com 4 dias de trabalho em cada.'),
 ('A 4x2 com 12 horas por dia é permitida?', 'Com 12 horas, as semanas de 5 dias somam 60 horas, muito acima das 42. Turnos de 12 horas só são permitidos no regime 12x36 ou parecido, com acordo escrito (CLT, art. 59-A).'),
 ('Qual a diferença entre 4x2 e 5x2?', 'Na 5x2 as folgas costumam ficar nos mesmos dias da semana. Na 4x2 elas andam um dia a cada semana, e a pessoa trabalha no máximo 4 dias seguidos.')],
'5x2', 'Montar a escala no gerador')

# ---------- Revezamento em 3 turnos ----------
guide('escala-revezamento-3-turnos', 'Escala de revezamento em 3 turnos: como montar',
      'Escala de revezamento em 3 turnos: horários, regras e quantas pessoas | EscalaCLT',
      'Como montar a escala de revezamento em 3 turnos (manhã, tarde e noite): jornada de 6 horas, adicional noturno, descanso de 11 horas e quantas pessoas você precisa.',
      'Manhã, tarde e noite: como girar a equipe sem quebrar o descanso de 11 horas e quantas pessoas são necessárias para cobrir 24 horas.',
'''
<p><b>Resumo:</b> quem trabalha em turnos que se alternam entre manhã, tarde e noite está em <b>turno ininterrupto de revezamento</b>. A Constituição limita essa jornada a <b>6 horas por dia</b>, salvo negociação coletiva, que pode chegar a 8 horas. A troca de turno deve ir para a frente (manhã → tarde → noite), sempre depois de uma folga, para garantir as 11 horas de descanso.</p>

<h2>Exemplo de turnos</h2>
<div class="scroll"><table><thead><tr><th>Turno</th><th>Com acordo coletivo (8h)</th><th>Sem acordo (6h)</th></tr></thead><tbody>
<tr><td>Manhã</td><td>6h às 14h</td><td>6h às 12h</td></tr>
<tr><td>Tarde</td><td>14h às 22h</td><td>12h às 18h</td></tr>
<tr><td>Noite</td><td>22h às 6h</td><td>18h às 0h, e 0h às 6h num 4º turno</td></tr>
</tbody></table></div>
<p>Sem acordo coletivo, cobrir 24 horas com turnos de 6 horas exige 4 turnos por dia, não 3.</p>

<h2>As regras que mais pesam</h2>
<ul>
<li><b>Jornada de 6 horas</b> no turno ininterrupto de revezamento (Constituição, art. 7º, XIV). Mais que isso, só com convenção ou acordo coletivo.</li>
<li><b>Horário noturno</b> (das 22h às 5h): a hora conta como 52 minutos e 30 segundos e tem adicional de pelo menos 20% (CLT, art. 73).</li>
<li><b>11 horas de descanso</b> entre o fim de um turno e o começo do próximo (CLT, art. 66). Sair às 22h e entrar às 6h do dia seguinte dá só 8 horas: não pode.</li>
<li><b>2 folgas por semana</b> e até 42 horas semanais, como em qualquer escala desde 16/12/2026.</li>
</ul>

<h2>Como girar os turnos sem quebrar o descanso</h2>
<p>Troque o turno só depois das folgas, e sempre para a frente: quem fez a semana da manhã vai para a tarde, e quem fez a tarde vai para a noite. Girar para trás (da noite para a manhã) sem folga no meio deixa a pessoa com poucas horas de descanso.</p>

<h2>Quantas pessoas são necessárias</h2>
<p>Some quantos turnos precisam de gente na semana e divida pelo número de turnos que cada pessoa faz por semana. Com 1 pessoa por turno, 3 turnos de 8 horas, todos os dias: 21 turnos por semana ÷ 5 turnos por pessoa = 4,2, ou seja, <b>5 pessoas</b>. Com 2 pessoas por turno, são 42 ÷ 5 = 8,4, ou seja, <b>9 pessoas</b>. Arredonde sempre para cima, para cobrir folgas e férias.</p>

<h2>Como montar no gerador</h2>
<p>No gerador, cadastre os três turnos (Manhã, Tarde, Noite) com a carga de cada um e o mínimo de pessoas, e deixe a equipe em Rodízio. A ferramenta distribui as folgas, confere as 11 horas de descanso e avisa quando falta gente em algum turno.</p>
''',
[('O que é turno ininterrupto de revezamento?', 'É quando a pessoa alterna entre turnos que cobrem o dia e a noite, como manhã, tarde e noite. Para esse trabalho a Constituição limita a jornada a 6 horas por dia, salvo negociação coletiva.'),
 ('Revezamento em 3 turnos pode ter jornada de 8 horas?', 'Pode, se houver convenção ou acordo coletivo que autorize. Sem isso, o limite é de 6 horas por dia.'),
 ('Quem trabalha à noite recebe a mais?', 'Sim. Das 22h às 5h, o adicional noturno é de pelo menos 20%, e cada hora noturna conta como 52 minutos e 30 segundos (CLT, art. 73).'),
 ('Posso sair às 22h e entrar às 6h no dia seguinte?', 'Não. Entre o fim de uma jornada e o começo da outra é preciso ter pelo menos 11 horas de descanso (CLT, art. 66). Das 22h às 6h são só 8 horas.')],
'5x2', 'Montar a escala de turnos no gerador')

# ---------- Escala mensal para imprimir ----------
guide('escala-mensal-para-imprimir', 'Escala mensal de trabalho para imprimir',
      'Escala mensal de trabalho para imprimir: pronta e dentro da lei | EscalaCLT',
      'Monte a escala mensal de trabalho da equipe e imprima em uma folha, já com folgas, domingos e feriados conferidos. Ou copie para o Excel e o Google Sheets. Grátis.',
      'Em vez de preencher uma tabela em branco, gere a escala do mês já certa e imprima em uma folha para colar na parede da loja.',
'''
<p><b>Resumo:</b> uma escala mensal em branco obriga você a conferir na mão as 2 folgas por semana, os domingos e as 11 horas de descanso de cada pessoa. O gerador do EscalaCLT preenche o mês sozinho e confere tudo. Depois é só clicar em <b>Imprimir</b> ou em <b>Copiar para planilha</b>.</p>

<h2>Como gerar e imprimir a escala do mês</h2>
<ol>
<li><b>Escolha um modelo</b> parecido com o seu negócio (loja de shopping, loja pequena, com meio período, 12x36).</li>
<li><b>Troque os nomes</b> pelos da sua equipe e ajuste o horário da loja.</li>
<li><b>Marque os feriados</b> e os dias em que a loja fecha no mês.</li>
<li><b>Confira os avisos</b>: se faltar algo, a seção fica em laranja.</li>
<li><b>Clique em Imprimir</b>, no fim da escala. A folha sai na horizontal, só com a escala e a legenda.</li>
</ol>

<h2>O que a escala impressa mostra</h2>
<ul>
<li>Uma linha por pessoa e uma coluna por dia do mês.</li>
<li>O turno de cada dia, as folgas, os feriados e os dias em que a loja fecha.</li>
<li>Os domingos destacados, para todos verem o rodízio.</li>
</ul>

<h2>Prefere Excel ou Google Sheets?</h2>
<p>Clique em <b>Copiar para planilha</b> e cole na primeira célula da planilha. Cada pessoa vira uma linha e cada dia uma coluna, com o turno ou a folga escritos por extenso. Dali dá para imprimir, mandar por WhatsApp ou guardar.</p>

<h2>Por que não usar uma escala em branco</h2>
<p>Com uma tabela em branco, os erros mais comuns são: alguém trabalhando 7 dias seguidos, folga de domingo esquecida, quem fecha a loja às 22h abrindo às 8h no dia seguinte e semana passando de 42 horas. O gerador avisa cada um desses casos antes de você imprimir.</p>
''',
[('A escala precisa ficar exposta na loja?', 'A CLT pede que o horário de trabalho fique à vista dos empregados (art. 74), e muitas convenções do comércio pedem a escala de folgas com antecedência. Imprimir e colar no mural é o jeito mais comum.'),
 ('Com quanto tempo de antecedência devo divulgar a escala do mês?', 'A CLT não fixa prazo, mas o costume, e várias convenções coletivas, pedem a escala antes do início do mês. Confira a convenção da sua categoria.'),
 ('Dá para imprimir pelo celular?', 'Sim. No celular, use a opção de imprimir ou de salvar em PDF do navegador. O resultado pode ser enviado pelo WhatsApp.'),
 ('A escala impressa vale como controle de ponto?', 'Não. A escala mostra o que foi planejado. O controle de ponto registra o que foi trabalhado de fato e continua obrigatório para empresas com mais de 20 empregados (CLT, art. 74, §2º).')],
'loja-pequena', 'Gerar a escala do mês')


# ---------- Índice dos guias ----------
idx = strip('Guias de escala de trabalho', 'Passo a passo, regras e exemplos prontos para abrir no gerador.') + '<main class="band"><div class="wrap doc"><ul class="rel big">' + \
    ''.join(f'<li><a href="/{u}">{t}</a></li>' for u, t in GUIDES) + \
    '<li><a href="/nova-lei-jornada-42-horas">Nova jornada de 42 horas e 2 folgas: o que muda</a></li></ul>' + \
    '<a class="cta" href="/">Abrir o gerador de escala →</a></div></main>'
page('guias', 'Guias de escala de trabalho: 5x2, 12x36, domingos e meio período | EscalaCLT',
     'Guias práticos para montar a escala de trabalho: passo a passo, escala 5x2, 12x36, folga no domingo no comércio e meio período, com exemplos prontos.', idx)

GUIDE_URLS = ['/guias'] + ['/' + u for u, t in GUIDES]
