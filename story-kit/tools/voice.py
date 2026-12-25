"""Narration + word timing.  python3 voice.py <story_dir> <kokoro_model_dir>
Writes <story>/build/voice.wav and <story>/timing.js. Lines are voiced in parallel and cached in build/lines, so only changed lines are redone.
Optional "say":{"Name":"spoken spelling"} in script.json; captions keep the real spelling."""
import sys,json,os,re,hashlib,difflib,numpy as np,soundfile as sf
from multiprocessing import get_context
norm=lambda s:re.sub(r"[^a-z0-9]","",s.lower())
def work(a):
    st,md,S,jobs=a
    import onnxruntime as ort
    from kokoro_onnx import Kokoro
    from faster_whisper import WhisperModel
    o=ort.SessionOptions();o.intra_op_num_threads=1;o.inter_op_num_threads=1
    k=Kokoro.from_session(ort.InferenceSession(f"{md}/kokoro-v1.0.onnx",o,providers=["CPUExecutionProvider"]),f"{md}/voices-v1.0.bin"); w=WhisperModel("base.en",compute_type="int8",cpu_threads=1)
    for text,f in jobs:
        say=text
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
        s=[got.get(i, float(np.interp(i,[-.01]+ks+[len(tw)],[0]+[got[q] for q in ks]+[d]))) if ks else est[i] for i in range(len(tw))]
        for i in range(1,len(s)): s[i]=max(s[i],s[i-1]+.06)
        np.savez(f,x=x,s=s,heard=" ".join(q.word.strip() for q in hw))
if __name__=="__main__":
    st,md=sys.argv[1:3]; S=json.load(open(f"{st}/script.json")); os.makedirs(f"{st}/build/lines",exist_ok=True)
    def key(t):
        for q,z in S.get("say",{}).items(): t=t.replace(q,"~"+z)
        return f"{st}/build/lines/"+hashlib.md5(json.dumps([t,S["voice"],S["speed"]]).encode()).hexdigest()[:12]+".npz"
    todo=[(l[1],key(l[1])) for l in S["lines"] if not os.path.exists(key(l[1]))]; n=max(1,min(4,os.cpu_count()-1,len(todo)))
    if todo:
        with get_context("spawn").Pool(n) as p: p.map(work,[(st,md,S,todo[i::n]) for i in range(n)])
    sr=24000; out=[np.zeros(int(sr*.35))]; t=.35; L={}; words=[]
    for id,text,pause in S["lines"]:
        z=np.load(key(text)); x=z["x"]; s=z["s"]; d=len(x)/sr; tw=text.split()
        for i,q in enumerate(tw): words.append([round(t+float(s[i]),3),round(t+(float(s[i+1]) if i+1<len(tw) else d),3),q,id])
        L[id]=[round(t,3),round(t+d,3)]; out+=[x,np.zeros(int(sr*pause))]; t+=d+pause
        if norm(text)!=norm(str(z["heard"])): print("heard",id,":",z["heard"])
    v=np.concatenate(out); sf.write(f"{st}/build/voice.wav",v,sr)
    open(f"{st}/timing.js","w").write("window.TIMING="+json.dumps({"lines":L,"words":words,"end":round(len(v)/sr,3)})+";\n"); print(len(v)/sr); print(L)
