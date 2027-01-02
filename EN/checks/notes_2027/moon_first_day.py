"""moon_first_day.py : the gain of the moon on the sun in the first day after a conjunction, by Ptolemy's full theory of the moon, for the numbers 10;50 and 13;40 of chapter 41. Claude Opus 5.6 at effort max, 2 January 2027"""
import math
exec(open('chapters.py',encoding='utf-8').read().split("def eq")[0]); h=lambda d,m=0,s=0,t=0: d+m/60+s/3600+t/216000
s,R0,r=h(10,19),h(49,41),h(5,15); ML,MA,MS=h(13,10,35),h(13,3,54),h(0,59,8)   # daily: longitude, anomaly, sun
def eqn(a,twoeta,full=True):
    rho=math.sqrt(R0**2-(s*S(twoeta))**2)+s*C(twoeta) if full else 60
    c3=AT(s*S(twoeta),rho+s*C(twoeta)) if full else 0
    return -AT(r*S(a+c3),rho+r*C(a+c3))          # to be added to the mean longitude
def gain(a0,full,t=1.0):
    f=lambda x: ML*x+eqn(a0+MA*x,2*(ML-MS)*x,full); return f(t)-f(0)
ecc=h(2,4,45); fast,slow=MS*(1+ecc/(60-ecc)),MS*(1-ecc/(60+ecc)); print('sun fastest',sx(fast),'slowest',sx(slow))
for full in (False,True):
    print('full theory' if full else 'simple epicycle','| moon at the farthest point of its epicycle:',sx(gain(0,full)-fast),'| at the nearest:',sx(gain(180,full)-slow))
    lo=min((gain(a,full)-fast,a) for a in range(360)); hi=max((gain(a,full)-slow,a) for a in range(360)); print('   least',sx(lo[0]),'at anomaly',lo[1],' greatest',sx(hi[0]),'at',hi[1])
print('hourly x 24:',sx(24*(h(0,30,12)-h(0,2,33))),sx(24*(h(0,36,10)-h(0,2,23))))
