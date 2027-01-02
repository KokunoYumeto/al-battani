"""stars_1211_codex.py : the same test on the numbers of the codex itself (Part III, before any correction), and a control: how well would chance do, and does another precession fit better. Claude Opus 5.6 at effort max, 2 January 2027"""
import random
src=open('stars_1211_rules.py',encoding='utf-8').read(); exec(src.split("J=[r for r in rows if r[2]]")[0])
V=dict(zip('ابجدهوزحطيكلمنسعفصقرشتثخذضظغ',[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400,500,600,700,800,900,1000])); V.update({'ٮ':2,'ٯ':100,'أ':1,'ی':10,'ک':20,'ى':10}); MAG=dict(V); MAG.update({'ص':60,'ض':90,'س':300,'ظ':800,'غ':900,'ش':1000})
P3={r['p2']:r for r in rd('status_1211/st_p3.tsv') if r['p2']}
def val(s,hint=None):
    s=re.sub(r'\{fn\d+\}|\{0\}|[{}*\[\]:a-z0-9]','',s or ''); x=sum(V.get(c,0) for c in s); y=sum(MAG.get(c,0) for c in s); return min((x,y),key=lambda v:abs(v-(hint if hint is not None else v)))
pl=lambda r:1 if 'ش' in (r['dir'] or 'ش') else -1
ok={'text':[0,0,0],'second':[0,0,0],'emended':[0,0,0]}; N=0; res=[]
for r in rows:
    if not r[2] or r[0] not in P3: continue
    q=P3[r[0]]; p2=next(x for x in T_ if x['no']==r[0]); g=lambda a:n(p2[a+'_d'])
    L=next(k for k in K if k[2]['section']+' '+k[2]['no']+' '+(k[2]['ident'] or '')==r[2]); l,b=(321+40/60,-3.0) if r[0]=='73' else (L[0],L[1])
    dec=(val(q['dec_d'],g('dec'))+val(q['dec_m'])/60)*pl(q); cu=val(q['cul_d'],g('cul'))+val(q['cul_m'])/60; hf=val(q['half_d'],g('half'))+val(q['half_m'])/60 if q['half_d'] else None
    N+=1; line=[r[0]]
    for m in ok:
        z=six(l,b,m=='second'); d=[abs(w(z[0]-dec))*60,abs(w(cul(l,b,m)-cu))*60,abs(z[2]-hf)*60 if z[2] and hf else None]; line.append([round(x) if x is not None else None for x in d])
        for i,x in enumerate(d): ok[m][i]+= x is not None and x<=3.5
    res.append(line)
print(N,'stars, numbers of the codex as they stand; within 3 minutes (distance from the equator, culminating degree, half stay):',ok)
# another shift of the longitudes than 18 minutes?
t=lambda no:next(x for x in T_ if x['no']==no)
for pr in (0,6,12,15,18,21,24,30,40):
    c=a=0
    for r in rows:
        if not r[2]: continue
        k=next(k for k in K if k[2]['section']+' '+k[2]['no']+' '+(k[2]['ident'] or '')==r[2]); l,b=(321+40/60,-3.0) if r[0]=='73' else (k[0],k[1]); p=t(r[0]); dv=(n(p['dec_d'])+n(p['dec_m'])/60)*(1 if p['plaga'].startswith('B') else -1); cv=n(p['cul_d'])+n(p['cul_m'])/60
        c+=abs(w(cul(l,b,'text',pr/60)-cv))*60<=3.5; a+=abs(six(l,b,False,pr/60)[0]-dv)*60<=3.5
    print('longitudes +',pr,"': distances",a,'culminating degrees',c)
random.seed(3); best=0
for _ in range(200):
    k0=random.uniform(-.06,.06); best=max(best,sum(abs(r[3][0]+random.choice((-1,1))*abs(r[4][0]-r[3][0]))<=3 for r in rows if r[2]))
print('control: moved by the same amounts in a random direction, at most',best,'of 65 agree')
