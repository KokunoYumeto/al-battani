"""small_checks.py : last numbers for the notes: terms of Ptolemy, syzygies of the four eclipses (JPL Horizons), seasonal hours, the sine of Mars, a date of the Hijra. Claude Opus 5.6 at effort max, 2 January 2027"""
import re, html, math, urllib.request, urllib.parse
exec(open('chapters.py',encoding='utf-8').read().split("def eq")[0])
print('Mars: 60 sin 41;9 =',sx(60*S(41.15)),' 60 sin 41;7 =',sx(60*S(41+7/60)),' codex 39;25,22 ->',sx(AS((39+25/60+22/3600)/60)))
# 15 Safar 540 of the Hijra, civil reckoning
def hij(y,m,d): return d+math.ceil(29.5*(m-1))+(y-1)*354+(3+11*y)//30+1948440-1
def jul(j): 
    b=j+1524; c=int((b-122.1)/365.25); d=int(365.25*c); e_=int((b-d)/30.6001); return b-d-int(30.6001*e_), e_-1 if e_<14 else e_-13, c-4716 if (e_-1 if e_<14 else e_-13)>2 else c-4715
print('15 Safar 540 civil:',jul(hij(540,2,15)),' 15 Safar 510:',jul(hij(510,2,15)))
# seasonal hours at 36: direction of the sun from the east point
for d in (e,-e):
    H=math.degrees(math.acos(-T(36)*T(d))); r=[]
    for k in range(1,7):
        h=H*(1-k/6); alt=AS(S(36)*S(d)+C(36)*C(d)*C(h)); az=math.degrees(math.atan2(S(h)*C(d),(S(36)*C(d)*C(h)-C(36)*S(d)))); r.append(round(90-az,2))
    print('seasonal hours, declination',round(d,1),r)
