"""two_dates.py : places of the planets from JPL Horizons (geocentric, ecliptic of date) for the days that Julian of Laodicea and the subscription of the Liber embadorum describe. Claude Opus 5.6 at effort max, 2 January 2027"""
import urllib.request, urllib.parse, re, json, concurrent.futures as cf
P={'Sun':'10','Moon':'301','Mercury':'199','Venus':'299','Mars':'4','Jupiter':'5','Saturn':'6'}
def q(name,a,b,step='1d'):
    u='https://ssd.jpl.nasa.gov/api/horizons.api?'+urllib.parse.urlencode({'format':'text','COMMAND':"'%s'"%P[name],'OBJ_DATA':'NO','MAKE_EPHEM':'YES','EPHEM_TYPE':'OBSERVER','CENTER':"'500@399'",'START_TIME':"'%s'"%a,'STOP_TIME':"'%s'"%b,'STEP_SIZE':"'%s'"%step,'QUANTITIES':"'31'",'ANG_FORMAT':'DEG','CSV_FORMAT':'YES'})
    t=urllib.request.urlopen(u,timeout=45).read().decode(); assert '$$SOE' in t, t[:600]; L=t[t.index('$$SOE')+5:t.index('$$EOE')].strip().split('\n'); return name,[[x.strip() for x in l.split(',')] for l in L]
def day(a,b,step='1d'):
    R=dict(q(n,a,b,step) for n in P)          # one request at a time, as JPL asks
    for i in range(len(R['Sun'])): print(R['Sun'][i][0],' '.join(f"{n} {float(R[n][i][3]):.1f} ({float(R[n][i][4]):+.2f})" for n in P))
print('Julian of Laodicea: Sun 214;9 Venus 231;28 Mercury 224;32 Moon 48;10 Saturn 24;28 Jupiter 154;12 Mars 137;35'); day('AD 497-Oct-27 12:00','AD 497-Oct-30 12:00')
print('Liber embadorum: Sun 140;15 Moon 342;20 Jupiter 26;52 Mars 207;15 Venus 182;29 Mercury 134;45 (Leo) node 90;1 Saturn ?'); day('1145-Aug-05 06:00','1145-Aug-08 06:00'); day('1116-Jun-29 06:00','1116-Jun-30 06:00')
