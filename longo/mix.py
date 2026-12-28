import numpy as np,json,sys
from scipy.signal import butter,lfilter
from scipy.io import wavfile
S=44100;r=np.random.default_rng(5);X=None
def addto(Y,x,t,g=1,p=0):
    i=int(t*S)
    if i<0 or i>=len(Y):return
    x=x[:len(Y)-i];q=(p+1)*np.pi/4;Y[i:i+len(x),0]+=x*g*np.cos(q)*1.3;Y[i:i+len(x),1]+=x*g*np.sin(q)*1.3
tt=lambda d:np.arange(int(S*d))/S
bp=lambda x,a,b:lfilter(*butter(2,[a/(S/2),b/(S/2)],'band'),x)
lp=lambda x,a:lfilter(*butter(2,a/(S/2)),x)
nz=lambda d:r.normal(size=int(S*d));m=lambda n:440*2**((n-69)/12)
def env(d,a,b):t=tt(d);return np.clip(t/a,0,1)*np.clip((d-t)/b,0,1)
def pz(n,d=.5):t=tt(d);f=m(n);return sum(np.sin(2*np.pi*f*k*t*(1+.0004*k*k))*np.exp(-t*(7+3.2*k))/k**1.1 for k in range(1,8))+bp(nz(d),800,3000)*np.exp(-t*160)*.25
def bas(n,d=.4):t=tt(d);f=m(n);return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*7)*np.clip(t*300,0,1)
def cla(n,d):t=tt(d);p=2*np.pi*m(n)*t+.12*np.sin(2*np.pi*5*t);return (np.sin(p)+.45*np.sin(3*p)+.2*np.sin(5*p))*env(d,.02,.05)
def shk():return bp(nz(.05),5000,14000)*np.exp(-tt(.05)*70)
def pop(f=420,k=3000):t=tt(.11);return np.sin(2*np.pi*(f*t+k*t*t))*np.exp(-t*24)
def slide(a,b,d):t=tt(d);return np.sin(2*np.pi*np.cumsum(np.linspace(a,b,len(t)))/S)*env(d,.02,.08)
def bell(n,d=1.6):t=tt(d);f=m(n);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*9))*np.exp(-t*3.2)
def crunch(d=.2):t=tt(d);x=bp(nz(d),900,6500)*(np.random.default_rng(int(d*99)).random(len(t))<.25);return x*np.exp(-t*16)*3

def hh(d=.05):return bp(nz(d),7000,15000)*np.exp(-tt(d)*60)
def kick():t=tt(.25);return np.sin(2*np.pi*(50*t+7*(1-np.exp(-t*30))))*np.exp(-t*12)
def sn():t=tt(.16);return bp(nz(.16),1200,8000)*np.exp(-t*26)
def uke(ns,d=.5):return sum(pz(n,d) for n in ns)/len(ns)*1.6
def pad(ns,d):t=tt(d);return sum(np.sin(2*np.pi*m(n)*t+.4*np.sin(2*np.pi*4.5*t+n)) for n in ns)/len(ns)*env(d,min(.4,d/3),min(.5,d/3))
def noi(d,a,b,k):t=tt(d);return bp(nz(d),a,b)*np.exp(-t*k)
def sfx(n):
    if n=='scratch':return np.concatenate([noi(.11,1800,8000,14)*.5 for _ in range(6)])
    if n=='wood':return noi(.7,60,700,7)*2.2+np.pad(noi(.25,600,3500,18),(0,int(S*.7)-int(S*.25)))*1.2
    if n in('horn','horn2'):
        t=tt(1.7);f=98 if n=='horn' else 124;p=2*np.pi*f*t;x=sum(np.sin(p*k*(1+.002*j))/k**.8 for k in range(1,7) for j in(-1,1));return lp(x,900)*env(1.7,.09,.5)*.17
    if n=='ding':return np.concatenate([bell(88,.55),bell(84,1.2)])*.42
    if n=='sniff':return np.concatenate([np.concatenate([bp(nz(.16),1500,6000)*env(.16,.1,.05),np.zeros(3000)]) for _ in range(3)])*.55
    if n=='pop':return pop(480)*.5
    if n=='slide':return bp(nz(.42),300,1800)*env(.42,.05,.1)*(.6+.4*np.sin(2*np.pi*38*tt(.42)))*.55
    if n=='fall':return slide(1500,300,.55)*.28
    if n=='crash':
        x=noi(.9,1500,11000,6)*1.1;x[:len(tt(.4))]+=noi(.4,80,500,14)*1.6
        for i in range(12):
            q=int(r.uniform(.02,.5)*S);b=bell(r.uniform(88,104),.3)*.16;x[q:q+len(b)]+=b[:len(x)-q]
        return x*.8
    if n=='boing':t=tt(.5);return np.sin(2*np.pi*np.cumsum(150+170*np.exp(-t*4)*np.abs(np.sin(2*np.pi*7*t)))/S)*np.exp(-t*5)*.6
    if n=='pour':return np.concatenate([noi(.05,900,5000,50)*r.uniform(.4,1) for _ in range(14)])*.8
    if n=='chime':return sum(np.pad(bell(z,1.2),(int(i*.06*S),int((5-i)*.06*S))) for i,z in enumerate((79,83,86,91,95)))*.16
    if n=='yawn':t=tt(1.2);f=np.interp(t,[0,.35,1.2],[330,520,230]);p=2*np.pi*np.cumsum(f)/S;return lp(sum(np.sin(p*k)/k for k in(1,2,3,4)),1600)*env(1.2,.2,.5)*.25
    if n=='paf':return noi(.25,300,5000,20)*1.0+pop(150,700)[:1].sum()*0
    if n=='type':return np.concatenate([np.pad(noi(.03,1500,7000,120),(0,int(r.uniform(.03,.08)*S))) for _ in range(6)])*.8
    if n=='zoom':t=tt(.5);return bp(nz(.5),400,3500)*np.sin(np.pi*t/.5)**2*.7
    if n=='drip':return slide(700,1500,.07)*.4
    if n=='splash':return noi(.9,500,7000,5)*1.0
    if n=='buzz':t=tt(2.2);return lp(np.sign(np.sin(2*np.pi*np.cumsum(195+25*np.sin(2*np.pi*3*t))/S)),1800)*env(2.2,.2,.5)*.09*(.6+.4*np.sin(2*np.pi*1.7*t))
    if n=='creak':t=tt(.45);return bp(np.sign(np.sin(2*np.pi*np.cumsum(70+130*t)/S)),500,2500)*env(.45,.05,.1)*.35
    if n=='door':return noi(.22,70,900,18)*2.0
    if n=='engine':t=tt(4.5);return lp(np.sin(2*np.pi*62*t)+.6*np.sin(2*np.pi*93*t)+nz(4.5)*.3,260)*env(4.5,.2,.4)*.14
    if n=='nhac':return crunch(.2)*1.0
    if n=='burp':t=tt(.5);return lp(np.sign(np.sin(2*np.pi*np.cumsum(95-35*t+12*np.sin(2*np.pi*23*t))/S)),700)*env(.5,.03,.15)*.6
    raise SystemExit(n)
def music(Y,md,t0,d,K,bpm):
    b=60/bpm/2;n=int(np.ceil(d/b));P=lambda x,i,g,p=0:addto(Y,x,t0+i*b,g,p) if i*b<d-.05 else None
    if md=='none':return
    if md in('sneak','drama'):
        mel=[0,None,3,None,7,None,6,5,None,3,None,0,None,-1,0,None] if md=='sneak' else [0,None,None,1,None,None,0,None,-1,None,None,0,None,None,6,None];ba=[-24,None,None,None,-17,None,None,None]*2
        for i in range(n):
            if mel[i%16] is not None:P(pz(K+12+mel[i%16]),i,.24,.25)
            if ba[i%16]:P(bas(K+12+ba[i%16]),i,.42,-.1)
            if i%2:P(shk(),i,.08,.4)
        if md=='drama':addto(Y,pad([K-12,K-9,K-5],d),t0,.10)
    elif md in('cute','win','office','end'):
        ch=[[0,4,7],[5,9,12],[7,11,14],[0,4,7]] if md!='office' else [[2,5,9],[7,11,14],[0,4,7],[9,12,16]]
        ml=[12,16,19,16,17,21,19,None,14,17,23,19,16,12,14,None] if md!='office' else [14,None,17,16,None,14,None,11,12,None,16,14,None,12,None,None]
        for i in range(n):
            c=ch[(i//4)%4]
            if i%4==0:P(bas(K-12+c[0]),i,.45)
            if i%4==2:P(bas(K-12+c[2]-12),i,.32)
            if i%2:P(uke([K+z for z in c]),i,.22,-.3)
            if ml[i%16] is not None:P(pz(K+ml[i%16]) if md!='win' else bell(K+ml[i%16],.6),i,.20 if md!='win' else .13,.3)
            P(hh(),i,.05,.4)
            if md!='cute':
                if i%4==0:P(kick(),i,.35)
                if i%4==2:P(sn(),i,.13)
    elif md=='panic':
        for i in range(int(d/(b*.62))):
            t=i*b*.62;c=[0,0,3,3,5,5,6,7][(i//2)%8]
            addto(Y,bas(K-12+c,.2),t0+t,.42)
            addto(Y,pz(K+12+[0,3,7,12,10,7,6,3][i%8],.25),t0+t,.2,.25)
            if i%2:addto(Y,sn(),t0+t,.12)
            else:addto(Y,kick(),t0+t,.3)
            addto(Y,hh(),t0+t,.06,.4)
    elif md=='sleep':
        for i,z in enumerate([16,None,12,None,19,None,12,None,16,None,14,None,12,None,None,None]*4):
            if z is not None and i<n:P(bell(K+z,1.6),i,.10,(-1)**(i//2)*.3)
        addto(Y,pad([K-12,K-5,K+4],d),t0,.10)
    elif md=='sad':
        for i,z in enumerate([12,None,10,None,8,None,7,None,5,None,3,None,2,None,0,None]*3):
            if z is not None and i*b<d-.2:addto(Y,cla(K+z,min(b*2,.5)),t0+i*b,.10,.2)
        addto(Y,pad([K-12,K-9,K-5],d),t0,.12)
import os
SC=json.load(open('score.json'))
def mix(k):
    s=SC[k];N=int(s['dur']*S);M=np.zeros((N,2));F=np.zeros((N,2));V=np.zeros((N,2));mu=s['mus'];K=[57,55,60,58,62,57,56,60,59,57][mu];bpm=[118,108,126,112,122,120,110,128,116,114][mu]
    for i,q in enumerate(s['sc']):
        music(M,q['m'],q['t'],q['d'],K,bpm)
        for n,t in q['x']:addto(F,sfx(n),t,.75)
        if i and q['m']!='none':addto(F,bp(nz(.16),500,4000)*env(.16,.08,.08),max(0,q['t']-.08),.12)
        for j,a in enumerate(q['a']):addto(V,np.load(f'vo/{k}_{i}_{j}.npy').astype(float),q['t']+a,.95)
    e=np.abs(V).max(1);w=int(.05*S);e=np.convolve(e,np.ones(w)/w,'same');du=np.convolve((e>.02).astype(float),np.ones(int(.18*S))/int(.18*S),'same');M*=(1-.76*du)[:,None]
    Y=np.tanh((M*.68+F*.72+V*1.4)*1.05);Y[-9000:]*=np.linspace(1,0,9000)[:,None];wavfile.write(f'a_{k}.wav',S,np.int16(Y/np.abs(Y).max()*.93*32767))
    rv=np.sqrt((V[du>.5]**2).mean());rm=np.sqrt((((M*.68+F*.72))[du>.5]**2).mean());return round(20*np.log10(rv*1.4/rm),1)
if __name__=='__main__':
    for k in SC:print(k,'voz acima da trilha dB',mix(k))
