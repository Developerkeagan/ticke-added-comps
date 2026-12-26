"""plain.py - finished frames straight to picture: no softening, no glow.
python plain.py <episode dir> <frames root> <work dir> [workers] [root made by inbetween.py]"""
import sys,os,json,subprocess,re,math
from concurrent.futures import ThreadPoolExecutor
ep,root,work=sys.argv[1:4];J=int(sys.argv[4]) if len(sys.argv)>4 else 4;I=sys.argv[5] if len(sys.argv)>5 else None;os.makedirs(work,exist_ok=True);C=json.load(open(ep+'/cuts.json'));F=dict(re.findall(r"^@shot\('(\w+)','[^']+',([AK])",open(ep+'/shots.py').read(),re.M));N=list(C);T=[];L=[];miss=[]
for i,n in enumerate(N):
    a,d=C[n];f0,f1=round(a*24),round((a+d)*24);k=24 if F[n]=='A' else 12;fr=f'{root}/{n}'
    if k==12 and I:k=24;fr=f'{I}/{n}'
    need=math.ceil((f1-f0)/24*k);got=len([x for x in os.listdir(fr) if x[0].isdigit()]) if os.path.isdir(fr) else 0;o=f'{work}/{n}_{f1-f0}.mp4';L.append(o)
    if got<need:miss.append((n,got,need));continue
    if os.path.exists(o):continue
    vf='fps=24,format=yuv420p'+(',fade=in:0:8' if i==0 else '')+(f',fade=out:{f1-f0-36}:36' if i==len(N)-1 else '');T.append((n,['ffmpeg','-y','-loglevel','error','-framerate',str(k),'-i',fr+'/%05d.jpg','-vf',vf,'-frames:v',str(f1-f0),'-c:v','libx264','-crf','14','-preset','fast','-threads','1',o+'.t.mp4'],o))
def go(q):
    r=subprocess.run(q[1]).returncode
    if r==0:os.rename(q[2]+'.t.mp4',q[2])
    return q[0],r
with ThreadPoolExecutor(J) as x:
    for n,r in x.map(go,T):print(n,'ok' if r==0 else 'FAILED',flush=True)
print('not rendered yet:',miss)
if not miss:
    open(work+'/list.txt','w').write(''.join(f"file '{os.path.abspath(o)}'\n" for o in L));subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',work+'/list.txt','-c','copy',work+'/picture.mp4'],check=True);print('picture.mp4 done')
