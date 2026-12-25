"""Shared instruments and sound effects (all synthesised here, nothing sampled) plus the final voice mix."""
import json,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
SR=44100;rng=np.random.default_rng(7);hz=lambda m:440*2**((m-69)/12)
tt=lambda d:np.arange(int(d*SR))/SR
saw=lambda f,t,p=0:2*((f*t+p)%1)-1
noise=lambda d:rng.normal(0,1,int(d*SR))
def flt(x,f,k="low",o=2):return sosfilt(butter(o,f,k,fs=SR,output="sos"),x,axis=0)
def env(n,a,r):
    e=np.ones(n);a=min(n,int(a*SR));r=min(n,int(r*SR));e[:a]=np.linspace(0,1,a);e[n-r:]*=np.linspace(1,0,r);return e
def verb(x,d=2.5,g=.35):
    ir=noise(d)*np.exp(-tt(d)*6.4/d);ir/=np.sqrt((ir**2).sum());return np.concatenate([x,np.zeros(len(ir)-1)])+g*fftconvolve(x,ir)
class Part:
    def __init__(s,d,tail=2.4):
        s.d=d;T=s.T=json.loads(open(d+"/timing.js").read()[len("window.TIMING="):].rstrip().rstrip(";"));s.end=T["end"]+tail;s.N=int(s.end*SR);s.L={k:v[0] for k,v in T["lines"].items()};s.E={k:v[1] for k,v in T["lines"].items()};s.music=np.zeros((s.N,2));s.fx=np.zeros((s.N,2))
    def W(s,id,n):return [w for w in s.T["words"] if w[3]==id][n][0]
    def put(s,b,x,t,g=1,pan=0):
        i=int(t*SR)
        if i<0:x=x[-i:];i=0
        if i>=s.N:return
        x=x[:s.N-i];b[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2);b[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)
    def m(s,x,t,g=1,p=0):s.put(s.music,x,t,g,p)
    def f(s,x,t,g=1,p=0):s.put(s.fx,x,t,g,p)
    def mix(s,cut=None):
        v,sr=sf.read(s.d+"/build/voice.wav");v=v if v.ndim==1 else v.mean(1);v=resample_poly(v,SR,sr) if sr!=SR else v
        v=np.pad(v,(0,max(0,s.N-len(v))))[:s.N];v=flt(v,75,"high");v=v+.22*flt(v,3200,"high",1);v/=np.sqrt((v[np.abs(v)>.01]**2).mean());v=np.tanh(v*.62)/.62*.15
        e=flt(np.abs(v),4);duck=1/(1+np.clip(e,0,1)*11);o=s.music*duck[:,None]*1.0+s.fx*(.45+.55*duck)[:,None]+v[:,None]*1.0
        if cut:
            i=int(cut*SR);r=np.exp(-np.arange(s.N-i)/SR*2.2);o[i:]*=r[:,None]
        o=np.tanh(o*1.45)*.86;o[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None];sf.write(s.d+"/build/mix.wav",o,SR);print("mix",round(s.end,2),"s peak",round(float(np.abs(o).max()),2))
# instruments
def pluck(m,cut=1400):
    t=tt(.45);f=hz(m);x=(saw(f,t)+saw(f*1.006,t,.3)+.6*np.sign(np.sin(6.283*f/2*t)))*np.exp(-t*6.5);return flt(x,cut)*env(len(x),.004,.05)
def pad(ms,d,c=650,a=1.1):
    t=tt(d);x=sum(saw(hz(m)*q,t,rng.random()) for m in ms for q in(.996,1.004));return flt(x,c,o=3)*env(len(x),a,min(1.4,d*.4))
def choir(ms,d):
    t=tt(d);x=sum(sum(np.sin(6.283*hz(m)*k*t*(1+.0+0)+2.2*np.sin(6.283*(4.6+.2*k)*t+m))/k for k in(1,2,3)) for m in ms);return verb(x*env(len(x),1.3,1.6),3,.6)
def bass(m,d):
    t=tt(d);f=hz(m-12);x=saw(f,t)+saw(f*1.008,t)+1.4*np.sin(6.283*f*t);return flt(x,240)*env(len(x),.02,.2)
def bell(m,d=2.8):
    t=tt(d);f=hz(m);return(np.sin(6.283*f*t)+.4*np.sin(6.283*f*2.76*t)*np.exp(-t*4)+.2*np.sin(6.283*f*5.4*t)*np.exp(-t*9))*np.exp(-t*1.8)
def braam(m=26,d=3.2):
    t=tt(d);x=sum(saw(hz(n)*q,t,rng.random()) for n in(m,m+12,m+19) for q in(.99,1,1.011));c=flt(x,900,o=3)*np.exp(-t*2.2)+flt(x,300)*.8;return verb(np.tanh(c*.5)*env(len(t),.03,1.6),2.6,.35)
def tick(f=2600):
    t=tt(.05);return np.sin(6.283*f*t)*np.exp(-t*120)
# effects
def boom(d=2.4,f=40):
    k=tt(d);return verb(np.sin(6.283*(f*k+30*(1-np.exp(-k*9))/9))*np.exp(-k*2)+.3*flt(noise(d),180)*np.exp(-k*5),2,.3)
def whoosh(d=1.,f0=300,f1=2600):
    n=noise(d);k=tt(d)/d;x=sum(flt(n,[lo,lo*1.8],"band")*np.exp(-((k-c)*4.5)**2) for lo,c in zip(np.geomspace(f0,f1,6),np.linspace(.15,.85,6)));return x*env(len(x),d*.4,d*.4)
def riser(d,m=38):
    k=tt(d);u=k/d;x=sum(np.sin(6.283*np.cumsum(hz(m+i*7+12*u**2))/SR) for i in range(3))*.3+flt(noise(d),3000)*.25*u**2;return x*u**1.6*env(len(x),.05,.03)
def engine(d,f=52):
    k=tt(d);return(flt(noise(d),420,o=3)*2.4+.5*saw(f,k)*(.7+.3*np.sin(6.283*17*k)))*env(len(k),d*.25,d*.5)
def beam():
    k=tt(.7);return np.tanh((np.sin(6.283*(900*k-520*k**2))+.6*saw(140,k)+.4*noise(.7))*np.exp(-k*5))
def wind(d):
    k=tt(d);x=flt(flt(noise(d),180,"high"),700,o=2);return x*(.6+.4*np.sin(6.283*.23*k+1))*env(len(k),.7,.9)
def crackle(d):
    x=flt(noise(d),500)*.25;[x.__setitem__(slice(i,i+300),x[i:i+300]+rng.normal(0,1,len(x[i:i+300]))*np.exp(-np.arange(len(x[i:i+300]))/50)) for i in rng.integers(0,len(x),int(d*26))];return x*env(len(x),.15,.3)
def servo(d=.5,f=420):
    k=tt(d);return(np.sin(6.283*(f*k+70*k**2))*.5+.3*saw(f/2,k))*env(len(k),.04,.1)
def clank(f=310):
    k=tt(.9);return verb(sum(np.sin(6.283*f*q*k)*np.exp(-k*(7+3*i)) for i,q in enumerate([1,1.52,2.31,3.77,5.1]))*.4+noise(.9)*np.exp(-k*90)*.5,2.2,.5)
def cheer(d):
    x=sum(flt(noise(d),[a,b],"band")*(.6+.4*np.sin(6.283*r*tt(d)+i)) for i,(a,b,r) in enumerate([(500,900,2.1),(900,1500,3.3),(1700,2600,1.4)]))
    for _ in range(int(d*30)):
        f=rng.uniform(260,620);q=rng.uniform(.25,.6);k=tt(q);s=(saw(f,k*(1+.12*np.sin(k*7)))*env(len(k),.08,.15));i=rng.integers(0,max(1,len(x)-len(k)));x[i:i+len(k)]+=flt(s,1900)*.4
    for _ in range(int(d*150)):
        i=rng.integers(0,len(x)-400);x[i:i+400]+=noise(.0091)[:400]*np.exp(-np.arange(400)/60)*.5
    return verb(x*env(len(x),.12,.5),1.2,.3)
def zap(d=.35):
    k=tt(d);return flt(noise(d),1500,"high")*(rng.random(len(k))>.6)*np.exp(-k*9)+.4*saw(100,k)*np.exp(-k*12)
def weld(d):
    k=tt(d);g=np.repeat(rng.random(int(d*28)+1)>.35,SR//28+1)[:len(k)];return flt(noise(d),2200,"high")*g*env(len(k),.02,.1)
def hum(d,f=55,rise=0):
    k=tt(d);ph=6.283*np.cumsum(f*2**(rise*(k/d)))/SR;return(np.sin(ph)+.5*np.sin(2*ph)+.3*np.sin(3.01*ph)+.15*np.sin(5.02*ph))*env(len(k),.3,.3)
def step():
    k=tt(.35);return np.sin(6.283*(52*k+5*(1-np.exp(-k*40))/2))*np.exp(-k*14)+.25*flt(noise(.35),900)*np.exp(-k*30)
def heart():
    x=np.zeros(int(.6*SR));k=tt(.25);b=np.sin(6.283*48*k)*np.exp(-k*16);x[:len(b)]+=b;j=int(.24*SR);x[j:j+len(b)]+=b*.7;return x
def scribble(d):return flt(noise(d),3000,"high")*(np.sin(6.283*7*tt(d))>.0)*env(int(d*SR),.02,.05)
