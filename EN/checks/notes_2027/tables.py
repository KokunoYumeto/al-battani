"""tables.py : numbers behind the new notes, third group. Claude Opus 5.6 at effort max, 2 January 2027"""
import math
from fractions import Fraction as F
exec(open('chapters.py',encoding='utf-8').read().split("for l,b in ((60,10)")[0].split('def rule')[0]); h=lambda d,m=0,s=0,t=0: d+m/60+s/3600+t/216000
l,b=321+58/60,-3; D=AS(S(e)*S(l)); print('73 with 0;18:',sx(AS(S(b+D)*C(e)/C(D)),1),sx(ecl(eq(l,b)[0]),1))
r=lambda f: (f*5.5*19963/1210)**3; print('76 volumes',[round(r(float(x)),1) for x in (F(1,20),F(4,81),F(5,109),F(1,24),F(2,55),F(1,36))],' needed 1/x for 90,72,54,36:',[round(5.5*19963/1210/v**(1/3),2) for v in (90,72,54,36)], [float(F(81,4)),float(F(109,5)),24.0,27.5])
print('77',sx(h(15,35)/h(104,25),2),1160*9/60,14259/8820,sx(14259/8820,1),' 14259*7/5',14259*7/5,' 8820*37/23',round(8820*37/23,1)); print('78',h(33,33)*3818, 24000*7/44)
print('80: 1140 years at 1 deg in 100:',sx(11.4,0),' net from the advance',8-(11.4-8),' 1160:',11.6)
for c in (14,9): print('84 c =',c,[n for n in range(1,31) if (11*n+c)%30<11]); print('115: 11*15/30 =',11*15/30)
def lim(s,P,p): D=AS(S((s+P)/60)/S(5)); return sx(D+p/60+h(2,34,10),1)
s1=16+50/60+14.75; print('88: S =',s1,' solar limits',lim(s1,58,15),lim(s1,8,30),' moon',lim(46+14.75,0,0)); s2=16+50/60+17+40/60; print('    with the greatest moon',lim(s2,58,15),lim(s2,8,30),lim(46+17+40/60,0,0))
print('89: in 12 minutes: sun %.1f", anomaly %s'%(0.98564736*3600/120, sx(13.0649886/120,2)),' latitude',sx(13.2293509/120,2))
rs=lambda x: round(x*3600)/3600; print('91',sx(12*rs(60*C(1))/rs(60*S(1)),1),sx(12*rs(60*C(2))/rs(60*S(2)),1),' exact',sx(12/T(1),1),sx(12/T(2),1))
q=lambda a,R: AT(5.25*S(a),R+5.25*C(a)); m=max((q(a/10,39+22/60)-q(a/10,60),a/10) for a in range(0,1801)); print('92 greatest difference',sx(m[0],2),'at',m[1],' maxima',sx(max(q(a/10,60) for a in range(1801)),1),sx(max(q(a/10,39+22/60) for a in range(1801)),1))
for a in (11.5,14.5): print('95 Mars with',a,[sx(AS(S(a)/S(w)),0 if 0 else 1) for w in (h(30,9),h(63,36),h(74,4))],[sx(a/S(w),1) for w in (h(30,9),h(63,36),h(74,4))],' text 29;0 16;7 15;8')
for n,R,A in (('Saturn',6.5,(20,)),('Jupiter',11.5,(14,)),('Mars',39.5,(28,)),('Venus',43+1/6,(24,184)),('Mercury',22.5,(51,204))):
    for x in A: p=AT(R*S(x),60+R*C(x)); print('96',n,x,round(abs(p) if n in('Venus','Mercury') else x-p,1),end=' ; ')
print(); mo=F(10631)+F(1,72); syn=mo/360; print('97 month',sx(float(syn)%1*60,0),[int(syn)]+[int(syn*60**k)%60 for k in (1,2,3,4)], syn==29+F(31,60)+F(50,3600)+F(8,216000)+F(20,12960000)); rot=(28*360+h(38,28,39)+360)/float(mo); 
for k in (28,29): 
    y=360/((k*360+h(38,28,39))/float(mo)); print('   year',k,365,sx((y-365)*24,2) if 365<y<366 else y)
print('98 sums',57,80,65,82,76,sum((57,80,65,82,76)),' 57+79+66+82+76 =',57+79+66+82+76)
mx=max((abs(AS(S(3.5)*S(x/10))-2.5*(x/10)/46)*60,x/10) for x in range(1,461)); print('100 Venus largest error',[round(v,1) for v in mx]); mx=max((abs(AS(S(7)*S(x/10))-2.5*(x/10)/22)*60,x/10) for x in range(1,221)); print('    Mercury',[round(v,1) for v in mx],sx(AS(S(7)*S(22)),1))
print('102',[sx((x-122.5)%360,1) for x in (233,161,115.5,55,190)]); print('104 sines',sx(60*S(h(79,36,4)),1),sx(60*S(85+1/60),1)); print('107 Mercury-Sun',(15+150)-(19), 'Venus',19+360-(27+330)); print('52',[round(x,3) for x in (lambda L:[L.append((90-L[-1])/2) or L[-1] for _ in range(7)])([18])])
print('59/12 check 59*18;46,50 =',59*h(18,46,50),' 9 min per degree'); print('49 eccentricity: '); 
def sun(a1,a2):   # arcs of mean motion spring->summer solstice, spring->autumn equinox
    x=S((a2-180)/2); y=S(a1-90-(a2-180)/2)   # components towards the solstice and the equinox
    E=math.hypot(x,y)*60; A=AT(x,y); return sx(E,2),sx(A,1)
mm=359+45/60+46/3600+0/216000; d=mm/365; print(sun(h(92,14,10),(186+14.75/24)*d),sun((93+14/24)*d,(186+14.75/24)*d))
