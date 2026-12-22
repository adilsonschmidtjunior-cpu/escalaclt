import threading,http.server,os,itertools
from playwright.sync_api import sync_playwright
os.chdir('/tmp/claude-0/site')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8813),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.goto('http://127.0.0.1:8813/');bad=0;tot=0;infos=0
    for n,(o,c),sun,mes,dd in itertools.product([3,4,5],[(10,22),(9,21)],[["10:00","16:00",0],["14:00","20:00",0],["10:00","22:00",1]],["2027-01","2027-02","2027-03"],["4","3","5"]):
        staff=[["JUNIOR",0]]+[[x,-1] for x in ["Bruno","Carla","Diego"][:n-1]]+[["CATARINA",-1,"20",dd],["ANA",-1,"20",dd]]
        st={"mes":mes,"tipo":"5x2","dom":"3","jnt":"0","int":"1:00","acc":"0","fer":True,"esp":{},"comp":"1","staff":staff,"hours":[sun]+[[f"{o:02d}:00",f"{c:02d}:00",0]]*6,"shifts":[["Abertura","a","8:00","1",""],["Fechamento","f","8:00","1",""]]}
        pg.evaluate("s=>{localStorage.clear();localStorage.setItem('escala-folgas-v4',JSON.stringify({st:s,ov:{}}))}",st);pg.reload();pg.wait_for_function("window._last")
        L=pg.evaluate("JSON.parse(JSON.stringify(window._last))")
        inf=pg.inner_text('#alerts');infos+=('Mais dias seguidos' in inf)
        for i,pp in enumerate(L['people']):
            r=L['pre'][i];m=0
            for v in L['g'][i]: r=r+1 if v=='T' else 0;m=max(m,r)
            lim=min(5,pp['dd']);tot+=1
            if m>lim: bad+=1
    print('pessoas acima do normal:',bad,'de',tot,'| telas com aviso:',infos);b.close()
