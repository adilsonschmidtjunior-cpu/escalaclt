# Cara nova (dez/2026): CSS do site inteiro, hero da página inicial, faixa de regras, modelos e gerador em seções.
NEW_CSS = r'''
:root{--fd:"Bricolage Grotesque",Arial,sans-serif;--ft:"Inter",Arial,sans-serif;--co:light-dark(#1E3FD8,#6E8BFF)}
body{background:light-dark(#FBF8F1,#0f1014)}
.strip{background:#FFD23F!important;background-image:none!important;color:#121212!important;border-bottom:2px solid #121212}
.strip::after{display:none!important}
.strip p{color:#121212!important}
.strip h1{color:#121212}
nav.top a{color:#121212!important;opacity:1!important}
nav.top a:not(.brand){font-weight:600}
nav.top a:not(.brand):hover{background:rgba(18,18,18,.08)!important}
nav.top a[href="/#sugestoes"]{background:#121212!important;color:#FFD23F!important}
nav.top .brand{font:800 23px/1 var(--fd);letter-spacing:-.02em;gap:10px}
nav.top .brand .logo{width:28px;height:28px;border-radius:7px;background:#121212;display:inline-grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:2px;padding:5px;box-sizing:border-box}
nav.top .brand .logo i{display:block;width:auto;height:auto;border-radius:1px;background:#fff}
nav.top .brand .logo i.y{background:#FFD23F}
nav.top .brand .logo i.c{background:#FF6B4A}
@media (max-width:640px){nav.top a:not(.brand){background:rgba(18,18,18,.07)!important}nav.top a[href="/#sugestoes"]{background:#121212!important}}
.card{border:2px solid var(--ink)!important;box-shadow:4px 4px 0 var(--ink)!important}
.cta{border-radius:14px;box-shadow:4px 4px 0 #FF6B4A}
.hero{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:40px;align-items:center;margin-top:6px}
@media (max-width:900px){.hero{grid-template-columns:minmax(0,1fr);gap:28px}}
.hero .kick{display:inline-block;margin:0 0 16px!important;font:700 12px/1.3 "JetBrains Mono",monospace!important;letter-spacing:.04em;background:#121212;color:#FFD23F!important;padding:7px 11px;border-radius:6px;max-width:none!important}
.hero h1{font:800 clamp(44px,6.4vw,80px)/.95 var(--fd)!important;letter-spacing:-.045em!important;max-width:11ch}
.hero .lead{font-size:clamp(17px,1.6vw,20px)!important;max-width:30em;line-height:1.45}
.hero-b{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}
.hero-b a{display:inline-flex;align-items:center;min-height:54px;padding:0 24px;border-radius:14px;font-weight:700;font-size:17px;text-decoration:none;border:2px solid #121212}
.hero-b .hb1{background:#121212;color:#fff;box-shadow:4px 4px 0 #FF6B4A}
.hero-b .hb2{background:#fff;color:#121212}
.hero-art{position:relative;padding:14px 8px 30px}
.sheet{background:#fff;color:#121212;border:2px solid #121212;border-radius:6px;padding:20px 18px 16px;transform:rotate(-1.4deg);box-shadow:10px 12px 0 rgba(18,18,18,.12);position:relative}
.sheet::before,.sheet::after{content:"";position:absolute;top:-14px;width:84px;height:26px;background:rgba(255,255,255,.7);border:1px solid rgba(18,18,18,.15)}
.sheet::before{left:36px;transform:rotate(-6deg)}
.sheet::after{right:44px;transform:rotate(5deg)}
.sh-h{display:flex;justify-content:space-between;gap:10px;font:700 13px "JetBrains Mono",monospace;letter-spacing:.05em}
.sh-h small{font-weight:500;color:#5C5C5C;letter-spacing:0}
.sh-g{display:grid;grid-template-columns:58px repeat(14,minmax(0,1fr));gap:3px;margin-top:10px;align-items:center}
.sh-g span{font:600 10px "JetBrains Mono",monospace;text-align:center;color:#5C5C5C}
.sh-g span.d{color:#121212;font-weight:800}
.sh-g b{font:600 12px var(--ft);text-align:left}
.sh-g i{display:grid;place-items:center;height:22px;border-radius:4px;font:700 9px "JetBrains Mono",monospace;font-style:normal}
.sh-g i.a{background:#1E3FD8;color:#fff}.sh-g i.f{background:#121212;color:#fff}.sh-g i.o{background:#FFE3DB;color:#C2341B}
.sh-l{display:flex;flex-wrap:wrap;gap:12px;margin-top:12px;font-size:12px;color:#3A3A3A}
.sh-l s{display:inline-block;width:11px;height:11px;border-radius:3px;margin-right:5px;vertical-align:-1px}
.stamp{position:absolute;right:0;bottom:4px;transform:rotate(-8deg);border:3px solid #0E7C3A;color:#0E7C3A;border-radius:10px;padding:7px 12px;background:rgba(255,255,255,.95);font:700 11px/1.35 "JetBrains Mono",monospace;text-align:center}
.stamp b{display:block;font-size:16px;letter-spacing:.05em}
@media (max-width:520px){.sh-g{grid-template-columns:44px repeat(14,minmax(0,1fr));gap:2px}.sh-g i{height:18px;font-size:0}.stamp{right:4px;bottom:0}.hero h1{max-width:none}}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:2px;background:var(--ink);border:2px solid var(--ink);border-radius:18px;overflow:hidden;margin:0 0 22px}
.stats>div{background:var(--card);padding:20px 22px}
.stats b{display:block;font:800 44px/1 var(--fd);letter-spacing:-.04em}
.stats span{display:block;margin-top:6px;font-size:15px;color:var(--sub)}
.stats a{background:#FFD23F;color:#121212;padding:20px 22px;font-weight:700;font-size:17px;text-decoration:none;display:flex;align-items:flex-end}
.mods{margin:34px 0 0;background:#121212;color:#FBF8F1;border-radius:22px;padding:30px max(4vw,22px)}
.mods h2{margin:0;color:#FBF8F1;font:800 clamp(28px,3.4vw,40px)/1.05 var(--fd);letter-spacing:-.03em}
.mods p{color:#C9C4B8;margin:8px 0 18px}
.mods .ch{display:flex;flex-wrap:wrap;gap:10px}
.mods .ch a{padding:10px 16px;border-radius:999px;border:1.5px solid #FBF8F1;color:#FBF8F1;text-decoration:none;font-weight:600;font-size:15px}
.mods .ch a:hover{background:#FBF8F1;color:#121212}
.mods .all{display:inline-flex;margin-top:22px;min-height:48px;align-items:center;padding:0 22px;border-radius:12px;background:#FFD23F;color:#121212;font-weight:700;text-decoration:none}
.acc-top{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:0 0 14px;font-size:14px}
.acc-top b{margin-right:4px;color:var(--sub)}
.acc-top a{display:inline-flex;align-items:center;min-height:40px;padding:0 14px;border-radius:999px;border:2px solid var(--ink);color:var(--ink);text-decoration:none;font-weight:600;background:var(--card)}
.acc-top a:hover{background:#FFD23F;color:#121212}
#accbar{display:flex;align-items:center;gap:12px;padding:14px 18px;border-radius:14px;border:2px solid #121212;margin:0 0 16px;font-size:16px;line-height:1.4}
#accbar:empty{display:none}
#accbar.warn{background:#FFD23F;color:#121212}
#accbar.ok{background:#DDF3E6;color:#0b4d27}
.ctrl.acc{grid-template-columns:minmax(0,1fr)!important;gap:12px!important}
.ctrl.acc .third{grid-template-columns:minmax(0,1fr)!important;gap:12px!important}
.ctrl.acc .card{padding:0!important}
.ctrl.acc .card>h3{display:none}
.acch-row{display:flex;align-items:center;gap:6px;padding:2px 12px 2px 2px}
.acch{flex:1;min-width:0;display:flex;align-items:center;gap:14px;padding:14px 12px 14px 16px;background:none;border:0;text-align:left;font:inherit;color:inherit;cursor:pointer;min-height:60px}
.acch .ai{flex:none;width:26px;height:26px;border-radius:50%;display:grid;place-items:center;font:800 14px/1 var(--ft)}
.st-ok .acch .ai{background:#DDF3E6;color:#137A43}
.st-warn .acch .ai{background:#F59E0B;color:#fff}
.st-def .acch .ai{background:var(--zone);color:var(--sub)}
.acch .at{flex:1;min-width:0}
.acch .at b{display:block;font:700 19px/1.2 var(--fd)}
.acch .at span{display:block;font-size:14px;color:var(--sub);margin-top:3px}
.st-warn .acch .at span{color:light-dark(#8a4600,#ffb45e)}
.acch .tag{font-size:13px;font-weight:700;white-space:nowrap}
.st-ok .acch .tag{color:#137A43}
.st-warn .acch .tag{color:#B45309}
.st-def .acch .tag{color:var(--sub)}
.acch .chev{flex:none;transition:transform .15s}
.card.open .acch .chev{transform:rotate(180deg)}
.accb{padding:4px 22px 22px}
.ctrl.acc .card:not(.open) .accb{display:none}
.ctrl.acc .card.st-warn{box-shadow:4px 4px 0 #F59E0B!important}
@media (prefers-reduced-motion:reduce){.acch .chev{transition:none}}
@media print{.strip,.acc-top,#accbar,.ctrl,.stats,.fb,.mods,.faq,footer.site,#ck,#toGrid,.bar .sp,.two,#modelo-aviso,main h2:not(.sec),main .hint,.guias-home{display:none!important}body{background:#fff!important}.scroll{overflow:visible!important;max-height:none!important}@page{size:landscape;margin:8mm}}
'''

LOGO = '<span class="logo" aria-hidden="true"><i class="y"></i><i></i><i></i><i></i><i class="c"></i><i></i><i></i><i></i><i class="y"></i></span>'

def sheet_html():
    pat = ['aaoaaoaaoaaaoa', 'fffofofffoffof', 'oaaaoaaaaoaaao', 'foffofffoffoff', 'aaooffffoaaaoa']
    names = ['Ana', 'Bruno', 'Carla', 'Diego', 'Elisa']
    days = 'STQQSSDSTQQSSD'
    lab = {'a': 'A', 'f': 'F', 'o': '–'}
    g = '<span></span>' + ''.join(f'<span{" class=d" if d == "D" else ""}>{d}</span>' for d in days)
    for n, p in zip(names, pat):
        g += f'<b>{n}</b>' + ''.join(f'<i class="{k}">{lab[k]}</i>' for k in p)
    return ('<div class="hero-art" aria-hidden="true"><div class="sheet"><div class="sh-h"><span>ESCALA · JANEIRO 2027</span><small>Loja Centro</small></div>'
            f'<div class="sh-g">{g}</div>'
            '<div class="sh-l"><span><s style="background:#1E3FD8"></s>Abre</span><span><s style="background:#121212"></s>Fecha</span><span><s style="background:#FFE3DB;outline:1px solid #FF6B4A"></s>Folga</span></div></div>'
            '<div class="stamp"><b>✔ DENTRO DA LEI</b>42h · 2 folgas · 11h descanso</div></div>')

def hero_html(nav_html):
    ga = "window.gtag&&gtag('event','escolha_publico',{publico:'%s'})"
    return ('<header class="band strip"><div class="wrap">' + nav_html +
            '<div class="hero"><div class="hero-t">'
            '<p class="kick">LEI NOVA · 42H · 2 FOLGAS · DESDE 16/12/2026</p>'
            '<h1>Gerador de escala de trabalho</h1>'
            '<p class="lead">A escala de folgas do mês pronta em minutos, já dentro da lei: turnos, rodízio de domingos e feriados. Grátis e sem cadastro.</p>'
            '<div class="hero-b">'
            f'<a class="hb1" href="#gerador" onclick="{ga % "gestor"}">Montar a escala da equipe</a>'
            f'<a class="hb2" href="/minha-escala-esta-certa" onclick="{ga % "funcionario"}">Minha escala está certa?</a>'
            '</div></div>' + sheet_html() + '</div></div></header>')

STATS = ('<div class="stats"><div><b>42h</b><span>por semana, no máximo (40h em dez/2027)</span></div>'
         '<div><b>2</b><span>folgas por semana. A 6x1 acabou.</span></div>'
         '<div><b>11h</b><span>de descanso entre um dia e outro</span></div>'
         '<a href="/minha-escala-esta-certa">Ver todas as regras e conferir a sua escala →</a></div>')

MODS = [('escala-5x2', 'Escala 5x2'), ('escala-6x2', 'Escala 6x2'), ('escala-12x36', 'Escala 12x36'), ('escala-4x2', 'Escala 4x2'),
        ('escala-revezamento-3-turnos', 'Revezamento em 3 turnos'), ('calculo-escala-5x2', 'Cálculo da 5x2 (8h24)'),
        ('escala-mensal-para-imprimir', 'Escala mensal para imprimir'), ('como-fazer-escala-de-trabalho', 'Como fazer a escala'),
        ('folga-domingo-comercio', 'Folga no domingo'), ('escala-meio-periodo', 'Meio período')]
MODS_HTML = ('<section class="mods"><h2>Modelos de escala</h2><p>Como funciona cada uma e se ainda vale com a lei nova.</p><div class="ch">' +
             ''.join(f'<a href="/{u}">{t}</a>' for u, t in MODS) + '</div><a class="all" href="/guias">Todos os guias</a></section>')

ACC_TOP = ('<div class="acc-top"><b>Começar de um modelo:</b>'
           '<a href="/?modelo=domingo#gerador">Loja de shopping</a>'
           '<a href="/?modelo=loja-pequena#gerador">Loja pequena</a>'
           '<a href="/?modelo=rua#gerador">Loja de rua (sábado até 13h)</a><a href="/?modelo=5x2#gerador">Comércio 9h–21h</a>'
           '<a href="/?modelo=meio-periodo#gerador">Com meio período</a>'
           '<a href="/?modelo=12x36#gerador">Plantão 12x36</a></div>'
           '<div id="accbar" role="status"></div>\n')

ACC_JS = r'''
const ACC={open:{staff:1,hours:1},S:null},ACCS={};
function accInit(){const c=document.querySelector(".ctrl");if(!c||c.classList.contains("acc"))return;c.classList.add("acc");
const keys=["staff","hours","shifts","rules"],T={staff:"Equipe",hours:"Horário da loja e feriados",shifts:"Turnos",rules:"Regras do mês"};
[...c.querySelectorAll(".card")].forEach((card,i)=>{const k=keys[i];if(!k)return;card.dataset.acc=k;const h=card.querySelector("h3");const body=document.createElement("div");body.className="accb";while(h.nextSibling)body.appendChild(h.nextSibling);
const row=document.createElement("div");row.className="acch-row";row.innerHTML=`<button type="button" class="acch" aria-expanded="false"><span class="ai" aria-hidden="true"></span><span class="at"><b>${T[k]}</b><span></span></span><span class="tag"></span><svg class="chev" width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M4 7l5 5 5-5" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round"/></svg></button>`;
const q=h.querySelector(".q");if(q)row.appendChild(q);card.appendChild(row);card.appendChild(body);
row.querySelector(".acch").addEventListener("click",()=>{ACC.open[k]=!ACC.open[k];accPaint()})})}
function accUpd(alerts){accInit();const S={};
const n=st.staff.length,noName=st.staff.filter(p=>!String(p[0]||"").trim()).length;
S.staff=n===0?["warn","Adicione as pessoas da equipe"]:(noName?["warn",`${noName} pessoa${noName>1?"s":""} sem nome`]:["ok",`${n} pessoa${n>1?"s":""}`]);
const miss=[];[1,2,3,4,5,6,0].forEach(d=>{const h=st.hours[d];if(!h[2]&&(!h[0]||!h[1]))miss.push(DOWN[d])});
const grp=[];let cur=null;[1,2,3,4,5,6,0].forEach(d=>{const h=st.hours[d],t=h[2]?"fechada":`${h[0]}–${h[1]}`;if(cur&&cur.t===t)cur.e=d;else{cur={s:d,e:d,t};grp.push(cur)}});
const hs=grp.map(g=>`${DOWN[g.s]}${g.e!==g.s?"–"+DOWN[g.e]:""} ${g.t}`).join(" · "),fe=Object.keys(st.esp||{}).length;
S.hours=miss.length?["warn",`Falta a hora de abrir ou fechar: ${miss.join(", ")}`]:["ok",hs+(fe?` · ${fe} dia${fe>1?"s":""} especia${fe>1?"is":"l"} no mês`:"")];
const low=alerts.some(a=>/abaixo do mínimo|não fecha/i.test(a));
const un=window._unusedSh||[];S.shifts=[(low||un.length)?"warn":"ok",(low?"Falta gente para cobrir os turnos · ":"")+(un.length?`Turno sem ninguém: ${un.join(", ")} · `:"")+st.shifts.map(s=>`${s[0]||"Turno"} ${s[2]||""}`).join(" · ")];
const iv=toM(st.int)||60,isDef=st.tipo==="5x2"&&st.dom==="3"&&st.jnt==="0"&&iv===60&&(st.acc||"0")==="0";
const TN={"5x2":"5x2","6x1":"6x1","12x36":"12x36"},DN={"3":"folga em 1 domingo a cada 3 semanas","2":"domingo quinzenal","0":"sem regra de domingo"};
const rs=`${TN[st.tipo]||st.tipo} · ${DN[st.dom]||""} · intervalo ${st.int||"1:00"}`+(st.acc==="1"?" · folgas na média do mês (acordo coletivo)":"");
S.rules=(iv>120||st.tipo==="6x1")?["warn",(iv>120?"Intervalo acima de 2h só com acordo escrito · ":"")+(st.tipo==="6x1"?"A 6x1 não vale mais desde 16/12/2026 · ":"")+rs]:[isDef?"def":"ok",(isDef?"Padrão: ":"")+rs];
for(const k in S){if(S[k][0]==="warn"&&ACCS[k]!=="warn")ACC.open[k]=1;ACCS[k]=S[k][0]}
ACC.S=S;accPaint();if(typeof swapPaint==="function")swapPaint()}
function accPaint(){const S=ACC.S;if(!S)return;const TAG={ok:"ok",warn:"confira",def:"padrão"},IC={ok:"✓",warn:"!",def:"•"};
document.querySelectorAll(".ctrl.acc .card").forEach(card=>{const k=card.dataset.acc,s=S[k];if(!s)return;card.classList.remove("st-ok","st-warn","st-def");card.classList.add("st-"+s[0]);card.classList.toggle("open",!!ACC.open[k]);const b=card.querySelector(".acch");b.setAttribute("aria-expanded",ACC.open[k]?"true":"false");b.querySelector(".ai").textContent=IC[s[0]];b.querySelector(".at span").textContent=s[1];b.querySelector(".tag").textContent=TAG[s[0]]});
const w=Object.keys(S).filter(k=>S[k][0]==="warn"),bar=$("accbar");
if(bar){bar.className=w.length?"warn":"ok";bar.textContent=w.length?`Falta${w.length>1?"m":""} ${w.length} coisa${w.length>1?"s":""}: ${w.map(k=>S[k][1].split(" · ")[0].replace(/^Falta /,"").replace(/^./,c=>c.toLowerCase())).join("; ")}.`:"Tudo certo: a escala abaixo já está montada. Abra uma seção só se quiser mudar algo."}}
'''

EVENTS_JS = """<script>(function(){function ev(n,p){try{window.gtag&&gtag('event',n,p||{})}catch(e){}}var ed=0,c=document.querySelector('.ctrl');
function f(){if(!ed){ed=1;ev('gerador_editou')}}if(c){c.addEventListener('input',f,true);c.addEventListener('change',f,true)}
var cp=document.getElementById('copy');if(cp)cp.addEventListener('click',function(){ev('escala_copiada')});
window.addEventListener('beforeprint',function(){ev('escala_impressa')});
document.querySelectorAll('.acc-top a').forEach(function(a){a.addEventListener('click',function(){ev('modelo_escolhido',{modelo:a.textContent})})});})();</script>"""

SWAP_CSS = r'''
#grid td.c{cursor:pointer}
#grid td.sel{outline:3px solid #FF6B4A!important;outline-offset:-3px;position:relative;z-index:1}
#grid td.cand{box-shadow:inset 0 0 0 2px rgba(30,63,216,.55)}
#swapbar{position:sticky;bottom:calc(12px + env(safe-area-inset-bottom,0px));z-index:30;margin:10px 0;background:#121212;color:#fff;border-radius:14px;padding:12px 14px;display:flex;flex-wrap:wrap;gap:8px;align-items:center;font-size:15px;line-height:1.4;box-shadow:0 12px 30px -10px rgba(0,0,0,.5)}
#swapbar[hidden]{display:none!important}
#swapbar span{flex:1 1 260px}
#swapbar button{min-height:40px;padding:0 14px;border-radius:10px;border:0;background:#FFD23F;color:#121212;font:700 14px var(--ft);cursor:pointer}
#swapbar button[data-sw="x"],#swapbar button[data-sw="auto"]{background:transparent;color:#fff;border:1px solid rgba(255,255,255,.45)}
@media print{#swapbar{display:none!important}}
'''

SWAP_JS = r'''
let SEL=null,DRAG=null,LASTSW=null;
const swKey=(i,d)=>{const L=window._last;return L.people[i].n+"|"+st.mes+"|"+L.days[d].n};
const swEnc=(i,d)=>{const L=window._last,v=L.g[i][d];return v==="T"?"T:"+L.sf[i][d]:v};
function swapMsg(t){const b=$("swapbar");if(!b)return;b.hidden=!t;b.innerHTML=t||""}
function swapPaint(){document.querySelectorAll("#grid td.sel,#grid td.cand").forEach(x=>x.classList.remove("sel","cand"));if(!SEL)return;
document.querySelectorAll(`#grid td.c[data-i="${SEL.i}"],#grid td.c[data-d="${SEL.d}"]`).forEach(x=>x.classList.add("cand"));
const c=document.querySelector(`#grid td[data-i="${SEL.i}"][data-d="${SEL.d}"]`);if(c){c.classList.remove("cand");c.classList.add("sel")}}
function swapMenu(){const L=window._last;if(!L||!SEL)return;const p=L.people[SEL.i],x=L.days[SEL.d];
const sh=L.S.map((s,k)=>x.sh[k]?`<button type="button" data-sw="T:${k}">${esc(s.n)}</button>`:"").join("");
swapMsg(`<span><b>${esc(p.n)}, dia ${x.n}.</b> Toque em outro dia desta pessoa ou em outra pessoa no dia ${x.n} para trocar, ou escolha:</span>${sh}<button type="button" data-sw="F">Folga</button><button type="button" data-sw="V">Férias</button><button type="button" data-sw="auto">Automático</button><button type="button" data-sw="x">Cancelar</button>`)}
function swapDo(a,b){const L=window._last;if(!L)return;
if(a.i===b.i&&a.d===b.d){SEL=null;swapPaint();swapMsg("");return}
if(a.i!==b.i&&a.d!==b.d){SEL=b;swapPaint();swapMenu();return}
const ea=swEnc(a.i,a.d),eb=swEnc(b.i,b.d);
if(ea===eb){SEL=null;swapPaint();swapMsg(`<span>Os dois já estão iguais nesse dia.</span><button type="button" data-sw="x">OK</button>`);return}
const ka=swKey(a.i,a.d),kb=swKey(b.i,b.d);LASTSW={ka,kb,pa:ov[ka],pb:ov[kb]};
ov[ka]=eb;ov[kb]=ea;
const P=L.people,D=L.days,txt=a.d===b.d?`${esc(P[a.i].n)} e ${esc(P[b.i].n)} trocaram o dia ${D[a.d].n}.`:`${esc(P[a.i].n)}: dias ${D[a.d].n} e ${D[b.d].n} trocados.`;
SEL=null;render();
swapMsg(`<span>${txt} As regras foram conferidas de novo: veja os alertas.</span><button type="button" data-sw="undo">Desfazer</button><button type="button" data-sw="x">OK</button>`)}
function swapClick(i,d){if(!window._last)return;if(!SEL){SEL={i,d};swapPaint();swapMenu();return}swapDo(SEL,{i,d})}
document.addEventListener("click",e=>{const b=e.target.closest&&e.target.closest("#swapbar [data-sw]");if(!b)return;const v=b.dataset.sw;
if(v==="x"){SEL=null;swapPaint();swapMsg("");return}
if(v==="undo"){if(LASTSW){const r=(k,p)=>{if(p===undefined)delete ov[k];else ov[k]=p};r(LASTSW.ka,LASTSW.pa);r(LASTSW.kb,LASTSW.pb);LASTSW=null;render()}swapMsg("");return}
if(!SEL)return;const k=swKey(SEL.i,SEL.d);if(v==="auto")delete ov[k];else ov[k]=v;SEL=null;render();swapMsg("")});
document.addEventListener("dragstart",e=>{const td=e.target.closest&&e.target.closest("#grid td.c");if(!td)return;DRAG={i:+td.dataset.i,d:+td.dataset.d};SEL=DRAG;swapPaint();try{e.dataTransfer.setData("text/plain","");e.dataTransfer.effectAllowed="move"}catch(x){}});
document.addEventListener("dragover",e=>{if(!DRAG)return;const td=e.target.closest&&e.target.closest("#grid td.c");if(!td)return;if(+td.dataset.i===DRAG.i||+td.dataset.d===DRAG.d)e.preventDefault()});
document.addEventListener("drop",e=>{if(!DRAG)return;const td=e.target.closest&&e.target.closest("#grid td.c");if(!td)return;e.preventDefault();const a=DRAG;DRAG=null;swapDo(a,{i:+td.dataset.i,d:+td.dataset.d})});
document.addEventListener("dragend",()=>{if(DRAG){DRAG=null;SEL=null;swapPaint()}});
'''
