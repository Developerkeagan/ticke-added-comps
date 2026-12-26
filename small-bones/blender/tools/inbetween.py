"""inbetween.py - the calm scenes are rendered at 12 a second; this makes the picture half way between each two real ones, so the whole film moves at 24.
film.py also renders a small true picture at each half-way moment (g#####.jpg): edges come from that, detail from the sharp neighbours. Following motion without it tears around moving edges.
python inbetween.py <episode dir> <frames root> <out root> [workers] [shots...]   (needs opencv-python-headless)"""
import cv2,numpy as np,sys,os,re,glob
from multiprocessing import Pool
cv2.setNumThreads(1)
def flow(a,b):
    d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);d.setFinestScale(1);d.setPatchSize(12);d.setPatchStride(4);d.setVariationalRefinementIterations(12);d.setVariationalRefinementAlpha(45);g=lambda x:cv2.cvtColor(x,cv2.COLOR_BGR2GRAY);return d.calc(g(a),g(b),None)
def mid(a,b,g):
    """a, b: sharp neighbours. g: the small true picture between them. First follow a to b and meet half way: right nearly everywhere, and keeps fine detail.
    Then hold it against g. Only where an edge is plainly wrong, ask g's own pixels where they came from; and where nothing fits (something just uncovered) show g itself"""
    h,w=a.shape[:2];G=cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC);Y,X=np.mgrid[:h,:w].astype('f4');lo=lambda x:cv2.resize(cv2.resize(x,(w//2,h//2),interpolation=cv2.INTER_AREA),(w,h),interpolation=cv2.INTER_CUBIC)
    W=lambda im,f:cv2.remap(im,X+f[...,0],Y+f[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);err=lambda q:cv2.GaussianBlur(np.abs(lo(q).astype('f4')-G).max(2),(0,0),2)
    def pick(p,q):
        d=err(p)-err(q);k=np.where(np.abs(d)<4,.5,(d<0).astype('f4')).astype('f4');k=cv2.GaussianBlur(k,(0,0),1.5)[...,None];return np.clip(p*k+q*(1-k),0,255).astype('u1')
    p=W(a,flow(a,b)*-.5);q=W(b,flow(b,a)*-.5);A=pick(p.astype('f4'),q.astype('f4'));odd=cv2.GaussianBlur(np.abs(p.astype('f4')-q).max(2),(0,0),2)>9;B=pick(W(a,flow(G,lo(a))).astype('f4'),W(b,flow(G,lo(b))).astype('f4'));ea,eb=err(A),err(B);soft=lambda m:cv2.GaussianBlur(cv2.dilate(m.astype('f4'),np.ones((5,5))),(0,0),1.5)[...,None]
    k=soft((ea>14)&(ea-eb>7)&odd);o=A*(1-k)+B*k;z=soft(np.minimum(ea,eb)>22)*(k>.02);o=o*(1-z)+G*z
    return np.clip(o,0,255).astype('u1'),100*float((k>.5).mean())
def one(q):
    n,i,f,g,o=q;a=f'{o}/{2*i:05d}.jpg';b=f'{o}/{2*i+1:05d}.jpg'
    if not os.path.exists(a):os.symlink(os.path.abspath(f),a)
    if g is None or os.path.exists(b):return n,i,0
    gd=f[:-9]+'g'+f[-9:]
    if not os.path.exists(gd):return n,i,-1
    m,e=mid(cv2.imread(f),cv2.imread(g),cv2.imread(gd));cv2.imwrite(b+'.t.jpg',m,[cv2.IMWRITE_JPEG_QUALITY,97]);os.rename(b+'.t.jpg',b);return n,i,e
if __name__=='__main__':
    ep,root,out=sys.argv[1:4];J=int(sys.argv[4]) if len(sys.argv)>4 else 2;only=sys.argv[5:];K=[n for n,k in re.findall(r"^@shot\('(\w+)','[^']+',([AK])",open(ep+'/shots.py').read(),re.M) if k=='K' and (not only or n in only)];T=[]
    for n in K:
        F=sorted(glob.glob(f'{root}/{n}/[0-9]*.jpg'));os.makedirs(f'{out}/{n}',exist_ok=True);T+=[(n,i,f,F[i+1] if i+1<len(F) else None,f'{out}/{n}') for i,f in enumerate(F)]
    R={}
    with Pool(J) as p:
        for n,i,e in p.imap_unordered(one,T):R.setdefault(n,[]).append((e,i))
    for n in K:
        if R.get(n):print(n,len(R[n]),'edges put right with the small picture, most %.2f%% at %d'%max(R[n]),'MISSING %d'%sum(e<0 for e,_ in R[n]) if any(e<0 for e,_ in R[n]) else '')
