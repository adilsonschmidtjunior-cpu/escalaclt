# Verificador independente: só as regras da lei, sem reaproveitar a lógica do gerador.
from datetime import date
EC=(date(2026,12,16)-date(1970,1,1)).days;EC40=(date(2027,12,16)-date(1970,1,1)).days
def violations(L, st):
    P,D,g,sf,S,SHT=L['people'],L['days'],L['g'],L['sf'],L['S'],L['SHT']
    N=len(D);v=[];tipo=st['tipo'];acc=st.get('acc','0')=='1';domN=int(st['dom'])
    is12=tipo=='12x36'
    def rest(i,d): return g[i][d]!='T'
    for i,p in enumerate(P):
        nm=p['n']
        if not is12:
            run=L['pre'][i]
            for d in range(N):
                run=run+1 if g[i][d]=='T' else 0
                if run>6: v.append(f'{nm}: {run} dias seguidos (dia {d+1})');break
            # semanas completas (domingo a sábado) dentro do mês
            d=0
            while d<N:
                if D[d]['dow']==0 and d+6<N:
                    ds=range(d,d+7)
                    if not any(g[i][e]=='V' for e in ds):
                        rf=sum(1 for e in ds if rest(i,e) and not D[e]['fo'] and not D[e]['esp'])
                        if rf<(1 if (acc or D[d]['ep']<EC) else 2): v.append(f'{nm}: {rf} folga(s) na semana do dia {d+1}')
                        mins=sum(SHT[i][e]['w'] for e in ds if g[i][e]=='T' and SHT[i][e])
                        ep0=D[d]['ep'];lim=(p['h']*60) if p['h'] else (44 if ep0+6<EC else (40 if ep0>=EC40 else 42))*60
                        if ep0<EC<=ep0+6 or ep0<EC40<=ep0+6: lim=max(lim,0) if p['h'] else 44*60 if ep0<EC else 42*60
                        if mins>lim+0.5: v.append(f'{nm}: {mins/60:.2f}h na semana do dia {d+1} (limite {lim/60:.0f}h)')
                    d+=7
                else: d+=1
            prev=None
            for d in range(N):
                z=SHT[i][d] if g[i][d]=='T' else None
                if z:
                    dl=504 if (EC<=D[d]['ep']<EC40 and tipo=='5x2' and not p['h']) else 480
                    if z['w']>dl: v.append(f'{nm}: {z["w"]/60:.2f}h no dia {d+1}')
                    br=(z['e']-z['s'])-z['w']
                    if z['w']>360 and br<60 and not st.get('_acc_int'): v.append(f'{nm}: intervalo {br}min com {z["w"]/60:.1f}h no dia {d+1}')
                    if 240<z['w']<=360 and br<15: v.append(f'{nm}: sem pausa de 15min no dia {d+1}')
                    if prev is not None and prev[0]==d-1:
                        gap=z['s']+1440-prev[1]['e']
                        if gap<660: v.append(f'{nm}: descanso de {gap/60:.1f}h antes do dia {d+1}')
                    prev=(d,z)
                else: prev=None
            if domN:
                run=L['preSun'][i]
                for d in range(N):
                    if D[d]['dow']!=0: continue
                    if D[d]['closed']: run=0;continue
                    run=run+1 if g[i][d]=='T' else 0
                    if run>=domN: v.append(f'{nm}: {run} domingos seguidos (dia {d+1})');break
            if st.get('comp','1')=='1':
                wh=sum(1 for d in range(N) if D[d]['fo'] and g[i][d]=='T')
                if wh:
                    nfull=sum(1 for d in range(N) if D[d]['dow']==0 and d+6<N and not any(g[i][e]=='V' for e in range(d,d+7)))
                    rf=sum(1 for d in range(N) if rest(i,d) and not D[d]['fo'] and not D[d]['esp'] and g[i][d]!='V')
                    if rf<2*nfull+wh: v.append(f'{nm}: trabalhou {wh} feriado(s) e tem {rf} folgas para {nfull} semanas completas')
        else:
            for d in range(N):
                z=SHT[i][d] if g[i][d]=='T' else None
                if z and z['w']>720: v.append(f'{nm}: {z["w"]/60:.1f}h no 12x36')
                if d and g[i][d]=='T' and g[i][d-1]=='T': v.append(f'{nm}: 12x36 com dois dias seguidos ({d}/{d+1})')
    for d in range(N):
        x=D[d]
        if x['closed']: continue
        for k,s in enumerate(S):
            if not x['sh'][k]: continue
            grp=[j for j in range(len(S)) if x['sh'][j] and x['sh'][j]['s']==x['sh'][k]['s'] and x['sh'][j]['e']==x['sh'][k]['e']]
            need=max(S[j]['min'] for j in grp)
            w=sum(1 for i in range(len(P)) if g[i][d]=='T' and sf[i][d] in grp)
            if w<need: v.append(f'dia {d+1}: {S[k]["n"]} com {w} de {need}')
    if tipo=='6x1': v.append('6x1')
    return v
