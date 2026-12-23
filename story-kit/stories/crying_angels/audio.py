"""Original score + sound effects + voice mix. python3 audio.py  (run tools/voice.py first)"""
import json,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
D=os.path.dirname(os.path.abspath(__file__));T=json.loads(open(D+"/timing.js").read()[len("window.TIMING="):].rstrip().rstrip(";"))
SR=44100;N=int(T["end"]*SR);L={k:v[0] for k,v in T["lines"].items()};E={k:v[1] for k,v in T["lines"].items()};rng=np.random.default_rng(3)
W=lambda id,n:[w for w in T["words"] if w[3]==id][n][0]
music=np.zeros((N,2));fx=np.zeros((N,2));hz=lambda m:440*2**((m-69)/12)
def put(b,x,t,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=N:return
    x=x[:N-i];b[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2);b[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)
def flt(x,f,k="low",o=2):return sosfilt(butter(o,f,k,fs=SR,output="sos"),x,axis=0)
tt=lambda d:np.arange(int(d*SR))/SR
saw=lambda f,t,p=0:2*((f*t+p)%1)-1
def env(n,a,r):
    e=np.ones(n);a=min(n,int(a*SR));r=min(n,int(r*SR));e[:a]=np.linspace(0,1,a);e[-r:]*=np.linspace(1,0,r);return e
noise=lambda d:rng.normal(0,1,int(d*SR))
# --- original synth score, D minor, 5-note rolling pulse against the bar
B=60/84;CH=[(38,[50,57,62,65,69]),(34,[46,53,58,65,70]),(43,[50,55,58,62,67]),(33,[49,52,57,61,64])]
def pluck(m,cut):
    t=tt(.42);f=hz(m);x=(saw(f,t)+saw(f*1.006,t,.3)+.6*np.sign(np.sin(6.283*f/2*t)))*np.exp(-t*7);return flt(x,cut)*env(len(x),.004,.05)
def pad(ms,d):
    t=tt(d);x=sum(saw(hz(m)*q,t,rng.random()) for m in ms for q in(.996,1.004));return flt(x,620,o=3)*env(len(x),1.1,1.3)
def bass(m,d):
    t=tt(d);f=hz(m-12);x=saw(f,t)+saw(f*1.008,t)+1.4*np.sin(6.283*f*t);return flt(x,240)*env(len(x),.02,.2)
def bell(m,d=2.4):
    t=tt(d);f=hz(m);return(np.sin(6.283*f*t)+.4*np.sin(6.283*f*2.76*t)*np.exp(-t*4)+.2*np.sin(6.283*f*5.4*t)*np.exp(-t*9))*np.exp(-t*2)
OFF=W("e3",6)+.12;REV=E["g4"]+.55;CUT=REV+1.75;quiet=[(E["b2"]-.05,L["b3"]),(OFF,L["e5"]-.15),(E["f3"]+1.1,L["g1"]-.4),(L["g3"]-.4,CUT)]
q=lambda t:any(a<=t<b for a,b in quiet)
def level(t): # energy of the pulse through the story
    for a,v in[(CUT,.0),(L["g1"],.45),(L["f2"],1.),(L["e5"],.95),(L["e1"],.7),(L["d5"],.5),(L["d1"],.75),(L["c1"],.6),(L["b1"],.5),(L["a1"],.4),(L["t1"],.75)]:
        if t>=a:return v
    return .35
PAT=[0,2,4,1,3,2,4,0,3,1,4,2,0,3,1,2];mel=[(0,74),(3,77),(6,76),(8,69),(11,72),(14,70),(16,74),(20,81),(23,79),(24,76),(28,73)]
bar=0;t=0
while t<T["end"]:
    r,c=CH[bar%4];lv=level(t)
    if not q(t+.3):
        put(music,pad(c[:3],4*B+1.3),t,.05);put(music,bass(r,4*B),t,.16*lv+.05)
        for i in range(16):
            u=t+i*B/4
            if not q(u):put(music,pluck(c[PAT[i]]+(12 if (i*5+bar)%7==0 else 0),700+1900*lv*(.5+.5*np.sin(bar*.8+i*.2))),u,.075*lv,.5*np.sin(i*1.7))
        if lv>.6:
            for i in range(8):
                if not q(t+i*B/2) and i%2==0:
                    k=tt(.3);put(music,np.sin(6.283*(45*k+22*(1-np.exp(-k*30))/8))*np.exp(-k*13),t+i*B/2,.4*lv)
    for b,m in mel:
        if (bar%8)*4<=b<(bar%8)*4+4 and not q(t+(b%4)*B):put(music,bell(m),t+(b%4)*B,.05)
    t+=4*B;bar+=1
# --- sound design
def verb(x,d=2.5,g=.35):
    ir=noise(d)*np.exp(-tt(d)*3.2/d*2);ir/=np.sqrt((ir**2).sum());return np.concatenate([x,np.zeros(len(ir)-1)])+g*fftconvolve(x,ir)
def boom(d=2.2,f=42):
    k=tt(d);return verb(np.sin(6.283*(f*k+30*(1-np.exp(-k*9))/9))*np.exp(-k*2.2)+.25*flt(noise(d),180)*np.exp(-k*5),2,.3)
def scrape(d=.5):
    k=tt(d);x=flt(flt(noise(d),380,"high"),2600)*(.5+.5*np.abs(np.sin(6.283*23*k+3*np.sin(k*40))));return verb(x*env(len(x),.02,.12),1.2,.4)
def screech(d=1.3):
    k=tt(d);x=sum(np.sin(6.283*(f*k+18*np.sin(6.283*(5+i)*k)/6))*(1/(i+1)**.4) for i,f in enumerate([1180,1251,1669,1770,2360,2503]));return verb((x*.3+.35*flt(noise(d),2500,"high"))*env(len(x),.006,.7)*np.exp(-k*1.6),1.6,.4)
def thunder(d=4):
    k=tt(d);return flt(noise(d),260,o=3)*(np.exp(-k*1.3)*(.6+.4*np.sin(k*9)**2))*3
def clunk(f=90):
    k=tt(.5);return verb(np.sin(6.283*f*k)*np.exp(-k*20)+.5*flt(noise(.5),1500)*np.exp(-k*45),1.2,.3)
def heart():
    k=tt(.25);h=np.sin(6.283*52*k)*np.exp(-k*16);z=np.zeros(int(.55*SR));z[:len(h)]+=h;z[int(.24*SR):int(.24*SR)+len(h)]+=.7*h[:len(z)-int(.24*SR)];return z
def clink():
    k=tt(.35);return sum(np.sin(6.283*f*k)*np.exp(-k*18) for f in(2100,3370,4890))*.4
P=lambda x,t,g,p=0:put(fx,x,t,g,p)
c=L["h1"]+.62;P(scrape(.35),c,.5);P(boom(),c,.5);b=W("h3",5)+.25;P(screech(),b,.32);P(boom(),b,.9);P(boom(3,36),W("t1",3),.7)
wind=flt(flt(noise(L["d1"]-L["a1"]),220,"high"),700)*(.5+.5*np.sin(tt(L["d1"]-L["a1"])[:]*.9)**2);P(wind*env(len(wind),1.5,1.5),L["a1"],.05)
f=W("b1",5)+.35;P(flt(noise(.12),3000,"high")*np.exp(-tt(.12)*40),f,.5);k=E["b2"]+.15
P(scrape(.3),k+.08,.5,.3);P(scrape(.3),k+.4,.8,-.2);P(screech(.8),k+.5,.26);P(boom(),k+1.0,.9);P(clunk(200),L["b3"]-.2,.4);P(boom(3,38),L["b4"],.5)
a0=L["c2"]+.65;[P(scrape(.22),a0+i*(E["c2"]-.15-a0)/9,.35+.07*i,.6*(-1)**i) for i in range(9)];P(screech(),E["c2"]-.15,.28);P(boom(),E["c2"]-.15,.8)
for i in range(16):P(clink(),L["d1"]+i*.21+.05*rng.random(),.07,rng.uniform(-.6,.6))
for i in range(3):P(clunk(150),W("d1",11)+.5+i*1.047,.35)
P(clunk(70),W("d2",5)+.1,.8);P(clunk(95),W("d2",5)+.22,.5);g=W("d3b",6);P(boom(),g,.7);P(scrape(.4),g,.5)
P(scrape(.5),W("d5",5),.3,.4)
d=L["g1"]-.3-L["e1"];rain=flt(flt(noise(d),700,"high"),6500);P(rain*env(len(rain),.6,.5),L["e1"]-.15,.045,-.3);rain=flt(flt(noise(d),900,"high"),7000);P(rain*env(len(rain),.6,.5),L["e1"]-.15,.045,.3)
for i in[.15,2.0,5.2,11.7,18.2,24.1]:P(thunder(),L["e1"]+i+.12,.33,rng.uniform(-.4,.4))
P(clunk(55),OFF,1.);k=tt(1.1);P(np.sin(6.283*(160*k-60*k*k))*np.exp(-k*2.5)*.5,OFF,.35)
for i in range(4):P(scrape(.4),L["e4"]+.1+i*.42,.35+.12*i,.5*(-1)**i);P(heart(),L["e4"]+i*.42,.6)
P(heart(),OFF+.6,.6);P(clunk(70),L["e5"]-.1,.9);[P(clink(),L["e5"]+.05+i*.07,.14) for i in range(7)];P(boom(),L["e6"],.6);P(screech(),E["e6"]+.15,.2);P(boom(),E["e6"]+.15,.8)
for i in range(8):P(scrape(.22),L["f2"]-.1+i*.55,.25+.06*i,.5*(-1)**i);P(clunk(60),L["f2"]-.1+i*.55+.16,.3)
e=E["f3"]+1.15;P(screech(.6),e,.3);P(boom(3),e+.38,1.);P(clunk(60),e+.4,.9)
u=L["g1"]
while u<REV:P(heart(),u,.3+.25*(u>L["g3"]));u+=1.05 if u<L["g2"] else .8
for i in range(6):P(boom(1.2,55),W("g2",i),.35)
P(boom(3,34),W("g3",5),.7)
# the seventh angel: stone crying (thin, breathy, falling)
for i,s in enumerate([E["g4"]-.75,E["g4"]-.1,E["g4"]+.3]):
    d=.75;k=tt(d);f0=520-30*i;ph=6.283*np.cumsum(f0*(1-.22*k/d)+14*np.sin(6.283*6.5*k))/SR;x=(np.sin(ph)+.4*np.sin(2*ph)+.15*np.sin(3*ph)+.12*noise(d))*env(len(k),.12,.35);P(verb(x,2.4,.9),s,.07,.35)
P(scrape(.35),REV,.8,.4);P(screech(1.7),REV+.05,.3);P(boom(),REV,.8);P(boom(4,32),CUT,1.1)
# --- mix: voice forward, music ducked under it
v,vs=sf.read(D+"/build/voice.wav");v=np.interp(np.arange(N)/SR,np.arange(len(v))/vs,v)
v=flt(v,80,"high");v+=.35*flt(v,3000,"high");e=np.sqrt(np.maximum(flt(v**2,12),1e-9));v*=(np.maximum(e,.03)/.12)**-.45;v/=np.abs(v).max()
act=np.zeros(N)
for a,b in T["lines"].values():act[int((a-.12)*SR):int((b+.15)*SR)]=1
duck=1-.5*flt(act,3)[:,None]
music=flt(music,35,"high");ech=np.zeros_like(music);dl=int(B*.75*SR);ech[dl:]=music[:-dl][:,::-1]*.28;music+=ech
fade=np.ones(N);fade[-int(.6*SR):]=np.linspace(1,0,int(.6*SR))
mix=(music*1.5*duck+fx*.62*(1-.35*flt(act,3)[:,None]))*fade[:,None]+v[:,None]*.72;mix=np.tanh(mix*1.05);mix/=np.abs(mix).max()/.95
sf.write(D+"/build/mix.wav",mix,SR);print("mix",N/SR,"voice rms",np.sqrt((v**2).mean()),"music rms",np.sqrt((music**2).mean()))
