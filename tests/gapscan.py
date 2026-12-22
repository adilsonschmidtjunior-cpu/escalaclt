import threading,http.server,os,itertools,sys,json
from ortools.sat.python import cp_model
from playwright.sync_api import sync_playwright
os.chdir('/tmp/claude-0/site')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
port=int(sys.argv[1]);MODE=sys.argv[4] if len(sys.argv)>4 else 'mes';srv=http.server.ThreadingHTTPServer(('127.0.0.1',port),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
def feasible(L,st):
    D=L['days'];N=len(D);P=len(L['people']);S=L['S']
    need=[]
    for x in D:
        if x['closed']: need.append(0);continue
        seen={};
        for k,s in enumerate(S):
            z=x['sh'][k]
            if not z: continue
            key=(z['s'],z['e']);seen[key]=max(seen.get(key,0),s['min'])
        need.append(sum(seen.values()))
    m=cp_model.CpModel();w=[[m.NewBoolVar('') for d in range(N)] for i in range(P)]
    for d in range(N):
        if D[d]['closed']:
            for i in range(P): m.Add(w[i][d]==0)
        m.Add(sum(w[i][d] for i in range(P))>=need[d])
    for i in range(P):
        pre=L['pre'][i];ps=L['preSun'][i]
        for s0 in range(-pre,N-6):
            ds=[d for d in range(s0,s0+7) if d>=0];m.Add(sum(w[i][d] for d in ds)<=len(ds)-1)
        for s0 in range(N):
            if D[s0]['dow']==0 and s0+6<N: m.Add(sum(w[i][d] for d in range(s0,s0+7))<=5)
        domN=int(st['dom'])
        if domN:
            suns=[d for d in range(N) if D[d]['dow']==0 and not D[d]['closed']]
            seq=[None]*ps+suns
            for k in range(len(seq)-domN+1):
                ds=[d for d in seq[k:k+domN] if d is not None]
                m.Add(sum(w[i][d] for d in ds)<=len(ds)-1)
        fo=[d for d in range(N) if D[d]['fo']]
        req=-(-2*sum(1 for x in D if not x['esp'])//7)
        m.Add(sum(1-w[i][d] for d in range(N) if not D[d]['fo'] and not D[d]['esp'])>=req+sum(w[i][d] for d in fo))
        if MODE=='7d':
            for h in fo:
                ds=[d for d in range(h+1,h+8) if d<N]
                if len(ds)==7: m.Add(sum(1-w[i][d] for d in ds)>=2+w[i][h])
    sv=cp_model.CpSolver();sv.parameters.max_time_in_seconds=10
    r=sv.Solve(m);return sv.StatusName(r)
hrs_opts=[]
for o,c in [(8,20),(9,19),(9,21),(10,22),(10,20),(8,18),(9,18)]:
    for sun in [None,(10,16),(14,20),(9,13),(10,18)]:
        for sat in [None,(9,13),(9,17)]:
            hrs_opts.append((o,c,sun,sat))
part=int(sys.argv[2]);tot=int(sys.argv[3])
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.goto(f'http://127.0.0.1:{port}/')
    n=0;fails=0
    for idx,(o,c,sun,sat) in enumerate(hrs_opts):
        if idx%tot!=part: continue
        hm=lambda h:f"{h:02d}:00"
        wk=[hm(o),hm(c),0];hours=[[hm(sun[0]),hm(sun[1]),0] if sun else [hm(o),hm(c),1]]+[wk]*5+[[hm(sat[0]),hm(sat[1]),0] if sat else wk]
        for mes in ["2027-01","2027-02","2027-04"]:
            st={"mes":mes,"tipo":"5x2","dom":"3","jnt":"0","int":"1:00","acc":"0","fer":False,"esp":{},"comp":"1","staff":[["Ana",-1],["Bruno",-1],["Carla",-1],["Diego",-1]],"hours":hours,"shifts":[["Abertura","a","8:00","1",""],["Fechamento","f","8:00","1",""],["Intermediário","x","8:00","1","10:00"]]}
            pg.evaluate("s=>{localStorage.clear();localStorage.setItem('escala-folgas-v4',JSON.stringify({st:s,ov:{}}))}",st);pg.reload();pg.wait_for_timeout(100)
            pg.wait_for_function("window._last")
            L=pg.evaluate("JSON.parse(JSON.stringify(window._last))");n+=1
            if not L['ok']:
                al=[e.inner_text() for e in pg.locator('#alerts li.r').all()]
                if any('abaixo do mínimo' in a for a in al):
                    f=feasible(L,st)
                    if f in('OPTIMAL','FEASIBLE'):
                        fails+=1;print('GERADOR FALHOU (existe solução):',mes,o,c,sun,sat,al[:2])
    print('part',part,'casos',n,'falhas',fails)
    b.close()
