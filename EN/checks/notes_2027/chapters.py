"""chapters.py : numbers behind the new notes to the chapters (25, 26, 28, 30, 39, 41, 50, 56). Claude Opus 5.6 at effort max, 2 January 2027"""
import math, random, statistics as st
S=lambda x: math.sin(math.radians(x)); C=lambda x: math.cos(math.radians(x)); T=lambda x: math.tan(math.radians(x)); AS=lambda x: math.degrees(math.asin(max(-1,min(1,x)))); AT=lambda y,x: math.degrees(math.atan2(y,x))
e=23+35/60
def sx(x,n=2):
    s='-' if x<0 else ''; x=abs(x); d=int(x); r=[]; y=x-d
    for i in range(n): y*=60; k=int(y) if i<n-1 else round(y); r.append(k); y-=k
    for i in range(n-1,-1,-1):
        if r[i]==60: r[i]=0; (r.__setitem__(i-1,r[i-1]+1) if i else None); d+= (i==0)
    return f'{s}{d};'+','.join(f'{k:02d}' for k in r)
def eq(l,b): # ecliptic -> equatorial
    d=AS(S(b)*C(e)+C(b)*S(e)*S(l)); a=AT(S(l)*C(e)-T(b)*S(e),C(l))%360; return a,d
def ecl(a): return AT(S(a),C(a)*C(e))%360          # longitude of the ecliptic point with right ascension a
def rule(l,b,second_as_first=False):
    a,d=eq(l,b); lc=ecl(a); D=AS(S(e)*S(lc)); same=d*D>=0
    if same or second_as_first:
        adj=abs(abs(d)-abs(D)) if same else abs(d)+abs(D); si=S(e)/C(D); ci=math.sqrt(1-si*si)
        v=AS(si*T(adj)*(2-C(D))/(2-C(e))*C(e)/ci*abs(C(a)))
    else:
        adj=abs(d)+abs(D); si=S(e)*S(abs(d))/C(adj)*C(D); q=si*T(abs(d))*(2-C(D))/(2-C(e)); ci=math.sqrt(1-si*si); v=AS(q*ci/C(e)*abs(C(a)))
    # true variation: difference of right ascension between the star's own degree and the culminating one
    tv=((eq(l,0)[0]-a+180)%360)-180; r=math.copysign(v,tv); return same,v,abs(tv),((ecl((a+r)%360)-l+180)%360)-180
for l,b in ((60,10),(150,25),(200,12),(40,8)): print('star',l,b,[round(x,3) if not isinstance(x,bool) else x for x in rule(l,b)],'first rule:',[round(x,3) if not isinstance(x,bool) else x for x in rule(l,b,True)])
random.seed(1)
for B in (8,20):
    R=[rule(random.uniform(0,360),random.choice((-1,1))*random.uniform(0.2,B)) for _ in range(20000)]; s=[abs(r[3])*60 for r in R if r[0]]
    random.seed(2); R2=[rule(random.uniform(0,360),random.choice((-1,1))*random.uniform(0.2,B),True) for _ in range(20000)]; o=[abs(r[3])*60 for r in R2 if not r[0]]; o2=[abs(r[3]) for r in R if not r[0]]
    print('latitudes to',B,': same side',len(s),'median %.2f max %.1f minutes'%(st.median(s),max(s)),'| other side, second rule median %.2f deg'%st.median(o2),'| other side, first rule median %.2f max %.1f minutes'%(st.median(o),max(o)))
x=e; print('2-cos',round(2-C(x),4),'1/cos',round(1/C(x),4))
print('--- ch 28: sines of whole minutes'); 
for n,dg,mi in (('Saturn',6,13),('Jupiter',11,3),('Mars',41,7),('Venus',45,59),('Mercury',22,2)): print(n,sx(60*S(dg+mi/60)))
for n,r in (('Saturn',6.5),('Jupiter',11.5),('Mars',39.5),('Venus',43+1/6),('Mercury',22.5)): print('  Ptolemy',n,sx(AS(r/60)))
print('--- ch 30: 8 3/4 x 3;50 =',sx(8.75*(3+50/60)),' 33;30/3;49 =',33.5/(3+49/60))
m=53+35/60; 
for sh in (40+40/60,38.5,38+21/60,38.0,37+55/60):
    p=15+40/60+sh-m; print('shadow',sx(sh,1),'sun parallax',round(p,4),"' distance",(round(60/p*57.29578) if p>0 else 'none'))
print('--- ch 39',sx(1108/59),sx(1108/60),sx(1127/60),[round(x*59/60*(18+46/60+50/3600),1) for x in (60+2+4.75/60,60,60-2-4.75/60)],'moon 65;15*59/60',sx(65.25*59/60))
