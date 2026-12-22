import threading,http.server,os
from playwright.sync_api import sync_playwright
os.chdir('/tmp/claude-0/site')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
    def translate_path(self,p):
        r=super().translate_path(p.split('?')[0])
        return r+'.html' if not os.path.exists(r) and os.path.exists(r+'.html') else r
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8792),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
# cada caso: 7 dias (seg..dom): None=folga ou (entrada,saida,intervalo); dom; esperado
W=lambda e,s,v="1:00":(e,s,v)
cases=[
 ("5x 9-18 1h, sab/dom folga",[W("09:00","18:00")]*5+[None,None],"","ok"),
 ("5x 8h24 (9-18:24)",[W("09:00","18:24")]*5+[None,None],"","ok"),
 ("6 dias 7h",[W("09:00","17:00")]*6+[None],"","bad"),
 ("5x 9h trabalho",[W("08:00","18:00")]*5+[None,None],"","bad"),
 ("intervalo 30min 8h",[W("09:00","17:30","0:30")]*5+[None,None],"","bad"),
 ("intervalo 3h 5h trab",[W("09:00","17:00","3:00")]*5+[None,None],"","bad"),
 ("descanso 9h",[W("14:00","23:00"),W("08:00","17:00"),W("09:00","18:00"),W("09:00","18:00"),W("09:00","18:00"),None,None],"","bad"),
 ("44h semana",[W("08:00","17:48")]*5+[None,None],"","bad"),
 ("domingo nunca",[None]+[W("09:00","18:00")]*4+[None,W("09:00","18:00")],"9","bad"),
 ("6h sem pausa",[W("09:00","15:00","0:00")]*5+[None,None],"","ok"),
 ("6h01 sem intervalo",[W("09:00","15:30","0:00")]*5+[None,None],"","bad"),
 ("5h sem pausa",[W("09:00","14:00","0:00")]*5+[None,None],"","bad"),
]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://127.0.0.1:8792/minha-escala-esta-certa');pg.wait_for_timeout(600)
    for name,days,dom,exp in cases:
        for i,d in enumerate(days):
            f=pg.locator(f'[data-i="{i}"][data-k="f"]')
            if d is None:
                if not f.is_checked(): f.check()
            else:
                if f.is_checked(): f.uncheck()
                pg.fill(f'[data-i="{i}"][data-k="e"]',d[0]);pg.fill(f'[data-i="{i}"][data-k="s"]',d[1]);pg.fill(f'[data-i="{i}"][data-k="v"]',d[2])
        pg.select_option('#vdom',dom);pg.wait_for_timeout(200)
        cls=pg.get_attribute('#vsum','class');got='bad' if 'bad' in cls else ('ok' if 'ok' in cls else 'av')
        flag='OK ' if got==exp else 'ERRO'
        print(flag,name,'| esperado',exp,'| site',got,'|',pg.inner_text('#vres').split('\n')[0][:150])
    print(errs);b.close()
