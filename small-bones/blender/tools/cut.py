"""cut.py - from rendered key frames to the finished picture.
python cut.py <episode shots.py> <rife.onnx> <frames root> <work dir> [workers]     one mp4 per shot (skips finished ones), then <work dir>/picture.mp4
Glow, edge falloff and a touch of film contrast are added here, not in the render."""
import sys,os,json,subprocess
H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H,H+'/../kit'];FPS=24
def grade(a,bloom=.55):
    import numpy as np;from scipy.ndimage import gaussian_filter as G,zoom
    h,w=a.shape[:2];s=a[:h//4*4,:w//4*4].reshape(h//4,4,w//4,4,3).mean((1,3));k=np.clip(s-.72,0,1)/.28;k=k*s;b=sum(q*np.stack([G(k[...,c],r) for c in range(3)],-1) for r,q in((2.2,.55),(7,.40),(20,.34)));b=np.stack([zoom(b[...,c],(h/b.shape[0],w/b.shape[1]),order=1) for c in range(3)],-1)[:h,:w]
    a=1-(1-a)*(1-np.clip(b*bloom,0,1));y,x=np.mgrid[-1:1:h*1j,-1:1:w*1j];v=1-.20*np.clip((x*x*.75+y*y*.75)-.35,0,2)[...,None];return np.clip(a*v,0,1)
def one(model,d,F,n,out,first=0,last=0):
    import numpy as np;os.environ['TH']='1';sys.argv=['tween',model,d,str(F),'1',out];import tween
    a,h,w=tween.L(0);p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(FPS),'-i','-','-vf','scale='+('1080:1920' if h>w else '1920:1080')+':flags=lanczos,unsharp=5:5:0.45','-c:v','libx264','-crf','14','-preset','veryfast','-threads','1','-pix_fmt','yuv420p',out+'.tmp.mp4'],stdin=subprocess.PIPE)
    for k in range(n):
        x=k/FPS*F;i=int(x+1e-6);f=grade(np.clip(tween.mid(i,x-i)[0],0,1).transpose(1,2,0).astype(np.float32))
        if first and k<first:f=f*(k/first)
        if last and n-k<=last:f=f*((n-k-1)/last)
        p.stdin.write((f*255+np.random.default_rng(k).random(f.shape[:2]+(1,))).clip(0,255).astype(np.uint8).tobytes())
    p.stdin.close();assert p.wait()==0;os.rename(out+'.tmp.mp4',out)
if __name__=='__main__':
    if sys.argv[1]=='one':one(sys.argv[2],sys.argv[3],float(sys.argv[4]),int(sys.argv[5]),sys.argv[6],int(sys.argv[7]),int(sys.argv[8]));sys.exit()
    ep,model,root,work=sys.argv[1:5];J=int(sys.argv[5]) if len(sys.argv)>5 else 4;os.makedirs(work,exist_ok=True)
    import film;from concurrent.futures import ThreadPoolExecutor
    P=film.load_ep(ep);T=[];L=[];miss=[]
    for i,(a,D,s) in enumerate(P):
        f0,f1=round(a*FPS),round((a+D)*FPS);d=f"{root}/{s['name']}";need=int(film.math.ceil(D*s['fps']))+2;got=len([f for f in os.listdir(d) if f[0].isdigit()]) if os.path.isdir(d) else 0;o=f"{work}/{s['name']}_{f1-f0}.mp4";L.append(o)
        if got<need:miss.append((s['name'],got,need));continue
        if not os.path.exists(o):T.append([sys.executable,__file__,'one',model,d,str(s['fps']),str(f1-f0),o,'8' if i==0 else '0','36' if i==len(P)-1 else '0'])
    with ThreadPoolExecutor(J) as x:
        for r,t in zip(x.map(lambda t:subprocess.run(t).returncode,T),T):print(os.path.basename(t[7]),'ok' if r==0 else 'FAILED',flush=True)
    print('not rendered yet:',miss)
    if not miss and all(map(os.path.exists,L)):open(work+'/list.txt','w').write(''.join(f"file '{os.path.abspath(o)}'\n" for o in L));subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',work+'/list.txt','-c','copy',work+'/picture.mp4'],check=True);print('picture.mp4 done')
