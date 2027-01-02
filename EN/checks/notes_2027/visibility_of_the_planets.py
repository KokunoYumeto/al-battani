"""visibility_of_the_planets.py : the tables of the visibility of the planets (Part II, pp. 142-143) for the latitude 36 degrees: which depth of the sun below the horizon they rest on, and which columns are morning and evening. Claude Opus 5.6 at effort max, 2 January 2027"""
import re, math, statistics as st
exec(open('chapters.py',encoding='utf-8').read().split("def eq")[0]); PHI=36
t=open('../../tables_part2/apparitions_en.tex',encoding='utf-8').read()
rows=[]
for l in t.split('\n'):
    m=re.match(r'\\hspace\{1(?:\.5)?mm\}(\w+)\.',l)
    if m: rows.append((m[1],[int(a)+int(b)/60 for a,b in re.findall(r'\\makebox\[\\Dw\]\[r\]\{(\d+)(?:\\rlap\{°\})?\}\\hspace\{3mm\}\\makebox\[\\Mw\]\[r\]\{(\d+)',l)]))
SUP,INF=rows[:12],rows[12:24]; print(len(rows),[len(r[1]) for r in rows])
def ang(L,setting):      # angle of ecliptic and horizon at the rising (or setting) degree L
    if setting: L=L+180
    d=AS(S(e)*S(L)); a=AT(S(L)*C(e),C(L))%360; m=AS(T(d)*T(PHI)); oa=(a-m)%360      # oblique ascension; right ascension of the meridian = oa-90
    ra=(oa-90)%360; return math.degrees(math.acos(C(e)*S(PHI)-S(e)*C(PHI)*S(oa-90)))
def depth(x,w): return AS(S(x)*S(w))
for name,i in (('Saturn',0),('Jupiter',2),('Mars',4)):
    M=[depth(r[1][i],ang(30*k,False)) for k,r in enumerate(SUP)]; E=[depth(r[1][i+1],ang(30*k,True)) for k,r in enumerate(SUP)]
    print(name,'morning rising: depth',' '.join('%.1f'%x for x in M),'| evening setting:',' '.join('%.1f'%x for x in E),'| mean of all %.2f'%st.mean(M+E))
names=['V ER','V MS','V MR','V ES','M ER','M MS','M MR','M ES']
for i,nm in enumerate(names):
    a=[depth(r[1][i],ang(30*k,False)) for k,r in enumerate(INF)]; b=[depth(r[1][i],ang(30*k,True)) for k,r in enumerate(INF)]
    print(nm,'taken in the morning: %.1f +- %.1f'%(st.mean(a),st.pstdev(a)),' taken in the evening: %.1f +- %.1f'%(st.mean(b),st.pstdev(b)))
