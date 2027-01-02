"""commentary.py : numbers behind the new notes to Nallino's commentary and the tables. Claude Opus 5.6 at effort max, 2 January 2027"""
import math, datetime
from fractions import Fraction as F
exec(open('chapters.py',encoding='utf-8').read().split("for l,b in ((60,10)")[0].split('def eq')[0])
h=lambda d,m=0,s=0,t=0: d+m/60+s/3600+t/216000
print('50: sphere 60: Jupiter',sx(AS(2*(4+1/3)/60),2),'Saturn',sx(AS(2*(861+11/18)/(201+5/11)/60),2),'sun',sx(AS(11/60),2),'earth',sx(AS(2/60),2),' 166*6.5=',166*6.5, ' 53: harmonic mean',sx(2/(1/h(29,40)+1/h(36,22)),1))
print('56 qibla Raqqa: rule',round(AT(S(36-h(21,40)),S(h(73,15)-67)),2),' great circle', round(90-abs(AT(S(6.25),C(36)*T(h(21,40))-S(36)*C(6.25))-180) if False else 0,2))
f=36; m=h(21,40); dl=h(73,15)-67; az=AT(S(dl),C(f)*T(m)-S(f)*C(dl)); print('   azimuth from north westwards',round(az,2),' from the west line to the south',round(az-90,2))
for lat in (36,45,60):
    H=lambda d: math.degrees(math.acos(max(-1,min(1,-T(lat)*T(d))))); w=0
    for c in [k/6 for k in range(1,6)]:
        v=lambda d:(C(c*H(d)),S(c*H(d)),T(d)); a,b=v(e),v(-e); n=(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
        for i in range(1,480):
            d=-e+2*e*i/480; A,B=n[0]*C(d),n[1]*C(d); R=math.hypot(A,B); ph=AT(B,A); q=-n[2]*S(d)/R
            for t in (ph+math.degrees(math.acos(max(-1,min(1,q)))),ph-math.degrees(math.acos(max(-1,min(1,q))))):
                dt=((t-c*H(d)+180)%360)-180; 
                if abs(dt)<10: w=max(w,abs(dt))
    print('hour lines lat',lat,'largest error',round(w*240,1),'s of time')
print('29 ring: smaller moon covers',sx(12*h(29,30)/h(32,30)),' 31/2;42,30 =',sx(31/h(2,42,30)),' 34/..',sx(34/h(2,42,30)))
print('32 cubes: 27^3',27**3,' (10/3)^3 %.1f'%((10/3)**3),' 5.5^3',5.5**3,' (8/7)^3 %.3f'%((8/7)**3),' 14187*7/5',14187*7/5)
print('34 Halley: moon minutes of time',[round(x/ (13.17639/1440*3600)*60/60*60/60,2) for x in ()], [round((a*60+b)/(13.17639*3600/1440),1) for a,b in ((9,58),(9,27),(10,33))],' sun',round(42/(0.98565*3600/1440),1))
d1=lambda l: AS(S(e)*S(l)); d2=lambda l: math.degrees(math.atan(T(e)*S(l))); print('35 largest d2-d1',round(max(d2(l)-d1(l) for l in range(91)),3),' identity', max(abs(S(AS(S(b)*C(e)+C(b)*S(e)*S(l)))-C(e)*S(b+d2(l))/C(d2(l))) for b in range(-60,61,7) for l in range(0,360,11))<1e-12)
print('38 43831/120 =',43831/120, ' 365;15,30 =',h(365,15,30)); print('40 660/1461 deg =',sx(660/1461,3),' 360/1461',sx(360/1461,2)); print('44 1210/1146: 1/',round(1/(1210/1146-1),2),' 64/1210: 1/',round(1210/64,2))
def jd(y,mo,d,hh=0): # Julian calendar, astronomical year
    a=(14-mo)//12; Y=y+4800-a; M=mo+12*a-3; return d+(153*M+2)//5+365*Y+Y//4-32083+hh/24-.5
t1=jd(-146,9,27,0); t2=jd(882,9,19,1.25-2/3); n=882+146; y=(t2-t1)/n; r=(y-365)*24; print('48 from Hipparchus',n,'years of 365d',int(r),'h',int(r%1*60),'m',round(r*60%1*60,1),'s ; motion in 365 days',sx(360*365/y,3))
t0=jd(139,9,26,7); y=(t2-t0)/743; r=(y-365)*24; print('   from Ptolemy',743,int(r),'h',int(r%1*60),'m',round(r*60%1*60,1),'s')
print('60 era: 294*365.25 =',294*365.25,' Philip 12 Nov 324 BC + 107384 d =', jd(-323,11,12)+107384 - jd(-29,11,13), ' weekday of 13 Nov 30 BC (0=Mon):',int(jd(-29,11,13)+.5+1)%7-1,' Egyptian:',jd(-323,11,12)+107310-jd(-29,8,31),' to 16 June 632:',jd(632,6,16)-jd(-29,11,13))
print('56 Persian: 30/(31/120) =',float(F(30)/F(31,120)),' 116*31/120',float(F(116*31,120)))
print('65',sx(h(29,30)*h(36,10)/h(30,12),1),sx(h(29,30)*h(36,4)/h(30,18),1),' 68: 12:58:44-12:31:18 =',12*3600+58*60+44-(12*3600+31*60+18), divmod(12*3600+58*60+44-(12*3600+31*60+18),60))
print('72: 1 degree in 43y 232d 6h 46m: ',round(3600/(43+(232+6/24+46/1440)/365.25),3),'" ; 43 2/3:',round(3600/(43+2/3),2),' 1;19,39,53 ->',round(3600/79.6648,2),'years'); print('73',sx(h(63,51)-h(53,34),1),' 2;36*29;30/2',sx(2.6*h(29,30)/2,1),sx(2.6*h(35,20)/2,1))
