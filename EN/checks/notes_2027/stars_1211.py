"""stars_1211.py : all 75 stars of the year 1211 and all six columns, calculated from al-Battani's own catalogue (longitudes + 0;18) by the rules of his chapters 18 and 19,
once with the ordinary declination D of the star's degree, once with the second declination D2 that makes the rule exact. Claude Opus 5.6 at effort max, 2 January 2027"""
import csv, re, math, statistics as st
exec(open('chapters.py',encoding='utf-8').read().split("for l,b in ((60,10)")[0].split('def rule')[0]); PHI=36
B='../../../S13/'; rd=lambda f:list(csv.DictReader(open(B+f,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)); n=lambda s: int(re.sub(r'\D','',s or '') or 0)
def six(l,b,second,prec=18/60):
    l=l+prec; D=AS(S(e)*S(l)); D2=math.degrees(math.atan(T(e)*S(l))); q=D2 if second else D
    d=AS(S(b+q)*C(e)/C(q)); a0=AT(S(l)*C(e),C(l))%360; dl=AS(S(b)*S(e)*C(a0)/C(d)); a=(a0-dl)%360       # the rule of the codex, with the radius as divisor
    if abs(d)>=90-PHI: return d,54+d,None,ecl(a),None,None
    m=AS(T(d)*T(PHI)); P=90+m
    ob=(a-m)%360; oc=(a+m)%360                       # oblique ascension of the star's rising; its setting
    def rises(x):                                   # degree of the ecliptic whose oblique ascension is x
        lo=None; f=lambda L: ((AT(S(L)*C(e),C(L))%360-AS(T(AS(S(e)*S(L)))*T(PHI))-x+180)%360)-180
        L=x
        for _ in range(60): L=(L-f(L))%360
        return L
    return d,54+d,P,ecl(a),rises(ob),(rises((oc+180)%360)+180)%360
CAT=[r for r in rd('star_catalogue/p2_stars.tsv') if r['kind']=='star' and r['lon_d']]
K=[(n(c['lon_d'])+n(c['lon_m'])/60,(n(c['lat_d'])+n(c['lat_m'])/60)*(1 if c['plaga'].lower().startswith('b') else -1),c) for c in CAT]
for k in K: k[2]['R']=six(k[0],k[1],False); k[2]['X']=six(k[0],k[1],True)
w=lambda x: ((x+180)%360)-180; out=[]
for r in rd('status_1211/st_p2.tsv'):
    if r['kind']!='star': continue
    t=[(n(r['dec_d'])+n(r['dec_m'])/60)*(1 if r['plaga'].startswith('B') else -1),n(r['alt_d'])+n(r['alt_m'])/60]+[n(r[a+'_d'])+n(r[a+'_m'])/60 if r[a+'_d'] else None for a in ('half','cul','ris','set')]
    f=lambda c,Z: sum(min(abs(w(c[Z][i]-t[i])),3)*60 for i in (0,3) if c[Z][i] is not None)
    c=min((k[2] for k in K),key=lambda c:min(f(c,'R'),f(c,'X')))
    nm=re.sub(r'\{[a-z]+:|\}','',r['name'].replace(' / ',' ').replace('- ',''))
    dif=lambda Z: [round(w(c[Z][i]-t[i])*60) if c[Z][i] is not None and t[i] else None for i in range(6)]
    out.append((r['no'],nm[-34:],c['section']+' '+c['no']+' '+(c['ident'] or ''),dif('R'),dif('X'),'*' in r['dec_d']+r['dec_m']))
if __name__=='__main__':
    for o in out: print(*o,sep=' | ')
    for name,j in (('ordinary declination',3),('second declination (exact)',4)):
        print(name,[ (lab,sum(1 for o in out if o[j][i] is not None and abs(o[j][i])<=3),sum(1 for o in out if o[j][i] is not None),round(st.median(abs(o[j][i]) for o in out if o[j][i] is not None),1)) for i,lab in enumerate(('dec','alt','half stay','culminates','rises','sets'))])
