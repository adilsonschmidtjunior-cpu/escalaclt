import threading,http.server,os,json,random,sys
sys.path.insert(0,'/tmp/claude-0/fz');from check import violations
from playwright.sync_api import sync_playwright
os.chdir('/tmp/claude-0/site')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8811),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
R=random.Random(int(sys.argv[2]) if len(sys.argv)>2 else 1)
NM=["Ana","Bruno","Carla","Diego","Elisa","Fábio","Gabi","Hugo","Íris","João","Kátia","Léo","Mia","Nina"]
def hm(m): return f"{m//60:02d}:{m%60:02d}"
def cfg():
    ns=R.randint(1,4);shifts=[]
    kinds=['a','f','x','x']
    for k in range(ns):
        a=['a','f'][k] if k<2 else 'x'
        shifts.append([f"T{k}",a,R.choice(["8:00","8:00","8:00","7:00","6:00","4:00","8:24","9:00"]),str(R.choice([0,1,1,1,2,2])),R.choice(["11:00","12:00","14:00"])])
    n=R.randint(max(3,ns*3),14);staff=[]
    for i in range(n):
        t=R.choice([-1,-1]+list(range(ns)))
        if R.random()<0.15: staff.append([NM[i],t,str(R.choice([20,24,30])),str(R.choice(["",4,5,6]))])
        else: staff.append([NM[i],t])
    hours=[]
    for dow in range(7):
        o=R.choice([7,8,9,10])*60;c=R.choice([18,19,20,21,22])*60
        if dow==6 and R.random()<0.3: c=13*60
        cl=1 if (dow==0 and R.random()<0.25) else 0
        if dow==0 and not cl and R.random()<0.5: o,c=14*60,20*60
        hours.append([hm(o),hm(c),cl])
    mes=R.choice(["2026-12","2027-01","2027-02","2027-03","2027-04","2027-05","2027-06","2027-09","2027-10","2027-11","2027-12"])
    tipo=R.choice(["5x2"]*12+["6x1","12x36"])
    return {"mes":mes,"tipo":tipo,"dom":R.choice(["3","3","2","0"]),"jnt":R.choice(["0","1"]),"int":R.choice(["1:00"]*6+["1:30","2:00","0:30"]),"acc":R.choice(["0","0","0","1"]),"fer":R.random()<0.3,"esp":{},"comp":R.choice(["1","1","0"]),"staff":staff,"hours":hours,"shifts":shifts}
M=int(sys.argv[1]);bad=0;falsepos=0;stats={'ok':0,'alert':0}
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://127.0.0.1:8811/')
    for t in range(M):
        st=cfg()
        pg.evaluate("s=>{localStorage.clear();localStorage.setItem('escala-folgas-v4',JSON.stringify({st:s,ov:{}}))}",st);pg.reload();pg.wait_for_timeout(150)
        L=pg.evaluate("window._last&&JSON.parse(JSON.stringify(window._last))")
        if not L: print('NO _last',json.dumps(st));continue
        al=[e.inner_text() for e in pg.locator('#alerts li.r').all()]
        st2=dict(st);st2['_acc_int']=False
        v=violations(L,st2)
        if L['ok'] and st['tipo']=='5x2':
            for i,pp in enumerate(L['people']):
                r=L['pre'][i];mm=0
                for vv in L['g'][i]:
                    r=r+1 if vv=='T' else 0;mm=max(mm,r)
                stats['run6']=stats.get('run6',0)+(mm>=6);stats['pess']=stats.get('pess',0)+1
        if L['ok']: stats['ok']+=1
        else: stats['alert']+=1
        if (not L['ok']) and not v:
            falsepos+=1
            if falsepos<=6: print('ALARME SEM VIOLAÇÃO', al[:3], '\n  cfg=',json.dumps(st,ensure_ascii=False))
        if L['ok'] and v:
            bad+=1
            if bad<=12: print('FALHA', v[:4], '\n  cfg=',json.dumps(st,ensure_ascii=False))
    print('total',M,stats,'falhas(site diz ok mas viola):',bad,'alarmes sem violação:',falsepos,'erros js:',errs[:3])
    b.close()
