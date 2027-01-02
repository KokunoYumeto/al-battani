"""stars_1211_rules.py : like stars_1211.py, with the stars joined safely (every star of the table that the catalogue has), and with the three readings of the rules side by side:
  text     sin d = sin(b+D) cos e / cos D  with the ordinary declination D of the degree, and sin(passage) = sin b sin e cos a / cos d  (the codex: "by the radius")
  second   the same with the second declination D2 (Nallino, after Schiaparelli)
  emended  as text, with Schiaparelli's correction of the second rule: sin(passage) = sin b sin e cos a / (cos D cos d)
Writes stars_1211.tsv. Claude Opus 5.6 at effort max, 2 January 2027"""
import statistics as st
exec(open('stars_1211.py',encoding='utf-8').read().split("if __name__=='__main__'")[0])
def cul(l,b,mode,prec=18/60):
    l=l+prec; D=AS(S(e)*S(l)); D2=math.degrees(math.atan(T(e)*S(l))); q=D2 if mode=='second' else D; d=AS(S(b+q)*C(e)/C(q)); a0=AT(S(l)*C(e),C(l))%360
    dl=AS(S(b)*S(e)*C(a0)/C(d)/(C(D) if mode=='emended' else 1)); return ecl((a0-dl)%360)
# stars whose place in the catalogue is certain from name and numbers; the others are in the gap of the catalogue (the Ship, the Water-snake: nos. 15, 61 to 66), or named below
FIX={'7':None,'17':('UrsaMinor','β'),'18':('UrsaMinor','γ'),'21':('UrsaMajor','γ'),'22':('UrsaMajor','ε'),'25':('CoronaBorealis','α'),'38':('Gemini','α'),'39':('Gemini','β'),'43':None,'47':('Scorpius','α'),'73':('Aquarius','16')}
T_=[r for r in rd('status_1211/st_p2.tsv') if r['kind']=='star']; rows=[]
for r,o in zip(T_,out):
    no=r['no']; t=[(n(r['dec_d'])+n(r['dec_m'])/60)*(1 if r['plaga'].startswith('B') else -1),n(r['alt_d'])+n(r['alt_m'])/60]+[n(r[a+'_d'])+n(r[a+'_m'])/60 if r[a+'_d'] else None for a in ('half','cul','ris','set')]
    if no in FIX and FIX[no]:
        s,i=FIX[no]; c=[k for k in K if k[2]['section'].startswith(s) and ((k[2]['ident'] or '').strip().startswith(i) or k[2]['no']==i)]; c=c[0] if c else None
    else:
        f=lambda k: sum(min(abs(w(k[2]['R'][i]-t[i])),6) for i in (0,3)); c=min(K,key=f); c=c if f(c)<4 and no not in ('15','61','62','63','64','65','66','7','43','67') else None
    if not c: rows.append((no,o[1],None)); continue
    L,Bt=(321+40/60,-3.0) if no=='73' else (c[0],c[1])
    R,X=six(L,Bt,False),six(L,Bt,True); df=lambda Z:[round(w(Z[i]-t[i])*60) if Z[i] is not None and t[i] is not None else None for i in range(6)]
    rows.append((no,o[1],c[2]['section']+' '+c[2]['no']+' '+(c[2]['ident'] or ''),df(R),df(X),[round(w(cul(L,Bt,m)-t[3])*60) for m in ('text','second','emended')],abs(Bt)))
J=[r for r in rows if r[2]]; print(len(J),'stars joined; not in the catalogue as we have it:',[r[0] for r in rows if not r[2]])
for lab,i in (('distance from the equator',0),('altitude',1),('half stay',2),('culminates',3),('rises',4),('sets',5)):
    a=[abs(r[3][i]) for r in J if r[3][i] is not None]; b=[abs(r[4][i]) for r in J if r[4][i] is not None]
    print(f'{lab:28s} text: within 3 minutes {sum(x<=3 for x in a)} of {len(a)}, median {st.median(a)} | second declination: {sum(x<=3 for x in b)} of {len(b)}, median {st.median(b)}')
for i,m in enumerate(('text','second','emended')): print('culminating degree,',m,sum(abs(r[5][i])<=3 for r in J),'of',len(J),'median',st.median(abs(r[5][i]) for r in J))
F_=[r for r in J if r[3][2] is not None]; print('all six numbers within 5 minutes: text',sum(max(abs(x) for x in r[3])<=5 for r in F_),'second',sum(max(abs(x) for x in r[4] if x is not None)<=5 for r in F_),'of',len(F_)); print(' ',[r[0] for r in F_ if max(abs(x) for x in r[3])<=5])
print('where the two rules differ by more than 5 minutes:'); q=[r for r in J if abs(r[3][0]-r[4][0])>5]; print(len(q),'stars; text nearer',sum(abs(r[3][0])<abs(r[4][0]) for r in q),' exact rule nearer',[(r[0],r[3][0],r[4][0]) for r in q if abs(r[3][0])>=abs(r[4][0])])
print('culminating degree where the emended rule differs by more than 5:',[(r[0],r[5]) for r in J if abs(r[5][0]-r[5][2])>5])
open('stars_1211.tsv','w',encoding='utf-8',newline='\n').write('no\tstar\tcatalogue\tdiff_text(dec,alt,half,cul,ris,set; minutes)\tdiff_second\tculminating_text_second_emended\n'+'\n'.join('\t'.join(map(str,r[:6])) for r in rows)+'\n')
for r in J:
    if max(abs(x) for x in r[3] if x is not None)>5: print(r[0],r[1][-22:],r[2],r[3],r[4][0])
