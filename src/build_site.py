import re, json, os
exec(open('/tmp/claude-0/new_look.py', encoding='utf-8').read())
SRC = '/tmp/claude-0/escala/escala-de-folgas.html'
OUT = '/tmp/claude-0/site'
BASE = 'https://escalaclt.com.br'
EMAIL = 'hello@escalaclt.com.br'
FORM_TO = 'hello@escalaclt.com.br'
src = open(SRC, encoding='utf-8').read()
lines = src.split('\n')
css = src[src.index('<style>') + 7:src.index('</style>')]
script = src[src.index('<script>'):src.index('</script>') + 9]
body_start = src.index('<header class="band strip">')
body_end = src.index('<script>')
body = src[body_start:body_end]

extra_css = '''
[hidden]{display:none!important}
html{-webkit-text-size-adjust:100%}
a{color:inherit}
nav.top{display:flex;flex-wrap:wrap;align-items:center;gap:6px 20px;margin:0 0 22px;font-size:15px}
nav.top a{color:#fff;text-decoration:none;opacity:.85}
nav.top a:hover{opacity:1;text-decoration:underline}
nav.top .brand{font:700 20px/1 var(--fd);opacity:1;margin-right:auto;display:inline-flex;align-items:center;gap:8px}
nav.top .brand i{width:14px;height:14px;border-radius:3px;background:#ffc21a;display:inline-block}
footer.site{border-top:1px solid var(--line);margin-top:30px;padding-block:28px;padding-left:max(5vw,16px);padding-right:max(5vw,16px);font-size:14px;color:var(--sub)}
footer.site .wrap{display:flex;flex-wrap:wrap;gap:10px 24px;align-items:center}
footer.site a{color:var(--sub)}
footer.site .sp2{margin-left:auto}
.doc{max-width:760px}
.doc h2{margin:34px 0 10px}
.doc p,.doc li{font-size:17px;line-height:1.65}
.doc table{font-size:15px;margin:10px 0}
.doc th,.doc td{text-align:left;padding:8px 12px;height:auto;white-space:normal}
.tl{display:grid;gap:0;margin:18px 0 8px;border-left:3px solid var(--line);padding-left:20px}
.tl div{position:relative;padding:0 0 18px}
.tl div::before{content:"";position:absolute;left:-29px;top:4px;width:15px;height:15px;border-radius:50%;background:var(--card);border:3px solid var(--line)}
.tl div.on::before{background:#ffc21a;border-color:#1b1c20}
.tl b{display:block;font:700 19px/1.2 var(--fd)}
.tl span{color:var(--sub);font-size:16px}
.cta{display:inline-flex;align-items:center;min-height:50px;padding:0 26px;border-radius:999px;background:#1b1c20;color:#fff;text-decoration:none;font-weight:700;margin:8px 0}
.fb{margin:34px 0 8px;background:#ffc21a;color:#1b1c20;border-radius:16px;padding:26px max(4vw,18px);display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.4fr);gap:18px 34px;align-items:start}
.fb h2{margin:0 0 8px;font:800 clamp(24px,3.2vw,32px)/1.1 var(--fd);letter-spacing:-.02em;color:#1b1c20}
.fb p{margin:0;font-size:16px;line-height:1.5}
.fb form{display:grid;gap:10px}
.fb textarea,.fb input[type=email]{width:100%;font:inherit;font-size:16px;border:2px solid #1b1c20;border-radius:10px;padding:10px 12px;background:#fff;color:#1b1c20}
.fb textarea{min-height:110px;resize:vertical}
.fb label.ck{display:flex;gap:8px;align-items:flex-start;font-size:14px}
.fb label.ck input{width:auto;margin-top:3px}
.fb button{justify-self:start;min-height:46px;padding:0 24px;border:0;border-radius:10px;background:#1b1c20;color:#fff;font:700 16px var(--ft);cursor:pointer}
.fb button:disabled{opacity:.6;cursor:wait}
.fb .msg{font-weight:600;font-size:15px}
.fb .hp{position:absolute;left:-9999px}
@media (max-width:720px){.fb{grid-template-columns:1fr}}
#ck{position:fixed;z-index:50;left:max(16px,env(safe-area-inset-left,0px));right:max(16px,env(safe-area-inset-right,0px));bottom:calc(16px + env(safe-area-inset-bottom,0px));max-width:640px;margin:0 auto;background:#1b1c20;color:#fff;border-radius:16px;padding:16px 18px;box-shadow:0 20px 40px -12px rgba(0,0,0,.5);display:flex;flex-wrap:wrap;gap:12px 18px;align-items:center}
#ck[hidden]{display:none!important}
#ck p{margin:0;flex:1 1 300px;font-size:15px;line-height:1.45}
#ck a{color:#ffc21a}
#ck div{display:flex;gap:8px}
#ck button{min-height:44px;padding:0 20px;border-radius:10px;font:700 15px var(--ft);cursor:pointer;border:0}
#ck #ck-yes{background:#ffc21a;color:#1b1c20}
#ck #ck-no{background:transparent;color:#fff;border:1px solid rgba(255,255,255,.4)}
nav.top a:not(.brand){padding:7px 12px;border-radius:999px;opacity:.8}
nav.top a:not(.brand):hover{background:rgba(255,255,255,.08);opacity:1;text-decoration:none}
nav.top a[href="/#sugestoes"]{background:#ffc21a;color:#1b1c20;opacity:1;font-weight:700}
@media (max-width:640px){nav.top{gap:6px}nav.top .brand{flex-basis:100%;margin-bottom:6px}nav.top a:not(.brand){font-size:14px;padding:6px 10px;background:rgba(255,255,255,.07)}nav.top a[href="/#sugestoes"]{background:#ffc21a}}
footer.site{background:#141519;color:#a9abb3;border-top:0;margin-top:40px}
footer.site a{color:#d6d8de}
.faq{background:var(--card);border-radius:20px;box-shadow:var(--sh);padding:6px 22px}
.faq details:last-child{border-bottom:0}
.fb{border-radius:24px;box-shadow:0 20px 40px -20px rgba(120,80,0,.45)}
.rel{padding-left:0;list-style:none;display:grid;gap:8px}
.rel li a{display:block;padding:12px 16px;background:var(--card);border-radius:14px;box-shadow:var(--sh);text-decoration:none;font-weight:600}
.rel li a:hover{box-shadow:0 0 0 2px #ffc21a}
.rel.big li a{font:700 19px/1.3 var(--fd);padding:18px 20px}
.doc .scroll table td.wk-f{background:#ffc21a;color:#1b1c20;font-weight:700}
.doc .scroll{margin:12px 0}
.guias-home{margin:30px 0 0}
.faq details{border-bottom:1px solid var(--line);padding:12px 0}
.faq summary{font-weight:600;cursor:pointer;font-size:17px}
.faq p{margin:8px 0 0}
'''

favicon = "data:image/svg+xml," + "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%23121212'/%3E%3Crect x='6' y='6' width='9' height='9' rx='1.5' fill='%23FFD23F'/%3E%3Crect x='17' y='6' width='9' height='9' rx='1.5' fill='%23ffffff'/%3E%3Crect x='6' y='17' width='9' height='9' rx='1.5' fill='%23ffffff'/%3E%3Crect x='17' y='17' width='9' height='9' rx='1.5' fill='%23FF6B4A'/%3E%3C/svg%3E"

extra_css += NEW_CSS + SWAP_CSS
script = script.replace('function render(', ACC_JS + SWAP_JS + '\nfunction render(', 1).replace('drawCal(days);\nsave();\n}', 'accUpd(alerts);\ndrawCal(days);\nsave();\n}', 1)
assert 'accUpd(alerts)' in script and 'function accInit' in script

def nav():
    return ('<nav class="top" aria-label="Menu"><a class="brand" href="/">' + LOGO + 'EscalaCLT</a>'
            '<a href="/">Gerador de escala</a><a href="/nova-lei-jornada-42-horas">Nova lei 2026</a>'
            '<a href="/minha-escala-esta-certa">Verificar escala</a><a href="/guias">Guias</a><a href="/#sugestoes">Enviar sugestão</a></nav>')

def footer():
    return (f'<footer class="site"><div class="wrap"><span>EscalaCLT · ferramenta gratuita, sem cadastro</span>'
            f'<a href="/guias">Guias</a><a href="/nova-lei-jornada-42-horas">Nova lei da jornada</a><a href="/sobre">Sobre e contato</a>'
            f'<a href="/privacidade">Privacidade</a><a href="#" data-ck>Cookies</a><span class="sp2">{EMAIL}</span></div></footer>')

GA_ID = 'G-95XQCCYNY0'
# Analytics só carrega depois que a pessoa aceita os cookies (LGPD).
GA_HEAD = ("<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
  "window.__ga=function(){if(window.__gaOn)return;window.__gaOn=1;window['ga-disable-" + GA_ID + "']=false;"
  "var s=document.createElement('script');s.async=1;s.src='https://www.googletagmanager.com/gtag/js?id=" + GA_ID + "';"
  "document.head.appendChild(s);gtag('js',new Date());gtag('config','" + GA_ID + "')};"
  "try{if(localStorage.getItem('ck')==='1')window.__ga()}catch(e){}</script>")
COOKIE_BANNER = """<div class="ck" id="ck" role="dialog" aria-label="Cookies" hidden>
<p><b>Cookies de estatística.</b> Usamos o Google Analytics para saber quais páginas são mais vistas. Ele só é ativado se você aceitar. A sua escala nunca sai do seu navegador. <a href="/privacidade">Saiba mais</a></p>
<div><button type="button" class="ghost" id="ck-no">Recusar</button><button type="button" id="ck-yes">Aceitar</button></div>
</div>
<script>(function(){var b=document.getElementById('ck');function g(){try{return localStorage.getItem('ck')}catch(e){return null}}function set(v){try{localStorage.setItem('ck',v)}catch(e){}}
if(g()===null)b.hidden=false;
document.getElementById('ck-yes').onclick=function(){set('1');b.hidden=true;window.__ga&&window.__ga()};
document.getElementById('ck-no').onclick=function(){set('0');b.hidden=true;window['ga-disable-""" + GA_ID + """']=true;
document.cookie.split(';').forEach(function(c){var n=c.split('=')[0].trim();if(n.indexOf('_ga')===0){['','.escalaclt.com.br','escalaclt.com.br'].forEach(function(d){document.cookie=n+'=;expires=Thu, 01 Jan 1970 00:00:00 GMT;path=/'+(d?';domain='+d:'')})}})};
document.addEventListener('click',function(e){if(e.target.closest('[data-ck]')){e.preventDefault();b.hidden=false;document.getElementById('ck-yes').focus()}});})();</script>"""

def page(path, title, desc, content, scripts='', schema=None):
    url = BASE + ('/' if path == 'index' else '/' + path)
    ld = f'<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>' if schema else ''
    html = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
{GA_HEAD}
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="EscalaCLT">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="pt_BR">
<meta name="theme-color" content="#FFD23F">
<link rel="icon" href="{favicon}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
<style>{css}{extra_css}</style>
{ld}
</head>
<body data-pal="c">
{content}
{footer()}
{COOKIE_BANNER}
{scripts}
</body>
</html>
'''
    fn = os.path.join(OUT, 'index.html' if path == 'index' else path + '.html')
    open(fn, 'w', encoding='utf-8').write(html)

# ---------- index (the tool) ----------
b = body
b = b.replace('<header class="band strip"><div class="wrap">\n<h1>Escala de folgas</h1>',
              '<header class="band strip"><div class="wrap">\n' + nav() + '\n<h1>Gerador de escala de trabalho</h1>', 1)
b = b.replace('<b>Lei nova:</b>', '<b>Lei nova:</b>', 1)
b = b.replace('A escala é uma sugestão.', 'Quer entender a mudança da lei? Leia o <a href="/nova-lei-jornada-42-horas">guia da nova jornada de 42 horas</a>. A escala é uma sugestão.', 1)
assert 'Gerador de escala de trabalho</h1>' in b and 'guia da nova jornada' in b
b = hero_html(nav()) + b[b.index('</header>') + 9:]
b = re.sub(r'<div class="law"><b>Lei nova:</b>.*?</div>\n', '', b, count=1, flags=re.S)
_ci = b.index('<details class="law" id="confira"'); _cj = b.index('</details>', _ci) + 10
b = b[:_ci] + STATS + b[_cj:]
b = b.replace('<section class="ctrl"', ACC_TOP + '<section class="ctrl"', 1)
b = b.replace('<button id="copy" type="button"', '<button class="ghost" id="printb" type="button" onclick="window.print()">Imprimir</button><button id="copy" type="button"', 1)
assert 'id="printb"' in b
assert 'class="hero"' in b and 'class="stats"' in b and 'accbar' in b and 'Lei nova:' not in b
faq_index = '''
<h2>Perguntas frequentes</h2>
<div class="faq">
<details><summary>O intervalo de almoço conta como hora trabalhada?</summary><p>Não. Pela CLT (art. 71, §2º), o intervalo não entra na jornada. Quem trabalha 8 horas com 1 hora de almoço fica 9 horas na loja: entra às 10h e sai às 19h. Na escala 6x1 de 44 horas, eram 7h20 de trabalho mais 1 hora de intervalo, ou 8h20 dentro da loja. Para jornadas de 4 a 6 horas, o intervalo é de 15 minutos; até 4 horas, não há intervalo obrigatório.</p></details>
<details><summary>Como fazer a escala de quem trabalha meio período?</summary><p>Clique em Jornada ao lado do nome e informe as horas por semana e, se quiser, quantos dias a pessoa trabalha. O gerador calcula a carga de cada dia, aplica o intervalo certo, dá as folgas a mais e avisa se alguma semana passar do contrato. O regime de tempo parcial vai até 30 horas por semana (CLT art. 58-A).</p></details>
<details><summary>Dá para deixar as duas folgas da semana juntas?</summary><p>Sim. Em Regras do mês, escolha Folgas juntas: Quando possível junta as folgas sem deixar nenhum turno abaixo do mínimo; Sempre junta todas e avisa onde faltou gente. As duas folgas ficam na mesma semana, para ninguém passar do limite de horas semanais, e por causa do domingo de folga em rodízio elas tendem a cair entre domingo e quarta.</p></details>
<details><summary>A escala 6x1 ainda é permitida?</summary><p>Até 15/12/2026, sim. A partir de 16/12/2026, a Emenda Constitucional 141 exige 2 folgas remuneradas em toda semana, então a 6x1 deixa de ser permitida para quem trabalha com carteira assinada. O gerador avisa quando a escala escolhida não cumpre a regra da data.</p></details>
<details><summary>Qual é o limite de horas por semana?</summary><p>44 horas até 15/12/2026, 42 horas a partir de 16/12/2026 e 40 horas a partir de dezembro de 2027. O limite de 8 horas por dia continua, mas até 15/12/2027 uma decisão do STF permite dividir as 42 horas em 5 dias de até 8h24 quando não houver acordo coletivo. A ferramenta confere cada semana pela regra que vale naquela data.</p></details>
<details><summary>Como funciona o rodízio de domingos?</summary><p>No comércio, cada pessoa precisa folgar pelo menos um domingo a cada 3 semanas (Lei 10.101/2000). O gerador distribui os domingos em rodízio para que nunca fiquem muitas pessoas de folga no mesmo domingo, e o rodízio continua de um mês para o outro.</p></details>
<details><summary>Minha loja fecha mais cedo no sábado. O gerador faz isso?</summary><p>Faz. Em Horário da loja, coloque o horário do sábado (por exemplo, 8h às 13h). Quem trabalha no sábado fica só esse tempo, e o gerador desconta as horas certas da semana. Como de segunda a sexta mais o sábado passaria de 42 horas, cada pessoa continua com 2 folgas por semana: o domingo, se a loja fecha, e mais um dia. Para começar pronto, use o modelo Loja de rua (sábado até 13h).</p></details>
<details><summary>Preciso criar conta ou pagar?</summary><p>Não. O gerador é grátis e funciona direto no navegador. Os nomes e horários que você digita ficam só no seu aparelho e não são enviados para nenhum servidor.</p></details>
<details><summary>Como passo a escala para o Excel ou Google Sheets?</summary><p>Clique em "Copiar para planilha" e cole na primeira célula da planilha. Cada pessoa vira uma linha e cada dia uma coluna, com o turno ou a folga escritos por extenso.</p></details>
</div>
'''
fb_html = """
<section class="fb" id="sugestoes" aria-labelledby="fbh">
<div><h2 id="fbh">Achou um erro ou tem uma ideia?</h2><p>A ferramenta melhora com o que você conta. Escreva aqui: a mensagem chega direto para quem faz o EscalaCLT. Se quiser resposta, deixe seu e-mail.</p></div>
<form id="fbf" novalidate>
<textarea id="fbm" name="mensagem" required placeholder="Ex.: na minha loja duas pessoas abrem no sábado e a escala mostrou só uma." aria-label="Sua sugestão ou problema"></textarea>
<input type="email" id="fbe" name="email" placeholder="Seu e-mail (opcional)" aria-label="Seu e-mail (opcional)" autocomplete="email">
<label class="ck"><input type="checkbox" id="fbc" checked> Enviar junto a configuração da minha escala (tipo, turnos, horários e alertas, sem os nomes). Ajuda a encontrar o problema.</label>
<input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<button type="submit" id="fbb">Enviar</button>
<div class="msg" id="fbs" role="status"></div>
</form>
</section>
"""
fb_js = """<script>
(function(){const f=document.getElementById("fbf");if(!f)return;const s=document.getElementById("fbs"),b=document.getElementById("fbb");
f.addEventListener("submit",async e=>{e.preventDefault();const m=document.getElementById("fbm").value.trim();if(m.length<3){s.textContent="Escreva sua mensagem antes de enviar.";return}
if(f._honey.value)return;b.disabled=true;s.textContent="Enviando...";
let cfg="";if(document.getElementById("fbc").checked){try{const st=JSON.parse(localStorage.getItem("escala-folgas-v4")||"{}").st||{};const c=JSON.parse(JSON.stringify(st));(c.staff||[]).forEach((p,i)=>{p[0]="Pessoa "+(i+1)});cfg=JSON.stringify(c)}catch(err){}
const al=[...document.querySelectorAll("#alerts li")].map(l=>l.innerText).join(" | ");cfg=cfg+(al?" || Alertas: "+al:"")}
try{const r=await fetch("https://formsubmit.co/ajax/FORM_TO",{method:"POST",headers:{"Content-Type":"application/json","Accept":"application/json"},body:JSON.stringify({mensagem:m,email:document.getElementById("fbe").value.trim()||"(não informado)",configuracao:cfg||"(não enviada)",pagina:location.href,_subject:"EscalaCLT: nova sugestão",_template:"table",_captcha:"false"})});
const j=await r.json().catch(()=>({}));if(r.ok&&String(j.success)==="true"){f.reset();document.getElementById("fbc").checked=true;s.textContent="Obrigado! Sua mensagem foi enviada."}else throw 0}
catch(err){s.textContent="Não foi possível enviar agora. Tente de novo em instantes ou escreva para EMAIL."}
b.disabled=false});})();
</script>""".replace("FORM_TO",FORM_TO).replace("EMAIL",EMAIL)
guias_home = MODS_HTML
b = b.replace('</div></main>', fb_html + guias_home + faq_index + '</div></main>', 1)
schema_app = {"@context": "https://schema.org", "@type": "WebApplication", "name": "EscalaCLT – Gerador de escala de trabalho",
              "url": BASE + "/", "applicationCategory": "BusinessApplication", "operatingSystem": "Web",
              "inLanguage": "pt-BR", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "BRL"},
              "description": "Gerador gratuito de escala de trabalho 5x2, 6x1 e 12x36 com turnos, rodízio de domingos e conferência da nova jornada de 42 horas."}
page('index', 'Gerador de escala de trabalho grátis: 5x2, 6x1 e 12x36 | EscalaCLT',
     'Monte a escala de folgas do mês em segundos: turnos, rodízio de domingos e cobertura mínima, já com a nova jornada de 42 horas e 2 folgas por semana. Grátis e sem cadastro.',
     b, script + fb_js + EVENTS_JS, schema_app)

# ---------- article: new law ----------
def strip(h1, sub):
    return f'<header class="band strip"><div class="wrap">{nav()}<h1>{h1}</h1><p>{sub}</p></div></header>'

art = strip('Nova jornada de trabalho: 42 horas e 2 folgas por semana',
            'O que muda com a Emenda Constitucional 141, quando cada regra começa a valer e como refazer a escala da sua equipe.') + '''
<main class="band"><div class="wrap doc">
<p><b>Resumo:</b> a partir de <b>16 de dezembro de 2026</b>, o limite passa a ser de <b>42 horas por semana</b>, com <b>2 folgas remuneradas por semana</b>. Na prática, é o fim da escala 6x1 para quem trabalha com carteira assinada. Em <b>dezembro de 2027</b>, o limite cai para <b>40 horas</b>. O limite de 8 horas por dia não muda.</p>
<a class="cta" href="/">Montar a escala com as novas regras →</a>

<h2>Quando cada regra começa a valer</h2>
<div class="tl">
<div><b>Até 15/12/2026</b><span>Regra antiga: até 44 horas por semana e 1 folga semanal. A escala 6x1 ainda é permitida.</span></div>
<div class="on"><b>A partir de 16/12/2026</b><span>Até 42 horas por semana e 2 folgas remuneradas por semana, uma de preferência no domingo.</span></div>
<div><b>16/12/2027</b><span>Até 40 horas por semana, segundo o decreto que regulamentou a emenda (19/11/2026). O divisor do salário-hora passa de 210 para 200.</span></div>
</div>

<h2>O que muda na escala da sua equipe</h2>
<ul>
<li><b>2 folgas em toda semana.</b> Só convenção ou acordo coletivo pode fazer as folgas variarem de semana para semana: aí vale a média de 2 por semana no mês, com pelo menos 1 folga em toda semana. Acordo individual não serve.</li>
<li><b>Ninguém pode passar de 6 dias seguidos sem folga.</b> Essa regra continua valendo.</li>
<li><b>Uma das folgas de preferência no domingo.</b> No comércio, continua valendo a regra de pelo menos um domingo de folga a cada 3 semanas.</li>
<li><b>8 horas por dia continua sendo o limite, com uma exceção na transição.</b> Em 12/11/2026, o ministro Flávio Dino (STF) decidiu, em liminar que ainda vai ao Plenário, que sem acordo ou convenção coletiva até 15/12/2026 as 42 horas podem ser divididas em 5 dias de até 8h24, sem hora extra pelos 24 minutos, até 15/12/2027. A mesma decisão deixa a frequência e a distribuição das 2 folgas para acordo ou convenção coletiva.</li>
<li><b>O salário não pode ser reduzido</b> por causa da mudança.</li>
</ul>

<h2>Como fica cada tipo de escala</h2>
<div class="scroll"><table>
<thead><tr><th>Escala</th><th>Antes de 16/12/2026</th><th>A partir de 16/12/2026</th></tr></thead>
<tbody>
<tr><td><b>6x1</b></td><td>Permitida, com até 7h20 por dia (44h na semana)</td><td>Não cumpre as 2 folgas semanais. Precisa virar 5x2 ou outra escala com 2 folgas.</td></tr>
<tr><td><b>5x2</b></td><td>Permitida, com até 8h48 por dia em alguns acordos</td><td>Vira o padrão: 5 dias de 8h dão 40h, dentro do limite de 42h.</td></tr>
<tr><td><b>12x36</b></td><td>Permitida por acordo individual escrito ou convenção coletiva</td><td>Confira a convenção da sua categoria: setores com regimes próprios precisam se ajustar.</td></tr>
</tbody></table></div>

<h2>Exemplo: loja de shopping com 9 pessoas</h2>
<p>Uma loja aberta de segunda a sábado das 10h às 22h e no domingo das 14h às 20h, com turnos de abertura (10h às 19h), intermediário (12h às 21h) e fechamento (13h às 22h), cada um com 8 horas de trabalho e 1 hora de intervalo. Em 5x2, cada pessoa trabalha 40 horas por semana e tem cerca de 9 folgas no mês. Com 9 pessoas, dá para manter 2 pessoas na abertura e 2 no fechamento todos os dias.</p>
<p>Esse é exatamente o exemplo que aparece pronto no <a href="/">gerador de escala</a>: abra, troque pelos nomes e horários da sua loja e confira os alertas.</p>

<h2>Perguntas frequentes</h2>
<div class="faq">
<details><summary>As 2 folgas precisam ser seguidas?</summary><p>As informações oficiais divulgadas até agora não exigem que as 2 folgas sejam em dias seguidos. Exige 2 folgas em toda semana (ou, com convenção ou acordo coletivo, média de 2 no mês com pelo menos 1 em toda semana) e no máximo 6 dias seguidos de trabalho. Confira se a convenção coletiva da sua categoria tem alguma regra própria.</p></details>
<details><summary>Quem já trabalha 40 horas ou menos é afetado?</summary><p>Jornadas que já são de 40 horas ou menos não precisam ser reduzidas de novo.</p></details>
<details><summary>Pequenas empresas e MEIs têm regra diferente?</summary><p>A emenda prevê que uma lei complementar pode adaptar as regras para MEIs, microempresas e empresas de pequeno porte. Até essa lei sair, vale a regra geral.</p></details>
<details><summary>E o banco de horas e as horas extras?</summary><p>Continuam existindo nas condições da CLT e dos acordos coletivos. O que muda é o limite normal da semana a partir do qual as horas passam a contar como extras.</p></details>
</div>

<h2>Fontes</h2>
<ul>
<li><a href="https://www.gov.br/trabalho-e-emprego/pt-br/noticias-e-conteudo/2026/outubro/congresso-nacional-promulga-pec-que-reduz-jornada-de-trabalho-e-estabelece-dois-dias-de-descanso-remunerado">Ministério do Trabalho e Emprego: Congresso promulga PEC que reduz a jornada</a></li>
<li><a href="https://www12.senado.leg.br/noticias/materias/2026/11/13/senado-aprova-fim-da-6x1-e-garante-dois-dias-de-descanso-semanal">Senado Notícias: fim da 6x1 e dois dias de descanso semanal</a></li>
<li><a href="https://www.camara.leg.br/noticias/1277141-CAMARA-APROVA-EM-DOIS-TURNOS-FIM-DA-ESCALA-6X1-COM-JORNADA-MAXIMA-DE-40-HORAS-SEMANAIS">Câmara dos Deputados: aprovação em dois turnos</a></li>
</ul>
<p class="hint">Este guia explica a regra geral e não substitui orientação jurídica. Última atualização: dezembro de 2026.</p>
<a class="cta" href="/">Abrir o gerador de escala →</a>
</div></main>'''
schema_art = {"@context": "https://schema.org", "@type": "Article", "headline": "Nova jornada de trabalho: 42 horas e 2 folgas por semana",
              "inLanguage": "pt-BR", "datePublished": "2026-12-03", "dateModified": "2026-12-03",
              "mainEntityOfPage": BASE + "/nova-lei-jornada-42-horas", "publisher": {"@type": "Organization", "name": "EscalaCLT"}}
page('nova-lei-jornada-42-horas', 'Nova jornada de 42 horas e 2 folgas por semana: o que muda na escala | EscalaCLT',
     'A partir de 16/12/2026 o limite é de 42 horas por semana com 2 folgas, e cai para 40 horas em dezembro de 2027. Veja o que muda na escala 6x1, 5x2 e 12x36.',
     art, '', schema_art)

# ---------- sobre ----------
sobre = strip('Sobre o EscalaCLT', 'Uma ferramenta gratuita para montar a escala de trabalho da sua equipe sem planilha e sem cadastro.') + f'''
<main class="band"><div class="wrap doc">
<p>O EscalaCLT nasceu da rotina de quem gerencia loja: todo mês, alguém precisa sentar com uma planilha e encaixar folgas, domingos, turnos e férias sem deixar o caixa vazio e sem quebrar nenhuma regra. É um trabalho repetitivo, fácil de errar e que ficou mais difícil com a nova jornada de 42 horas e 2 folgas por semana.</p>
<p>O gerador faz a primeira versão da escala em segundos e aponta os problemas: alguém com dias seguidos demais, horas acima do limite da semana, descanso curto entre um turno e outro, domingos seguidos sem folga ou turno sem o mínimo de pessoas. Você ajusta o que quiser com um clique e copia o resultado para a planilha.</p>
<p>Tudo roda no seu navegador. Os nomes e horários que você digita não são enviados para nenhum servidor.</p>
<h2>Contato</h2>
<p>Encontrou um erro, tem uma regra da sua categoria que a ferramenta não cobre ou uma sugestão? Escreva para <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<p class="hint">O EscalaCLT é um projeto independente. As regras usadas são as gerais da CLT e da Constituição; convenções coletivas podem ter regras próprias.</p>
<a class="cta" href="/">Abrir o gerador de escala →</a>
</div></main>'''
page('sobre', 'Sobre e contato | EscalaCLT', 'Quem faz o EscalaCLT, o gerador gratuito de escala de trabalho, e como entrar em contato.', sobre)

# ---------- privacidade ----------
priv = strip('Política de privacidade', 'Como o EscalaCLT trata os seus dados.') + f'''
<main class="band"><div class="wrap doc">
<h2>Os dados da sua escala</h2>
<p>O gerador funciona inteiramente no seu navegador. Os nomes, turnos e horários que você digita ficam guardados apenas no próprio aparelho (no armazenamento local do navegador), para que a escala continue lá quando você voltar. Eles não são enviados para nenhum servidor nosso e você pode apagá-los limpando os dados do site no navegador.</p>
<h2>Estatísticas e anúncios</h2>
<p>Usamos o Google Analytics para entender de forma agregada quais páginas são mais visitadas, mas só se você aceitar no aviso de cookies. Sem a sua aceitação, ele não é carregado e nenhum cookie de estatística é gravado. Quando aceito, ele usa cookies e recebe informações como páginas vistas, tipo de aparelho e localização aproximada, mas nunca o conteúdo da sua escala. Você pode mudar a escolha a qualquer momento no link <a href="#" data-ck>Cookies</a>, no rodapé.</p>
<p>O site pode exibir anúncios do Google AdSense. Fornecedores terceiros, incluindo o Google, usam cookies para exibir anúncios com base em visitas anteriores a este site ou a outros sites. O uso de cookies de publicidade permite ao Google e aos seus parceiros exibir anúncios com base nessas visitas. Você pode desativar a publicidade personalizada nas <a href="https://adssettings.google.com">Configurações de anúncios do Google</a> ou em <a href="https://www.aboutads.info/choices">aboutads.info/choices</a>. Mais detalhes em <a href="https://policies.google.com/technologies/ads">policies.google.com/technologies/ads</a>.</p>
<h2>Outros serviços</h2>
<p>O site é hospedado pela Cloudflare e carrega fontes do Google Fonts. Como qualquer hospedagem, esses serviços processam dados técnicos, como o endereço IP, para entregar as páginas.</p>\n<h2>Sugestões enviadas pelo formulário</h2>\n<p>Quando você usa o quadro de sugestões, a mensagem, o e-mail (se você informar) e, se a opção estiver marcada, a configuração da escala sem os nomes são enviados por e-mail através do serviço FormSubmit. Usamos esses dados só para responder e melhorar a ferramenta.</p>
<h2>Seus direitos (LGPD)</h2>
<p>Você pode pedir informações, correção ou exclusão de dados pessoais a qualquer momento. Como não guardamos dados da sua escala, a maioria dos pedidos se aplica aos serviços acima. Para qualquer dúvida, escreva para <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<p class="hint">Última atualização: dezembro de 2026.</p>
</div></main>'''
page('privacidade', 'Política de privacidade | EscalaCLT', 'Como o EscalaCLT trata os seus dados: a escala fica só no seu navegador. Informações sobre cookies, estatísticas e anúncios.', priv)

# ---------- 404 (Cloudflare Pages serve 404.html com status 404) ----------
nf = """<main class="band"><div class="wrap doc">
<h1>Página não encontrada</h1>
<p>Esse endereço não existe ou mudou de lugar.</p>
<p><a href="/">Abrir o gerador de escala</a> · <a href="/guias">Ver os guias</a></p>
</div></main>"""
page('404', 'Página não encontrada | EscalaCLT', 'Página não encontrada.', nf)
fn404 = os.path.join(OUT, '404.html')
_h = open(fn404, encoding='utf-8').read().replace('<meta name="viewport"', '<meta name="robots" content="noindex">\n<meta name="viewport"', 1)
open(fn404, 'w', encoding='utf-8').write(_h)

# ---------- robots, sitemap, vercel.json ----------
open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n')
exec(open('/tmp/claude-0/guides.py', encoding='utf-8').read())
urls = ['/'] + GUIDE_URLS + ['/nova-lei-jornada-42-horas', '/sobre', '/privacidade']
open(os.path.join(OUT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'  <url><loc>{BASE}{u}</loc></url>\n' for u in urls) + '</urlset>\n')
open(os.path.join(OUT, 'vercel.json'), 'w').write(json.dumps({"cleanUrls": True, "trailingSlash": False}, indent=2) + '\n')
print(sorted(os.listdir(OUT)))
