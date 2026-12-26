"""film.py - shoots an episode. Each @shot(name, at, fps) builds a scene and returns update(t,T); frames land in $SB_OUT/<shot>/#####.jpg.
python film.py <episode shots.py> <shot> [still u | bench]    Finished frames are skipped, so a stopped render just carries on."""
from mars import *
import time,json,sys
OUT=os.environ.get('SB_OUT','out');W_,H_=map(int,os.environ.get('SB_SIZE','1280x720').split('x'));SHOTS={}
def shot(name,at,fps=4,spp=2,exp=0,bloom=.12,**k):
    def d(f):SHOTS[name]=dict(f=f,name=name,at=at,fps=fps,spp=spp,exp=exp,bloom=bloom,**k);return f
    return d
def setup(spp,exp=0,w=W_,h=H_,threads=1):
    s=bpy.context.scene;r=s.render;r.engine='CYCLES';c=s.cycles;c.samples=spp;c.use_adaptive_sampling=False;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.denoising_prefilter='FAST'
    c.max_bounces=3;c.diffuse_bounces=1;c.glossy_bounces=2;c.transmission_bounces=3;c.transparent_max_bounces=48;c.volume_bounces=0;c.sample_clamp_indirect=4;c.sample_clamp_direct=12;c.caustics_reflective=c.caustics_refractive=False;c.seed=7;c.use_animated_seed=False;c.blur_glossy=1
    r.threads_mode='FIXED';r.threads=threads;r.use_persistent_data=True;r.resolution_x=w;r.resolution_y=h;r.image_settings.file_format='JPEG';r.image_settings.quality=96;s.view_settings.view_transform='AgX'
    try:s.view_settings.look='AgX - Medium High Contrast'
    except Exception:pass
    s.view_settings.exposure=exp
_c={}
def look(o,at,roll=0):
    q=(V(at)-o.location).to_track_quat('-Z','Y');o.rotation_euler=(q@Euler((0,0,roll)).to_quaternion()).to_euler();return o
def ease(u):u=max(0,min(1,u));return u*u*(3-2*u)
def mix(a,b,u):return tuple(x+(y-x)*u for x,y in zip(a,b))
def dolly(a,b,p,q=None,lens=40,lens2=None,focus=None,f=2.8,shake=0,e=True):
    "camera from a to b, watching p (to q). returns mover(u,t)"
    o=cam(a,p,lens,focus if focus else p,f);q=q or p;lens2=lens2 or lens
    def mv(u,t=0):
        k=ease(u) if e else u;o.location=V(mix(a,b,k))+V((noise.noise(V((t*1.1,0,1))),noise.noise(V((t*1.1,5,1))),noise.noise(V((t*1.3,9,1)))))*(.012+shake);look(o,mix(p,q,k),noise.noise(V((t*.8,3,3)))*(.004+shake*.12));o.data.lens=lens+(lens2-lens)*k;o.data.dof.focus_distance=(V(focus or mix(p,q,k))-o.location).length
    mv.o=o;mv(0);return mv
def shoot(S,T,mode=None,u=None,start=0,end=None):
    t0=time.time();reset('#000',0);s=bpy.context.scene;bpy.ops.preferences.addon_enable(module='io_scene_gltf2');up=S['f'](T);print('built',S['name'],round(time.time()-t0),flush=True);d=f"{OUT}/{S['name']}";os.makedirs(d,exist_ok=True)
    if mode=='still':
        setup(S['spp'] if len(sys.argv)<6 else int(sys.argv[5]),S['exp'],W_*3//4,H_*3//4);up(u*T,T);s.render.filepath=f"{OUT}/still_{S['name']}_{u}.jpg";bpy.ops.render.render(write_still=True);print('still',round(time.time()-t0));return
    setup(S['spp'],S['exp']);n=int(math.ceil(T*S['fps']))+2;R=range(n) if mode!='bench' else range(0,4)
    if end:R=range(start,min(end,n))
    st=getattr(up,'stateful',False)
    for i in R:
        f=f"{d}/{i:05d}.jpg"
        if os.path.exists(f) and mode!='bench':
            if st:up(i/S['fps'],T)
            continue
        t1=time.time();up(i/S['fps'],T);s.render.filepath=f"{d}/tmp{os.getpid()}.jpg";bpy.ops.render.render(write_still=True);os.rename(f"{d}/tmp{os.getpid()}.jpg",f) if mode!='bench' else None;print('frame',S['name'],i,n,round(time.time()-t1,1),flush=True)
    if S['fps']==12 and mode!='bench':   # calm scenes: a small true picture at each half-way moment, which tools/inbetween.py fills with the detail of its two sharp neighbours
        setup(3,S['exp'],W_//2,H_//2)
        for i in R:
            f=f"{d}/g{i:05d}.jpg"
            if i+1>=n or os.path.exists(f) and not st:continue
            t1=time.time();up((i+.5)/12,T);s.render.filepath=f"{d}/tmp{os.getpid()}.jpg";bpy.ops.render.render(write_still=True);os.rename(f"{d}/tmp{os.getpid()}.jpg",f);print('between',S['name'],i,n,round(time.time()-t1,1),flush=True)
def spans(tim,shots):
    "when each shot starts and how long it lasts. at='line' or 'line+1.5' (seconds after it starts) or 'line~1' (after it ends)"
    L=tim['lines'];E_=tim['total'];o=[]
    for s in shots.values():
        a=s['at'];m=re.match(r'(\w+?)([+~-][\d.]+)?$',a);l,x=m[1],m[2]
        t=0 if l=='start' else L[l][0];t+=0 if not x else (float(x) if x[0] in '+-' else L[l][1]-t+float(x[1:]));o.append([t,s])
    o.sort(key=lambda q:q[0]);return [(a,(o[i+1][0] if i+1<len(o) else E_)-a,s) for i,(a,s) in enumerate(o)]
import re,importlib.util
def load_ep(p):
    sys.modules.setdefault('film',sys.modules['__main__'] if __name__=='__main__' else sys.modules[__name__]);sp=importlib.util.spec_from_file_location('ep',p);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);d=os.path.dirname(os.path.abspath(p));tm=json.loads(open(d+'/timing.js').read().split('=',1)[1].rstrip('; \n'));tm['total']=(tm.get('end') or 0)+2.4 if tm.get('end') else max(v[1] for v in tm['lines'].values())+tm.get('tail',5);return spans(tm,SHOTS)
if __name__=='__main__':
    P=load_ep(sys.argv[1]);n=sys.argv[2];m=sys.argv[3] if len(sys.argv)>3 else None
    for a,T,s in P:
        if s['name']==n:shoot(s,T,m,float(sys.argv[4]) if m=='still' else None,*((int(sys.argv[4]),int(sys.argv[5])) if m=='seg' else (0,None)))
