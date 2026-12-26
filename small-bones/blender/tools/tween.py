"""Fill in the frames between rendered key frames with RIFE (MIT, onnx).  python tween.py <model.onnx> <frames dir> <src fps> <seconds> <out.mp4> [out fps]"""
import sys,os,subprocess,numpy as np,onnxruntime as ort
from PIL import Image
M,D,F,T,O=sys.argv[1:6];F=float(F);T=float(T);R=float(sys.argv[6]) if len(sys.argv)>6 else 24
o=ort.SessionOptions();o.intra_op_num_threads=int(os.environ.get('TH','1'));o.log_severity_level=3;S=ort.InferenceSession(M,o,providers=['CPUExecutionProvider']);N=[i.name for i in S.get_inputs()]
fs=sorted(f for f in os.listdir(D) if f[0].isdigit());cache={}
def L(i):
    i=min(i,len(fs)-1)
    if i not in cache:
        a=np.asarray(Image.open(f'{D}/{fs[i]}').convert('RGB'),np.float32).transpose(2,0,1)[None]/255;h,w=a.shape[2:];cache[i]=(np.pad(a,((0,0),(0,0),(0,-h%64),(0,-w%64)),mode='edge'),h,w)
        for k in [k for k in cache if k<i-2]:del cache[k]
    return cache[i]
def mid(i,u):
    a,h,w=L(i)
    if u<.02:return a[:,:,:h,:w]
    b=L(i+1)[0];feed=dict(zip(N,(a,b,np.array([u],np.float32))));return S.run(None,feed)[0][:,:,:h,:w]
if __name__=='__main__':
    n=int(round(T*R));a,h,w=L(0);VF=os.environ.get('VF','scale=1920:1080:flags=lanczos,unsharp=5:5:0.5');p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(R),'-i','-','-vf',VF,'-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p',O],stdin=subprocess.PIPE)
    for k in range(n):x=k/R*F;i=int(x+1e-6);p.stdin.write((np.clip(mid(i,x-i)[0],0,1).transpose(1,2,0)*255+.5).astype(np.uint8).tobytes())
    p.stdin.close();sys.exit(p.wait())
