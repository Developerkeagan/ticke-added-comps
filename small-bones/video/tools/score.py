"""Real recordings instead of synths. from score import *; p=Score(dir); p.track(...); p.sfx(...); p.mix()
Files live in sounds/music and sounds/sfx (see sounds/CREDITS.md). Levels are in dB against a common loudness."""
import os,json,functools,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,resample_poly
SR=44100;LIB=os.path.join(os.path.dirname(os.path.abspath(__file__)),"../sounds")
db=lambda g:10**(g/20)
def flt(x,f,k="low",o=2):return sosfilt(butter(o,f,k,fs=SR,output="sos"),x,axis=0)
@functools.lru_cache(None)
def load(kind,n):
    x,r=sf.read(f"{LIB}/{kind}/{n}.ogg",always_2d=True);x=x if x.shape[1]==2 else np.repeat(x,2,1);return resample_poly(x,SR,r) if r!=SR else x
def loud(x,win=.4,q=1.):
    n=int(win*SR);m=(x**2).mean(1);
    if len(m)<=n:return np.sqrt(m.mean())+1e-6
    e=np.array([m[i:i+n].mean() for i in range(0,len(m)-n+1,n//2)]);return np.sqrt(np.quantile(e,q))+1e-6
def fade(x,a,b):
    n=len(x);a=min(n,max(1,int(a*SR)));b=min(n,max(1,int(b*SR)));x=x.copy();x[:a]*=np.sin(np.linspace(0,np.pi/2,a))[:,None]**2;x[-b:]*=np.cos(np.linspace(0,np.pi/2,b))[:,None]**2;return x
_ir=None
def room(x,wet=.3,d=2.2):
    global _ir
    n=int(d*SR);r=np.random.default_rng(4).standard_normal((n,2))*np.exp(-np.arange(n)/SR*5.5/d)[:,None];r=flt(flt(r,3800),160,"high");r/=np.sqrt((r**2).sum(0));N=len(x)+n;F=np.fft.rfft(x,N,axis=0)*np.fft.rfft(r,N,axis=0);y=np.fft.irfft(F,N,axis=0);y[:len(x)]+=0;o=np.zeros((N,2));o[:len(x)]=x*(1-wet*.4);return o+y*wet
class Score:
    def __init__(s,d,tail=2.4):
        s.d=d;t=open(d+"/timing.js").read();T=s.T=json.loads(t[t.index("{"):t.rindex("}")+1]);s.end=T["end"]+tail;s.N=int(s.end*SR);s.L={k:v[0] for k,v in T["lines"].items()};s.E={k:v[1] for k,v in T["lines"].items()};s.music=np.zeros((s.N,2));s.fx=np.zeros((s.N,2));s.log=[]
    def W(s,id,n):return [w for w in s.T["words"] if w[3]==id][n][0]
    def put(s,b,x,t):
        i=int(t*SR)
        if i<0:x=x[-i:];i=0
        if i<s.N:x=x[:s.N-i];b[i:i+len(x)]+=x
    def track(s,n,a,b,off=0,g=-8,fi=1.5,fo=2.5,q=.9,wet=0):
        "music from time a to b, starting off seconds into the piece"
        x=load("music",n)[int(off*SR):int((off+b-a)*SR)];x=x/loud(x,1.,q)*.1*db(g);x=fade(x,fi,fo);s.put(s.music,room(x,wet) if wet else x,a);s.log.append((a,b,n,len(x)/SR))
    def sfx(s,n,t,g=-6,start=0,dur=None,fi=.008,fo=.12,rate=1,pan=0,lo=None,hi=None,wet=0,loop=False):
        x=load("sfx",n)[int(start*SR):];need=None if dur is None else int(dur*SR*rate)
        if need and len(x)<need and loop:
            k=min(len(x)//4,int(.4*SR));y=x
            while len(y)<need:z=fade(x,k/SR,.001);y=np.concatenate([y[:-k],y[-k:]*np.cos(np.linspace(0,np.pi/2,k))[:,None]**2+z[:k],z[k:]])
            x=y
        if need:x=x[:need]
        if rate!=1:
            i=np.arange(0,len(x)-1,rate);j=i.astype(int);f=(i-j)[:,None];x=x[j]*(1-f)+x[np.minimum(j+1,len(x)-1)]*f
        if hi:x=flt(x,hi,"high")
        if lo:x=flt(x,lo)
        x=x/loud(x,.25)*.1*db(g);x=fade(x,fi,fo)
        if pan:x=np.stack([x.mean(1)*np.sqrt((1-pan)),x.mean(1)*np.sqrt((1+pan))],1)
        s.put(s.fx,room(x,wet) if wet else x,t)
    def bed(s,n,a,b,g=-22,fi=.35,fo=.45,**k):s.sfx(n,a,g,dur=b-a,fi=fi,fo=fo,loop=True,**k)
    def mix(s,cut=None):
        v,sr=sf.read(s.d+"/build/voice.wav");v=v if v.ndim==1 else v.mean(1);v=resample_poly(v,SR,sr) if sr!=SR else v
        v=np.pad(v,(0,max(0,s.N-len(v))))[:s.N];v=flt(v,75,"high");v=v+.22*flt(v,3200,"high",1);v/=np.sqrt((v[np.abs(v)>.01]**2).mean());v=np.tanh(v*.62)/.62*.15
        e=np.clip(sosfiltfilt(butter(1,1.1,fs=SR,output="sos"),np.minimum(np.abs(v),.2)),0,1);duck=1/(1+e*13);fd=.4+.6*duck
        mu=s.music-.35*(flt(s.music,900,"high",1)-flt(s.music,3600,"high",1))*(1-duck)[:,None]
        o=mu*duck[:,None]+1.35*s.fx*fd[:,None]+v[:,None]
        s.stem={"voice":v,"music":mu*duck[:,None],"fx":1.35*s.fx*fd[:,None]}
        if cut:
            i=int(cut*SR);r=np.exp(-np.arange(s.N-i)/SR*3.0);o[i:]*=r[:,None]
        o=np.tanh(o*1.75)*.73;o[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None];sf.write(s.d+"/build/mix.wav",o,SR);print("mix",round(s.end,2),"s peak",round(float(np.abs(o).max()),2));s.out=o
