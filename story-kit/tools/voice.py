"""Narration + word timing.  python3 voice.py <story_dir> <kokoro_model_dir>
Writes <story>/build/voice.wav and <story>/timing.js"""
import sys,json,os,re,subprocess,difflib,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from faster_whisper import WhisperModel
st,md=sys.argv[1:3]; S=json.load(open(f"{st}/script.json")); os.makedirs(f"{st}/build",exist_ok=True)
k=Kokoro(f"{md}/kokoro-v1.0.onnx",f"{md}/voices-v1.0.bin"); w=WhisperModel("base.en",compute_type="int8")
norm=lambda s:re.sub(r"[^a-z0-9]","",s.lower())
out=[np.zeros(int(24000*.35))]; t=.35; L={}; words=[]
for id,text,pause in S["lines"]:
    say=text  # optional "say":{"Name":"spoken spelling"} in script.json; captions keep the real spelling
    for q,z in S.get("say",{}).items(): say=say.replace(q,z)
    x,sr=k.create(say,voice=S["voice"],speed=S["speed"],lang="en-us")
    nz=np.where(np.abs(x)>.01)[0]; x=x[max(0,nz[0]-480):nz[-1]+1400]; d=len(x)/sr
    a=np.interp(np.arange(0,d,1/16000),np.arange(len(x))/sr,x).astype(np.float32)
    hw=[q for s in w.transcribe(a,word_timestamps=True)[0] for q in s.words]
    tw=text.split(); n=[max(1,len(norm(q)))+(3 if q[-1] in ".,?" else 0) for q in tw]; c=np.cumsum([0]+n)/sum(n)*d
    est=[float(c[i]) for i in range(len(tw))]; got={}
    for m in difflib.SequenceMatcher(None,[norm(q) for q in tw],[norm(q.word) for q in hw],autojunk=False).get_matching_blocks():
        for j in range(m.size): got[m.a+j]=float(hw[m.b+j].start)
    ks=sorted(got)
    st_=[got.get(i, float(np.interp(i,[-.01]+ks+[len(tw)],[0]+[got[q] for q in ks]+[d]))) if ks else est[i] for i in range(len(tw))]
    for i in range(1,len(st_)): st_[i]=max(st_[i],st_[i-1]+.06)
    for i,q in enumerate(tw): words.append([round(t+st_[i],3),round(t+(st_[i+1] if i+1<len(tw) else d),3),q,id])
    L[id]=[round(t,3),round(t+d,3)]; out+=[x,np.zeros(int(sr*pause))]; t+=d+pause
v=np.concatenate(out); sf.write(f"{st}/build/voice.wav",v,24000)
open(f"{st}/timing.js","w").write("window.TIMING="+json.dumps({"lines":L,"words":words,"end":round(len(v)/24000,3)})+";\n")
print(len(v)/24000); print(L)
