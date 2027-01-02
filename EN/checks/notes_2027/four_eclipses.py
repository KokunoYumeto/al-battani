"""four_eclipses.py : the four eclipses of al-Battani against JPL Horizons. Claude Opus 5.6 at effort max, 2 January 2027"""
import re, urllib.request, urllib.parse
def hz(body,a,b):
    u='https://ssd.jpl.nasa.gov/api/horizons.api?'+urllib.parse.urlencode({'format':'text','COMMAND':"'%s'"%body,'OBJ_DATA':'NO','MAKE_EPHEM':'YES','EPHEM_TYPE':'OBSERVER','CENTER':"'500@399'",'START_TIME':"'%s'"%a,'STOP_TIME':"'%s'"%b,'STEP_SIZE':"'1h'",'QUANTITIES':"'31'",'TIME_TYPE':'TT','CSV_FORMAT':'YES'})
    x=urllib.request.urlopen(u,timeout=45).read().decode(); assert '$$SOE' in x,x[:400]
    return [float(l.split(',')[3]) for l in x[x.index('$$SOE')+5:x.index('$$EOE')].strip().split('\n')]
# the times of Ginzel count from noon (22h 13m on 7 August is 10h 13m in the morning of the 8th)
for nm,a,b,opp,og in (('I 7/8 Aug 891','AD 891-Aug-08 08:00','AD 891-Aug-08 14:00',0,10+13/60+12/3600),('II 22 Jan 901','AD 901-Jan-23 04:00','AD 901-Jan-23 10:00',0,6+46/60+42/3600),('III 23 Jul 883','AD 883-Jul-23 15:00','AD 883-Jul-23 21:00',180,17+9/60+24/3600),('IV 2 Aug 901','AD 901-Aug-02 22:00','AD 901-Aug-03 04:00',180,24+31/60+18/3600)):
    s,m=hz('10',a,b),hz('301',a,b); f=[((y-x-opp+180)%360)-180 for x,y in zip(s,m)]; h0=int(re.search(r' (\d+):',a[10:])[1]) if False else int(a.split()[-1][:2])
    for k in range(len(f)-1):
        if f[k]<0<=f[k+1]: tt=h0+k-f[k]/(f[k+1]-f[k]); print(nm,'JPL syzygy TT %.3fh, Ginzel %.3fh, difference %.1f min'%(tt,og,(tt-og)*60),flush=True)
