"""Small Bones, episode 2: from "I told you a lie" to the wreck. Each shot is a scene of its own."""
import importlib.util
from act import *
import film
_s=dict(film.SHOTS);_p=importlib.util.spec_from_file_location('ep1',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../01/shots.py'));E1=importlib.util.module_from_spec(_p);_p.loader.exec_module(E1);film.SHOTS.clear();film.SHOTS.update(_s)
for _n in 'being stage carry paper desk gates entry lair SHIP FIST windows eye Lasers field town city shed CAN RED station Gun SZ'.split():globals()[_n]=getattr(E1,_n)
_dl=dolly
def dolly(*a,**k):
    "everything sharp: no lens blur anywhere"
    m=_dl(*a,**k);m.o.data.dof.use_dof=False;return m
A,K=24,12     # frames a second: anyone who walks or runs, and quiet faces
def key(z,x=0,y=0,k=1,warm='#ffe6c8',cool='#9cc4ff',r=.7):
    "a face lit like a portrait: soft warm key, cool edge"
    area((x-.9*r,y-1.3*r,z+.45),(x,y,z-.1),.55,34*k*r,warm);area((x+1.0*r,y+.75*r,z+.35),(x,y,z-.1),.5,48*k*r,cool);area((x+1.2*r,y-1.2*r,z-.1),(x,y,z-.1),.8,7*k*r,cool)
def suited(n,**k):return who(n) if 0 else person(PP[n][0] if n in PP else n,**{**(PP[n][1] if n in PP else {}),'wear':SUIT,**k})
def beasts(ids,r=10.3,z=1.35,sp=2.1,seed=1,h=1,face_=(0,0)):
    "a front row of those who have bones and move them"
    O=[];n=len(ids)
    for i,k in enumerate(ids):a=PI/2+(i-(n-1)/2)*-sp/r;O.append(Beast(k,SZ.get(k,2.1)*h,(r*C(a),r*S(a),z),a-PI/2,seed+i,pace=.8))
    return O
def dock(H,g,k=1):
    "what is behind the doors: a long ribbed tunnel, lit, instead of bare space"
    [setattr(o,'location',(0,0,-9000)) for o in list(bpy.data.objects) if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('dawn')]
    y=-(H['R0']+3*H['dr']);W=pm('dk','metal_plate_02',.2,'#7a8294',.6,.25,rough=.45,metal=.6);L=em('dkl','#ffd9a0',9);L2=em('dkb','#a8d8ff',7);box(16,70,.3,'#556',(0,y-35,-.16),m=pm('dkf','metal_plate_02',.16,'#5a6274',.6,.25,rough=.42,metal=.5),bev=0)
    for s in(-1,1):box(.4,70,9,'#556',(s*8,y-35,4.4),m=W,bev=0)
    box(16.4,70,.4,'#556',(0,y-35,9),m=W,bev=0);box(16,.3,9,'#556',(0,y-60,4.4),m=W,bev=0)
    for i in range(12):
        yy=y-3-i*5;[box(.7,.8,8.8,'#445',(s*7.6,yy,4.4),m=W,bev=.05) for s in(-1,1)];box(15.6,.8,.7,'#445',(0,yy,8.6),m=W,bev=.05);[box(.10,.12,6.5,'#fff',(s*7.2,yy+.42,4.2),m=L if i%2 else L2,bev=0) for s in(-1,1)]
        if i%3==0:area((0,yy,8),(0,yy-1,0),5,900*k,'#ffe4c0' if i%2 else '#bcd8ff')
def gate(n=4,open_=1,light=1):
    starworld(.4);H=hall(n);g=gates(H);dock(H,g,light);area((-7,-6,8),(0,-12,1),3,1500*light,'#ffd8b0');area((7,-6,8),(0,-12,1),3,1500*light,'#a8c8ff')
    for l in bpy.data.lights:
        if l.type=='AREA' and abs(l.size-7)<.01:l.energy=0
    g(open_);return H,g
def floor_():
    "the middle of the hall, every race on the tiers"
    starworld(.5);H=hall(5);A_=audience(H,FL,60,3,(0,4));area((-6,-5,7),(0,0,1),3,900,'#ffd8b0');area((6,3,7),(0,0,1),3,900,'#a8c8ff');return H,A_
@shot('a01','start',K,12)
def a01(T):
    "I told you a lie: he looks straight at us"
    starworld(.5);H=hall(5);D=suited('tunde');z=D.h;P=Player(D,'137_28',(0,-3,0),0,3,1,walk=False,mouthPress=.2);h=Helmet(D);key(z,0,-3,.8);mv=dolly((.22,-4.02,z-.06),(.12,-3.86,z-.07),(0,-3.0,z-.105),lens=46,focus=(0,-3.1,z-.07),f=5)
    def up(t,T):P(t,look=mv.o.location,talk=0,browInnerUp=.35+.2*ss(.6,1.6,t),mouthFrown=.15,mouthDimple=.25*ss(1.4,2.3,t));h();mv(t/T,t)
    return up
@shot('a02','a02-.3',K,10)
def a02(T):
    "the hall, the Speaker, Dolores: the story as it was told"
    Q=stage(46,host=True,sold=False);D=Q['D'];carry(D,Q['b']);area((0,-1.6,4.6),(0,2.6,2.2),1.2,420,'#ffe8cc');mv=dolly((-2.6,-6.4,1.5),(-1.7,-5.6,1.7),(.1,2.0,2.0),lens=24)
    def up(t,T):Q['A'](t);Q['S'](t,look=.2*math.sin(t*.9),nod=.12*math.sin(t*1.7));Q['a'](t,pitch=-.12);mv(t/T,t)
    return up
@shot('a03','a02+4.6',K,10)
def a03(T):
    "they laugh, each in its own way"
    starworld(.5);H=hall(5);B=beasts(['40280435','9a49e336','01323e4b'],seed=3);A_=audience(H,FL[:9],26,4,(1,5));r=10.3;area((-3.2,r-5,4.8),(0,r,2.6),1.2,330,'#cfe0ff');area((3.8,r-3.4,3.6),(0,r,2.6),1,210,'#ffc890');mv=dolly((-1.0,r-5.0,2.7),(.5,r-4.3,2.9),(0,r,2.7),lens=30)
    def up(t,T):[b(t,1.4) for b in B];A_(t,1.6);mv(t/T,t)
    return up
@shot('a04','a03-.4',A,10)
def a04(T):
    "the doors open and the five hundred come in"
    H,g=gate();R=Ranks(9,8,-19.6,start=.3,dy=1.6);d=dusty(120,(12,14,7),(0,-12,3.5),r=.008,es=3);mv=dolly((.8,-9.4,1.0),(.3,-8.6,1.6),(0,-18,1.9),lens=26,shake=.004)
    def up(t,T):g(.35+.65*ease(t/2.0));[setattr(l,'energy',0) for l in bpy.data.lights if l.type=='AREA' and abs(l.size-7)<.01];R(t);d(t);mv(t/T,t)
    return up
@shot('a05','a03+4.2',A,10)
def a05(T):
    "boots, all together"
    H,A_=floor_();R=Ranks(4,6,-3.6,start=.6,seed=5);mv=dolly((-1.9,1.9,.30),(-1.4,2.3,.36),(.4,-2.6,.62),lens=32,shake=.006)
    def up(t,T):R(t);A_(t,.3);mv(t/T,t)
    return up
@shot('a06','a03+7.3',A,10)
def a06(T):
    "down the line to the ninth row, on the left"
    H,A_=floor_();R=Ranks(7,5,2.6,start=.5,odd=(3,4),dy=1.45);mv=dolly((5.6,4.4,2.7),(5.2,1.6,1.8),(0,0,1.0),(2.2,.6,1.0),lens=28)
    def up(t,T):R(t);A_(t,.3);mv(t/T,t)
    return up
@shot('a07','a04-.2',A,10)
def a07(T):
    "out of step"
    H,A_=floor_();R=Ranks(4,4,.6,start=2.2,odd=(1,3),dy=1.5);mv=dolly((5.6,-.6,.95),(5.4,1.0,.95),(1.6,-1.2,.85),(1.6,.6,.85),lens=34)
    def up(t,T):R(t);A_(t,.3);mv(t/T,t)
    return up
@shot('a08','a05-.3',K,12)
def a08(T):
    "My name is Tunde Bello"
    starworld(.5);H=hall(5);A_=audience(H,FL,44,3,(0,3));D=suited('tunde');z=D.h;P=Player(D,'77_02',(0,-2,0),0,1,1,walk=False,browInnerUp=.4);h=Helmet(D,1.10);key(z,0,-2,.7);mv=dolly((-1.5,-4.1,z+.12),(-.62,-3.35,z-.02),(0,-2,z-.16),lens=38)
    def up(t,T):P(t,look=(.6*math.sin(t*.9),-6,z+.2),mouthPress=.3*ss(2,3,t));h();A_(t,.3);mv(t/T,t)
    return up
@shot('a09','a05+3.9',K,12)
def a09(T):
    "inside the helmet, trying not to be sick"
    starworld(.5);H=hall(5);A_=audience(H,FL,44,3,(0,3));D=suited('tunde');z=D.h;P=Player(D,'77_02',(0,-2,0),0,3,1,walk=False);h=Helmet(D,1.10);key(z,0,-2,.6);mv=dolly((.34,-2.98,z-.07),(.22,-2.86,z-.08),(0,-2,z-.115),lens=46)
    def up(t,T):k=max(0,math.sin((t-.5)*2.1))*ss(.2,.8,t);P(t,look=(0,-6,z-.35+.3*k),cheekPuff=.75*k,mouthPress=.55*k,mouthFrown=.35,browInnerUp=.7,eyeSquint=.45*k,eyeWide=.25*(1-k),noseSneer=.3*k);h();A_(t,.3);mv(t/T,t)
    return up
@shot('a10','a06-.3',K,12)
def a10(T):
    "they weren't soldiers"
    starworld(.5);H=hall(5);A_=audience(H,FL,44,3,(0,3));Q=[]
    for i,(n,x,y,c,s) in enumerate((('worker',-.80,-1.6,'82_08',.5),('girl',.0,-2.0,'77_02',2.0),('worker3',.80,-1.65,'77_02',4))):D=suited(n);p=Player(D,c,(x,y,0),0,s,i,walk=False,browInnerUp=.45,eyeWide=.2);Q.append((p,Helmet(D,1.08)))
    area((-1.4,-3.8,2.6),(0,-1.8,1.5),.8,90,'#ffe6c8');area((1.8,-.8,2.4),(0,-1.8,1.5),.8,90,'#9cc4ff');mv=dolly((-.8,-4.5,1.62),(.5,-4.3,1.58),(0,-1.8,1.48),lens=38)
    def up(t,T):
        for i,(p,h) in enumerate(Q):p(t,look=(1.2-1.2*i+1.6*math.sin(t*.8+i),-7,2.4),mouthPress=.2,mouthFrown=.2);h()
        A_(t,.3);mv(t/T,t)
    return up
@shot('a11','a07-.3',K,10)
def a11(T):
    "one ambassador. five hundred of us"
    H,g=gate(5);A_=audience(H,FL,60,3);R=Ranks(14,9,-1.6,start=1,dy=1.25,dx=1.2);R(0);D=who('dolores');D.stand();D.rig.location=(0,.4,0);D.rig.rotation_euler=(0,0,PI);a=Act(D,4);mv=dolly((-2.4,7.4,8.6),(-1.0,5.4,6.6),(0,-7,.4),lens=24)
    def up(t,T):A_(t,.3);R.o.hide_render=True;a(t);mv(t/T,t)
    return up
@shot('a12','a07+3.4',K,10)
def a12(T):
    "the rows go quiet"
    starworld(.5);H=hall(5);B=beasts(['a812fc8b','40280435','3edb23ec'],seed=6);[setattr(B[2],'r',(B[2].r[0],B[2].r[0]+(B[2].r[1]-B[2].r[0])*.3))];A_=audience(H,FL[:9],26,8,(1,5));r=10.3;area((-3.2,r-5,4.8),(0,r,2.6),1.2,330,'#cfe0ff');area((3.8,r-3.4,3.6),(0,r,2.6),1,210,'#ffc890');mv=dolly((1.2,r-4.7,2.4),(.5,r-4.2,2.5),(0,r,2.5),lens=32)
    def up(t,T):[b(t,.6) for b in B];A_(t,.2);mv(t/T,t)
    return up
@shot('a13','a08-.2',K,12)
def a13(T):
    "Dolores's handbag"
    Q=stage(0,host=False,sold=False);D=Q['D'];carry(D,Q['b']);area((1.0,-1.2,1.6),(.2,-2.7,.5),.5,46,'#fff0dc');area((-1.2,-3.4,1.5),(.2,-2.7,.5),.6,50,'#8fb8ff');b=Q['b'];mv=dolly((-.95,-.95,.85),(-.62,-1.35,.72),(-.22,-2.5,.52),lens=46,focus=(-.24,-2.5,.5),f=4)
    def up(t,T):Q['a'](t);b.rotation_euler.x=.05*math.sin(t*1.9);mv(t/T,t)
    return up
@shot('a14','a09-.3',K,12)
def a14(T):
    "the list, line after line"
    Q=stage(0,host=False,sold=False);D=Q['D'];p=paper(1,.004);z=D.h;P0=V((0,-2.18,1.20));p.location=P0;p.rotation_euler=(-1.05,0,PI);area((-.7,-3.3,1.9),tuple(P0),.4,26,'#fff0dc');area((.9,-1.4,1.7),tuple(P0),.5,24,'#8fb8ff');a=Q['a'];mv=dolly((.34,-2.42,1.62),(.16,-2.40,1.52),tuple(P0),lens=34)
    for q,s in(('l',1),('r',-1)):D.hand(q,(s*.115,-.40,1.12),dirn=(-s*.25,-.7,.6));D.curl(q,.35,.5)
    def up(t,T):a(t,pitch=.35);p.location=P0+V((0,0,.004*math.sin(t*1.7)));mv(t/T,t)
    return up
@shot('a15','a09+3.0',K,10)
def a15(T):
    "five hundred of us, one for each"
    H,g=gate(5);R=Ranks(14,9,-1.6,start=1,dy=1.25,dx=1.2);R(0);A_=audience(H,FL,50,5);mv=dolly((-5.2,-1.2,1.7),(-3.4,-3.4,1.9),(1.5,-9.5,1.3),lens=26)
    def up(t,T):A_(t,.3);mv(t/T,t)
    return up
@shot('a16','a09+6.2',K,12)
def a16(T):
    "you had to stand there and listen"
    starworld(.5);H=hall(5);A_=audience(H,FL,44,3,(0,3));Q=[]
    for i,(n,x,c,s) in enumerate((('tunde',0,'77_02',1),('worker',-.95,'82_08',.4),('worker2',-1.9,'77_02',3.5),('worker3',-2.85,'82_08',.9))):D=suited(n);Q.append((Player(D,c,(x,-2,0),0,s,i,walk=False,browInnerUp=.4,mouthPress=.3),Helmet(D,1.08)))
    z=Q[0][0].H.h;area((1.6,-3.6,2.4),(0,-2,1.5),.8,60,'#ffe6c8');area((.9,-.7,2.4),(-.5,-2,1.5),.8,90,'#9cc4ff');area((-3,-4,2.6),(-2,-2,1.5),.8,60,'#ffe6c8');mv=dolly((1.25,-3.1,z-.02),(1.0,-3.25,z-.04),(-.35,-2,z-.14),lens=36)
    def up(t,T):
        for i,(p,h) in enumerate(Q):p(t,look=(.3*math.sin(t+i),-8,2.6),mouthFrown=.25);h()
        A_(t,.3);mv(t/T,t)
    return up
@shot('a17','a10-.2',K,12)
def a17(T):
    "I built number forty"
    starworld(.5);H=hall(5);A_=audience(H,FL,44,3,(0,3));D=suited('tunde');z=D.h;P=Player(D,'77_02',(0,-2,0),0,5,1,walk=False);h=Helmet(D,1.1);key(z,0,-2,.6);mv=dolly((-.42,-2.98,z-.05),(-.28,-2.88,z-.06),(0,-2,z-.115),lens=46)
    def up(t,T):P(t,look=(-.3,-7,z+.35),mouthSmile=.30*ss(.5,1.3,t),browInnerUp=.3,eyeWide=.15);h();A_(t,.3);mv(t/T,t)
    return up
@shot('a18','a11-.2',K,10)
def a18(T):
    "they laughed at that one too"
    starworld(.5);H=hall(5);B=beasts(['9a49e336','a812fc8b','01323e4b','40280435'],seed=11,sp=1.9);A_=audience(H,FL,40,14,(1,5));r=10.3;area((-3.2,r-5,4.8),(0,r,2.6),1.2,330,'#ffc890');area((3.8,r-3.4,3.6),(0,r,2.6),1,260,'#9cc4ff');mv=dolly((-1.4,r-6.2,1.5),(-.4,r-5.2,1.6),(0,r,2.7),lens=26)
    def up(t,T):[b(t,1.6) for b in B];A_(t,2.4);mv(t/T,t)
    return up
# ============ THE NIGHT OF THE BATTLE
ART=os.path.join(os.path.dirname(os.path.abspath(__file__)),'art/')
def pic(f,w,h,loc,rot=(0,0,0),es=1.6,lit=False):
    "a picture on a screen (glows) or on paper (lit)"
    m,t,b=shader('pic'+f);n=nd(t,'ShaderNodeTexImage');n.image=bpy.data.images.load(ART+f,check_existing=True);L=t.links.new
    if lit:L(n.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.9
    else:L(n.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=es;b.inputs['Base Color'].default_value=(.01,.01,.012,1);b.inputs['Roughness'].default_value=.25
    me=bpy.data.meshes.new('pic');me.from_pydata([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[],[(0,1,2,3)]);u=me.uv_layers.new();[setattr(u.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))];me.materials.append(m);o=link(bpy.data.objects.new('pic',me));o.location=loc;o.rotation_euler=rot;return o
def screen(loc,w=.52,h=.32,rot=0,col='#3a8ac8',seed=1,stand=True):
    "a monitor full of numbers"
    R=link(bpy.data.objects.new('scr',None));K=pbr('bz','#15171b',.4,.8);O=[box(w+.03,.03,h+.03,'#111',(0,.018,0),m=K,bev=.004),box(w,.004,h,'#fff',(0,0,0),m=em('sg'+col[1:],col,.7),bev=0)];g=np.random.default_rng(seed);k=em('dt','#d8f0ff',4)
    for i in range(16):
        x=-w*.46
        while x<w*.40:q=.01+.07*g.random();O.append(box(q,.003,.006,'#fff',(x+q/2,-.004,h*(.44-.055*i)),m=k,bev=0));x+=q+.015+.05*g.random()
    if stand:O+=[box(.04,.03,.16,'#111',(0,.04,-h/2-.06),m=K,bev=.004),box(.2,.14,.012,'#111',(0,.04,-h/2-.14),m=K,bev=.003)]
    for o in O:o.parent=R
    R.location=loc;R.rotation_euler=(0,0,rot);return R
def faraway(n=700,y=(380,640),x=(-420,420),z=(-6,14),seed=2,col='#ffcf90'):
    "the lights of a town on the horizon"
    g=np.random.default_rng(seed);V_=[];F=[]
    for i in range(n):a,b,c=g.uniform(*x),g.uniform(*y),g.uniform(*z)*g.random();d=(.0007+.0009*g.random())*math.hypot(a,b);k=len(V_);V_+=[(a+d*C(q),b,c+d*S(q)) for q in np.linspace(0,2*PI,8)[:-1]];F.append(tuple(range(k,k+7)))
    return obj('town',V_,F,em('tl',col,9),None,0)
def hill(st=1.0,can=(70,170,-6),rot=.35,flood=1,tents=1,lights=True):
    "the hill outside Antofagasta: real ground, the cannon behind, still hot"
    M=night(st,ridge=False,rocks_=150);c=None
    if can:
        p=proto(CAN,165);c=inst(p,can,rot);park(p);x,y,z=can;area((x-90,y-110,z+10),(x,y,z+76),16,7e5*flood,'#ffc88a');area((x+95,y-80,z+12),(x,y,z+86),16,5e5*flood,'#ffb070');area((x-60,y+120,z+116),(x,y,z+96),24,9e5*flood,'#7fa8ff')
    if lights:faraway()
    if tents:
        cl=clothm('canvas','#7a7458');L=em('tlamp','#ffd8a0',14)
        for i,(x,y) in enumerate(((-13,19),(-20,24),(17,30),(-9,34),(27,40))):
            h=M.h(x,y);V_=[(x+a*2.2,y+b*3.0,h+c*2.5) for b in(-1,1) for a,c in((-1,0),(-1,.55),(0,1),(1,.55),(1,0))];obj('tent',V_,[(0,1,6,5),(1,2,7,6),(2,3,8,7),(3,4,9,8),(0,1,2,3,4),(5,6,7,8,9)],cl,None,0);sphere(.07,L,(x+1.6,y-3.3,h+2.1),16);point((x+1.6,y-3.4,h+2.0),45,'#ffd0a0',.07)
    return M,c
def iron(p):
    "black iron, scorched, with fire showing through the cracks on the burning side"
    if p.get('iron'):return p
    p['iron']=1;P=points([p]);lo,hi=P.min(0),P.max(0);sp=float(max(hi-lo))
    for m in {x for x in p.data.materials if x}:
        regrade_m(m,sat=.22,val=.42,tint='#a08c80');t=m.node_tree;L=t.links.new
        for b in [n for n in t.nodes if n.type=='BSDF_PRINCIPLED']:
            if not b.inputs['Base Color'].links:q=b.inputs['Base Color'].default_value;y=sum(q[:3])/3;b.inputs['Base Color'].default_value=(.05+.30*y,.045+.27*y,.042+.25*y,1)
            if not b.inputs['Emission Strength'].links:b.inputs['Emission Color'].default_value=(1,.25,.06,1)
            b.inputs['Metallic'].default_value=.65 if not b.inputs['Metallic'].links else b.inputs['Metallic'].default_value
            if not b.inputs['Roughness'].links:b.inputs['Roughness'].default_value=.48
            tc=nd(t,'ShaderNodeTexCoord');n=nd(t,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=9/sp;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.68;L(tc.outputs['Object'],n.inputs['Vector'])
            def M(op,a,c,d=None,cl=False):
                q=nd(t,'ShaderNodeMath',operation=op);q.use_clamp=cl
                for k,v in enumerate((a,c,d)):
                    if v is None:continue
                    if isinstance(v,(int,float)):q.inputs[k].default_value=v
                    else:L(v,q.inputs[k])
                return q.outputs[0]
            v=M('ABSOLUTE',M('SUBTRACT',n.outputs[0],.5),0);crack=M('SUBTRACT',1,M('MULTIPLY',v,60),cl=True);sx=nd(t,'ShaderNodeSeparateXYZ');L(tc.outputs['Object'],sx.inputs[0]);side=M('MULTIPLY_ADD',M('SUBTRACT',sx.outputs[0],float((lo[0]+hi[0])/2)),2.6/sp,.35,True);n2=nd(t,'ShaderNodeTexNoise');n2.inputs['Scale'].default_value=2.6/sp;n2.inputs['Detail'].default_value=2;L(tc.outputs['Object'],n2.inputs['Vector']);patch=M('MULTIPLY',M('SUBTRACT',n2.outputs[0],.50),7,cl=True);w=M('MULTIPLY',M('MULTIPLY',M('POWER',crack,2),side),patch)
            E=b.inputs['Emission Strength'];C_=b.inputs['Emission Color'];old=E.links[0].from_socket if E.links else None
            mx=nd(t,'ShaderNodeMix',data_type='RGBA');L(w,mx.inputs[0]);mx.inputs[6].default_value=tuple(C_.default_value);mx.inputs[7].default_value=(1,.13,.015,1);L(mx.outputs[2],C_);L(M('ADD',M('MULTIPLY',w,2.6),M('MULTIPLY',old,.16) if old else 0),E)
    return p
class Wreck:
    "the last ship: burning along one side, coming down. path(t)->(place, turn)"
    def __init__(s,path,k=60,seed=3,fire=1,smoke=1,B=None,n=46,glow_=1):
        s.path=path;s.B=B or Booms(seed);p=iron(SHIP(3));s.o=inst(p,(0,0,0),0,k);s.k=k;at=lambda q:lambda t:s.pt(t,q);s.P=[]
        if fire:s.P=[Plume(s.B,at(q),int(n*a),r*k,L_,(.10*k,.16*k,.62*k),1,.55,seed+i,2.6,1.15*fire) for i,(q,a,r,L_) in enumerate((((.45,.5,.45),.55,.13,1.7),((.85,-.1,.0),.45,.09,1.4),((1.15,.5,-.3),.35,.07,1.2),((.1,.95,.3),.40,.10,1.5)))]
        if smoke:s.P.append(Plume(s.B,at((.5,.6,.9)),n,.20*k,5.0,(.14*k,.30*k,.62*k),0,.7,seed+9,3.4))
        s.l=[point((0,0,0),5e3*k*k*.12*glow_,'#ff7a30',.25*k),point((0,0,0),5e3*k*k*.05*glow_,'#ff9a50',.2*k)]
    def pt(s,t,q):p,r=s.path(t);return V(p)+Euler(r).to_matrix()@(V(q)*s.k)
    def __call__(s,t):
        p,r=s.path(t);s.o.location=p;s.o.rotation_euler=r;[q(t) for q in s.P];f=.75+.35*noise.noise(V((t*6,1,0)))
        for l,q in zip(s.l,((1.2,.2,.7),(.9,-1.2,-.6))):l.location=s.pt(t,q)
        s.l[0].data.energy=190*s.k*s.k*f;s.l[1].data.energy=80*s.k*s.k*f
def cig(H,mouth=True):
    "a cigarette between the lips"
    O=[cyl((.012,-.096,-.094),(.030,-.154,-.103),.0038,.0038,12,'#eee',mat('cigp','#e8e2d4',rough=.9)),cyl((.030,-.154,-.103),(.0318,-.160,-.1039),.0037,.0034,12,'#e63',em('cige','#ff6a20',14))];return OnHead(H,O)
def wisp(P,t,src,n=9,k=1):
    "smoke curling off a point"
    P([(V(src)+V((.03*math.sin(u*7+t)*u,.05*u,.30*u)),u,.055*k) for u in [((t*.33+i/n)%1) for i in range(n)]])
def mug(loc=(0,0,0)):
    K=pbr('mug','#3a5a6a',.42,.35,.5,'#c8c0b0',scale=18);O=[cyl((0,0,0),(0,0,.085),.040,.041,32,'#456',K,0,False),cyl((0,0,.001),(0,0,.004),.040,.040,32,'#456',K),cyl((0,0,.066),(0,0,.067),.038,.038,32,'#210',mat('coffee','#1a0d06',rough=.08)),tube([(.040+.028*S(a),0,.043+.027*C(a)) for a in np.linspace(.15,PI-.15,16)],.0045,8,'#456',K)];R=link(bpy.data.objects.new('mug',None))
    for o in O:o.parent=R
    R.location=loc;return R
def onground(M,x,y):return (x,y,M.h(x,y))
def lamp(P,at,e,col='#ff8a48',s=3):l=area(P,at,s,e,col);l.data['e']=e;return l
def flick(l,t,a=.45):l.data.energy=l.data['e']*(1+a*noise.noise(V((t*5,l.location.x,0))))
def wrench():
    K=pbr('wr','#8a8d92',.3,1,.7,'#d8dce0',scale=14);R=link(bpy.data.objects.new('wr',None));O=[box(.026,.012,.30,'#999',(0,0,.03),m=K,bev=.004),cyl((0,-.008,-.13),(0,.008,-.13),.028,.028,24,'#999',K,.002),box(.022,.018,.05,'#999',(-.022,0,.205),m=K,bev=.004),box(.022,.018,.05,'#999',(.022,0,.205),m=K,bev=.004),box(.066,.018,.03,'#999',(0,0,.175),m=K,bev=.004)]
    for o in O:o.parent=R
    return R
def hold(H,R,q='r',off=(0,-.02,-.09),tilt=(0,0,0)):
    "keep a thing in the fist"
    H.PM={};B=H._pm('hand_'+q);W=Matrix.Translation(H.rig.location)@H.rig.rotation_euler.to_matrix().to_4x4()@B;R.matrix_world=W@Matrix.Translation(V((0,.085,0)))@Euler(tilt).to_matrix().to_4x4()
@shot('b01','a12-.3',K,10)
def b01(T):
    "how we got there: the sky over Earth after the battle"
    starworld();E,o,c=earth(30,(0,0,-33),(.9,-.3,.25),rot=3.0);p=FIST(3);g=np.random.default_rng(3);O=[]
    for i in range(16):O.append((inst(p,tuple(V((g.uniform(-15,15),g.uniform(4,34),g.uniform(-.5,7)))),tuple(g.uniform(0,6,3)),g.uniform(.5,1.4)),V(g.normal(0,.05,3))))
    O+=[(a,b) for a,b in rocks(90,V((10,10,3)),(.02,.32),4,tint='#5a5450')];b=[(q,q.rotation_euler.copy(),v) for q,v in O];B=Booms(4);[B.fire(.4+1.3*i,(g.uniform(-9,9),g.uniform(6,20),g.uniform(1,5)),g.uniform(.4,.9)) for i in range(4)];mv=dolly((-3,-13,3.4),(-.5,-12,3.0),(0,8,2.6),lens=28)
    def up(t,T):B(t);[setattr(q,'rotation_euler',(r.x+v.x*t,r.y+v.y*t,r.z+v.z*t)) for q,r,v in b];mv(t/T,t)
    return up
@shot('b02','a12+5.2',K,10)
def b02(T):
    "one ship was left, and it was starting to fall"
    starworld();E,o,c=earth(30,(0,8,-34),(.9,-.3,.25),rot=3.0);W=Wreck(lambda t:((-1.4+.35*t,2-.2*t,1.6-.22*t),(.25+.03*t,.35+.10*t,.5+.02*t)),1.0,n=40);mv=dolly((-3.8,-7.6,2.2),(-2.2,-7.0,1.5),(-.6,2,.9),(.4,2,.2),lens=32)
    def up(t,T):W(t);mv(t/T,t)
    return up
@shot('b03','a13-.3',K,10)
def b03(T):
    "and there was somebody inside"
    starworld();W=Wreck(lambda t:((0,3.0,0),(.25+.02*t,.35+.05*t,.5)),2.2,n=36);sun((-1,.6,-.4),3,'#ffd8b0');mv=dolly((-3.0,-9,1.5),(-1.0,-1.9,.55),(0,3,.2),lens=34)
    def up(t,T):W(t);mv(t/T,t)
    return up
def tentset():
    "inside the headquarters tent"
    M=night(.6,ridge=False,rocks_=20);cl=clothm('canvas','#8a8264');g=[[(3.0*math.sin(a)*(1+.02*math.sin(y*3)),y,.02+2.75*max(0,math.cos(a))**.75+.03*math.sin(y*2.2+a*5)) for a in np.linspace(-PI/2,PI/2,33)] for y in np.linspace(-1.5,4.6,26)];v=[p for r in g for p in r];obj('canvas',v,[(i*33+j,i*33+j+1,(i+1)*33+j+1,(i+1)*33+j) for i in range(25) for j in range(32)],cl,None,2);bk=[(0,4.6,.0)]+g[-1];obj('back',bk,[(0,j+1,j+2) for j in range(32)],cl,None,0);box(6.4,6.6,.06,'#555',(0,1.5,-.0),m=pm('tfl','concrete_floor_worn_001',.4,'#8a8068',.7),bev=0)
    K=pbr('pole','#4a4c50',.4,.8,.5);[tube([(2.95*math.sin(a),y,.02+2.70*max(0,math.cos(a))**.75) for a in np.linspace(-PI/2,PI/2,25)],.022,8,'#444',K) for y in(-1.4,.6,2.6,4.5)];d=pm('tdesk','dark_wood',.9,'#a08468',.7,.8)
    for x,y,w in((0,-.62,1.7),(-1.9,1.9,1.5),(1.8,2.6,1.6)):box(w,.62,.04,'#654',(x,y,.74),m=d,bev=.004);[cyl((x+a,y+b,0),(x+a,y+b,.72),.016,.016,8,'#444',K) for a in(-w/2+.06,w/2-.06) for b in(-.26,.26)]
    for i,(x,y,r,c) in enumerate(((-.62,-.52,.35,'#2a6a9a'),(.62,-.52,-.35,'#9a4a2a'),(-2.2,1.95,PI*.15,'#2a8a6a'),(-1.6,1.95,-.1,'#2a6a9a'),(1.6,2.7,.1,'#2a6a9a'),(2.2,2.7,-.3,'#9a4a2a'))):screen((x,y,1.09),rot=r+(PI if y<0 else 0),col=c,seed=i)
    L=em('bulb','#ffe0a8',30);[(sphere(.035,L,(x,y,2.25),16),cyl((x,y,2.28),(x,y,2.72),.004,.004,6,'#111',K),point((x,y,2.2),120,'#ffd8a8',.05)) for x,y in((-.9,.7),(1.1,2.4))];return M
@shot('b04','b01-.3',K,12)
def b04(T):
    "I was in a tent in Chile, with a headset on"
    tentset();H=seat(who('tunde'),0,.05,0);a=Act(H,1,dict(browInnerUp=.3));h=headset(H);[(H.hand(q,(s*.22,-.42,.76-H.sitz+.03),dirn=(-s*.3,-1,-.1)),H.curl(q,.4)) for q,s in(('l',1),('r',-1))];w=Player('worker','18_08',(-1.5,2.75,.03),.3,2,3,walk=False);x=Player('girl','77_02',(1.3,3.4,.03),-.4,1,4,walk=False);z=H.h+H.sitz;area((0,-.9,1.15),(0,0,z-.1),.5,9,'#7fc0ff');area((-1.2,-1.6,2.1),(0,0,z-.2),.6,34,'#ffe4c0');mv=dolly((-.95,-2.5,1.75),(-.30,-1.85,1.52),(0,.4,1.18),lens=30)
    def up(t,T):a(t,yaw=.45*math.sin(t*.8),pitch=.10,eyeWide=.2,mouthPress=.2);h();w(t,talk=1);x(t);mv(t/T,t)
    return up
@shot('b05','b01+3.6',K,12)
def b05(T):
    "no business being there at all"
    tentset();H=seat(who('tunde'),0,.05,0);a=Act(H,1,dict(browInnerUp=.5));h=headset(H);[(H.hand(q,(s*.22,-.42,.76-H.sitz+.03),dirn=(-s*.3,-1,-.1)),H.curl(q,.4)) for q,s in(('l',1),('r',-1))];w=Player('worker','104_02',(-1.1,3.9,.03),.4,1,3);z=H.h+H.sitz;key(z,0,.05,.45);mv=dolly((.55,-1.00,z-.02),(.38,-.86,z-.04),(0,0,z-.12),lens=42)
    def up(t,T):a(t,yaw=.5*math.sin(t*1.1+.6),pitch=.06,eyeWide=.3,mouthPress=.35*ss(1.2,2,t));h();w(t);mv(t/T,t)
    return up
def kitchen(lit=1):
    "his mother's kitchen, Lagos, late"
    hdri('small_empty_room_3',.16*lit,0);W=pm('kwall','concrete_wall_008',.5,'#7ac0a8',2.4,.55,rough=.7);F=pm('kfl','concrete_floor_worn_001',.5,'#a87a5a',1.4,.6);T=pm('ktab','dark_wood',.9,'#c8a078',1.5,.8,rough=.45);D=pbr('kmet','#9a9c9e',.35,.9,.5)
    box(4.6,4.6,.1,'#754',(0,.8,-.05),m=F,bev=0);box(.1,3.7,2.8,'#5a8',(-2.2,.8,1.4),m=W,bev=0);box(.1,4.6,2.8,'#5a8',(2.2,.8,1.4),m=W,bev=0);box(1.35,.1,2.8,'#5a8',(-1.52,2.6,1.4),m=W,bev=0);box(2.05,.1,2.8,'#5a8',(1.17,2.6,1.4),m=W,bev=0);box(1.1,.1,1.0,'#5a8',(-.35,2.6,.5),m=W,bev=0);box(1.1,.1,.6,'#5a8',(-.35,2.6,2.5),m=W,bev=0);box(4.6,4.6,.1,'#cba',(0,.8,2.85),m=pm('kceil','concrete_wall_008',.4,'#c8b8a0',1.2,.4),bev=0)
    [box(1.14,.05,.05,'#efe',(-.35,2.54,z),m=mat('kfr','#d8d4c4',rough=.5),bev=.005) for z in(1.0,1.6,2.2)];[box(.05,.05,1.2,'#efe',(x,2.54,1.6),m=bpy.data.materials['kfr'],bev=.005) for x in(-.9,-.35,.2)];faraway(220,(40,160),(-60,40),(-8,9),5)
    box(1.5,.85,.045,'#865',(0,-.55,.74),m=T,bev=.008);[box(.06,.06,.72,'#543',(x,y,.36),m=T,bev=.006) for x in(-.68,.68) for y in(-.90,-.2)]
    box(1.9,.6,.88,'#776',(1.15,2.2,.44),m=pm('kcab','dark_wood',.7,'#7a9a94',1.1,.8),bev=.01);box(1.95,.64,.04,'#999',(1.15,2.2,.90),m=D,bev=.005);[cyl((x,2.15,.92),(x,2.15,h),r,r*.96,32,'#999',D,.004) for x,h,r in((.75,1.10,.13),(1.45,1.16,.12))];fl=em('gas','#4a90ff',8);[cyl((.75+.07*C(a),2.15+.07*S(a),.905),(.75+.07*C(a),2.15+.07*S(a),.925),.006,.001,6,'#48f',fl) for a in np.linspace(0,6.28,14)]
    box(1.4,.26,.035,'#865',(1.2,2.42,1.72),m=T,bev=.004);g=np.random.default_rng(5);[cyl((.65+.16*i,2.40,1.74),(.65+.16*i,2.40,1.74+g.uniform(.10,.22)),.045,.042,24,'#fff',mat('jar%d'%i,['#c8502a','#e0b040','#3a7a5a','#d8d0c0','#8a3a3a','#4a6a9a','#c89a5a'][i],rough=.3,coat=.6),.004) for i in range(7)]
    L=em('kb','#fff0c8',26);sphere(.045,L,(.1,.1,2.32),24);cyl((.1,.1,2.36),(.1,.1,2.8),.004,.004,6,'#111',D);point((.1,.1,2.25),190*lit,'#ffe0b0',.06);return T,D
def generator(loc,k=1,rot=0):
    R=link(bpy.data.objects.new('gen',None));Y=pbr('geny','#c8a02a',.4,.3,.6,'#8a8a88',scale=8);K=pbr('genk','#22242a',.45,.6,.5);O=[box(.34,.26,.20,'#c93',(0,0,.24),m=K,bev=.02),box(.36,.28,.13,'#c93',(0,0,.42),m=Y,bev=.035),cyl((.05,0,.48),(.05,0,.51),.03,.03,20,'#222',K),cyl((-.19,0,.26),(-.27,0,.26),.085,.085,28,'#222',K,.004),cyl((.17,.05,.26),(.25,.05,.26),.05,.05,20,'#666',K),box(.10,.02,.09,'#ddd',(.06,-.135,.26),m=mat('gpan','#d8d4c8',rough=.5),bev=.003)]+[tube([(s*.23,-.17,.08),(s*.23,-.17,.52),(s*.23,.17,.52),(s*.23,.17,.08),(s*.23,-.17,.08)],.014,8,'#222',K) for s in(-1,1)]+[tube([(-.23,y,z),(.23,y,z)],.014,8,'#222',K) for y in(-.17,.17) for z in(.08,.52)]
    for o in O:o.parent=R
    R.location=loc;R.rotation_euler=(0,0,rot);R.scale=(k,)*3;return R
def laptop(loc,img='blueprint.png',es=1.5,rot=0):
    K=pbr('lap','#3a3d42',.45,.5,.4);R=link(bpy.data.objects.new('lap',None));k=mat('keys','#101114',rough=.6);O=[box(.34,.235,.016,'#333',(0,0,.008),m=K,bev=.004),box(.34,.008,.225,'#333',(0,.150,.118),(-.26,0,0),m=K,bev=.003)]+[box(.019,.017,.004,'#111',(-.135+.0225*i,.045-.021*j,.018),m=k,bev=.001) for i in range(13) for j in range(4)]
    p=pic(img,.318,.199,(0,.1435,.119),(PI/2-.26,0,0),es)
    for o in O+[p]:o.parent=R
    R.location=loc;R.rotation_euler=(0,0,rot);return R
@shot('b06','b02-.3',K,12)
def b06(T):
    "the whole world had opened that drawing"
    kitchen(.8);H=seat(who('tunde'),0,.12,0);a=Act(H,2,dict(browInnerUp=.15));L=laptop((0,-.42,.763),rot=PI);[(H.hand(q,(s*.13,-.40,.80-H.sitz),dirn=(-s*.2,-1,-.12)),H.curl(q,.45)) for q,s in(('l',1),('r',-1))];m=Player('worker2','62_01',(.95,1.72,0),PI,1,5,walk=False);z=H.h+H.sitz;area((0,-.60,1.0),(0,0,z-.1),.28,2.6,'#bfdcff');area((-1.0,-.9,1.9),(0,0,z-.2),.5,22,'#ffd8a8');S_=dust('#d8d4cc',9,lum=.5,thick=.10);mv=dolly((-1.25,-2.55,1.62),(-.72,-2.05,1.45),(.15,.5,1.10),lens=26)
    def up(t,T):a(t,yaw=.05,pitch=.28,browDown=.25*ss(2,3,t));m(t);wisp(S_,t,(.75,2.15,1.12),9,2.2);[H.hand(q,(s*.13+.01*math.sin(t*9+s),-.40,.80-H.sitz+.012*max(0,math.sin(t*11+s*2))),dirn=(-s*.2,-1,-.12)) for q,s in(('l',1),('r',-1))];mv(t/T,t)
    return up
@shot('b07','b02+4.2',K,10)
def b07(T):
    "the drawing of the cannon"
    kitchen(.25);laptop((0,-.42,.763),rot=0,es=2.4);mv=dolly((.10,-.92,1.02),(.02,-.70,.93),(0,-.28,.885),lens=36)
    def up(t,T):mv(t/T,t)
    return up
@shot('b08','b02+7.1',K,12)
def b08(T):
    "generators since I was nine"
    T_,D=kitchen(.7);G=generator((-.12,-.55,.70),.92,.3);H=seat(who('tunde'),0,.25,0);a=Act(H,2);R=wrench();z=H.h+H.sitz;area((-.8,-1.2,1.9),(0,-.3,1.1),.4,22,'#ffe0b0');S_=sparks((-.14,-.62,1.16),24,4,sp=1.0,r=.0025);mv=dolly((.80,-1.75,1.52),(.52,-1.55,1.42),(-.05,-.2,1.12),lens=34)
    def up(t,T):H.hand('r',(-.16+.03*math.sin(t*6),-.52,1.16-H.sitz+.03*math.sin(t*6+1)),dirn=(.3,-1,-.5));H.curl('r',.95,.6);H.hand('l',(.18,-.55,1.12-H.sitz),dirn=(-.6,-1,-.3));H.curl('l',.6);hold(H,R,'r',tilt=(.4,0,0));a(t,yaw=-.12,pitch=.40,mouthPress=.3,browDown=.3);S_(t,1 if t%1.4<.5 else 0);mv(t/T,t)
    return up
def heartset(dark=1):
    "the heart of the cannon as he sees it: a ring that holds a splinter of bone"
    starworld(.05);HOT=[];m,t,b=shader('seatm');L=t.links.new;b.inputs['Base Color'].default_value=(*hx('#a8a49a'),1);b.inputs['Metallic'].default_value=1;b.inputs['Roughness'].default_value=.28;oi=nd(t,'ShaderNodeObjectInfo');mu=nd(t,'ShaderNodeMath',operation='MULTIPLY');mu.inputs[1].default_value=1.5;L(oi.outputs['Alpha'],mu.inputs[0]);b.inputs['Emission Color'].default_value=(1,.22,.03,1);L(mu.outputs[0],b.inputs['Emission Strength']);return m
def cupparts(m,k=1):
    "cradle: base, ring, six fingers. returns the objects"
    O=[cyl((0,0,-.62*k),(0,0,-.50*k),.62*k,.62*k,64,'#999',m,.02),cyl((0,0,-.50*k),(0,0,-.34*k),.40*k,.26*k,64,'#999',m,.01),tube([(.40*k*C(a),.40*k*S(a),-.10*k) for a in np.linspace(0,2*PI,65)],.045*k,14,'#999',m)]
    for i in range(6):a=i*PI/3;f=lambda r,z:(r*k*C(a),r*k*S(a),z*k);O.append(tube(curve([f(.24,-.40),f(.44,-.28),f(.40,-.02),f(.17,.10)],18),.036*k,10,'#999',m,taper=None))
    return O
def splinter(k=1,es=30):
    m=pbr('bone0','#d8c8a4',.5,0,.4,'#fff4d8',scale=20);v=[];n=9;P=[(-.5,.02),(-.35,.05),(-.1,.07),(.15,.055),(.35,.035),(.5,.004)]
    for x,r in P:v+=[(x*k,r*k*C(a)*(1+.25*S(3*a+x*9)),r*k*.8*S(a)+.03*k*math.sin(x*5)) for a in np.linspace(0,2*PI,n,endpoint=False)]
    o=obj('splinter',v,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(5) for j in range(n)],m,None,2);g=live('bglow','#9fe0ff',es);s=o.copy();s.data=o.data.copy();s.data.materials.clear();s.data.materials.append(g);link(s);s.scale=(1.05,1.25,1.25);return o,s
@shot('b09','b03-.3',K,12)
def b09(T):
    "the heart of it, where the bone was meant to go"
    m=heartset();O=cupparts(m);[alpha(o,0) for o in O];b,g=splinter(.42,7);l=point((0,0,.12),0,'#8fdcff',.1);area((-2.2,-2.6,2.4),(0,0,-.1),1.4,120,'#ffe8c8');area((2.4,1.8,1.6),(0,0,-.1),1.2,160,'#6fa8ff');G=em('grid','#2a6ab0',1.6);[tube([(1.1*r*C(a),1.1*r*S(a),-.64) for a in np.linspace(0,2*PI,97)],.004,5,'#fff',G) for r in(1,1.4,1.8,2.3)];d=dusty(50,(3,3,2),(0,0,0),r=.004,col='#9fdcff',es=6);mv=dolly((1.5,-2.6,1.0),(.6,-2.3,.7),(0,0,-.12),lens=36)
    def up(t,T):u=ease(t/2.4);b.location=g.location=(0,0,1.1-1.02*u);b.rotation_euler=g.rotation_euler=(.2,.1,t*.5);k=ss(3.0,4.4,t);alpha(g,.10+1.3*k);l.data.energy=70*k;d(t);mv(t/T,t)
    return up
@shot('b10','b03+4.4',A,12)
def b10(T):
    "it would melt its own chair"
    m=heartset();O=cupparts(m);[alpha(o,0) for o in O];b,g=splinter(.42);b.location=g.location=(0,0,.08);l=point((0,0,.12),40,'#ffb070',.1);area((-2.2,-2.6,2.4),(0,0,-.1),1.4,60,'#ffe8c8');area((2.4,1.8,1.6),(0,0,-.1),1.2,90,'#6fa8ff');X=[(o,np.array([v.co for v in o.data.vertices])) for o in O[2:]];Bm=Booms(3);P=Plume(Bm,lambda t:(0,0,.05),16,.20,1.5,(0,0,.5),0,.5,2);S_=sparks((0,0,.05),50,4,sp=1.6,r=.006,dirn=(0,0,1));drops=[(sphere(.035,m,(0,0,-900),16),i) for i in range(8)];mv=dolly((.6,-2.2,.62),(.25,-1.75,.42),(0,0,-.15),lens=38)
    def up(t,T):
        k=ss(.3,3.0,t);alpha(g,1.2+.4*math.sin(t*30));l.data.energy=25+45*k*(.8+.2*math.sin(t*23))
        for o,v in X:w=v.copy();r=np.hypot(v[:,0],v[:,1]);z=np.clip((v[:,2]+.45)/.6,0,1);s=k*z**1.2;w[:,2]=v[:,2]-s*(.34+.10*np.sin(v[:,0]*9+v[:,1]*7));w[:,:2]*=(1+.22*s)[:,None];o.data.vertices.foreach_set('co',w.ravel());o.data.update();alpha(o,.9*k*k)
        [alpha(o,.10*k*k) for o in O[:2]];b.location=g.location=(0,0,.08-.30*k);b.rotation_euler=g.rotation_euler=(.2+.5*k,.1,.8);P(t,ss(1,2,t));S_(t)
        for q,i in drops:u=(t*.9+i*.37)%1;a=i*2.1;q.location=(.42*C(a),.42*S(a),-.12-.45*u*u) if k>.35 else (0,0,-900);q.scale=(.8,.8,1.3);alpha(q,1)
        mv(t/T,t)
    return up
@shot('b11','b04-.3',A,12)
def b11(T):
    "so I drew it a better chair"
    kitchen(.55);p=pic('page.png',.42,.297,(0,-.50,.768),(0,0,0),lit=True);H=seat(who('tunde'),0,.12,0);a=Act(H,2);pen=cyl((0,0,0),(0,0,.17),.0036,.0036,10,'#c82',mat('pen','#d8902a',rough=.4));tip=cyl((0,0,-.014),(0,0,0),.0006,.0036,10,'#432',mat('pent','#2a2018',rough=.6));tip.parent=pen;I=mat('ink','#1a2a5a',rough=.8);z=.7695;Q=[[(.10*C(a),.10*S(a)*.42) for a in np.linspace(0,2*PI,40)],[(.07*C(a),.07*S(a)*.42+.052) for a in np.linspace(0,2*PI,40)]]+[[(x,y),(x*.72,y+.050)] for x,y in((-.10,0),(.10,0),(-.05,-.036),(.05,-.036))]+[[(-.03,.062),(.0,.050),(.035,.060)]]
    C_=[];flip=lambda q:(-q[0]+.02,-.52-q[1],z)
    for q in Q:c=bpy.data.curves.new('ln','CURVE');c.dimensions='3D';c.bevel_depth=.0009;s=c.splines.new('POLY');s.points.add(len(q)-1);[setattr(s.points[i],'co',(*flip(x),1)) for i,x in enumerate(q)];c.materials.append(I);link(bpy.data.objects.new('ln',c));C_.append(c)
    area((.35,-.95,1.35),(0,-.5,.76),.25,7,'#ffe4b8');mv=dolly((.34,-1.02,1.22),(.20,-.90,1.10),(-.01,-.47,.77),lens=34);n=len(Q);N=[sum(math.dist(x,y) for x,y in zip(q,q[1:])) for q in Q];cu=np.cumsum([0]+N)/sum(N)
    def up(t,T):
        u=min(1,max(0,(t-.2)/(T-.8)))
        for i,c in enumerate(C_):c.bevel_factor_end=float(np.clip((u-cu[i])/(cu[i+1]-cu[i]),0,1))
        i=min(n-1,int(np.searchsorted(cu,u,'right')-1));v=float(np.clip((u-cu[i])/(cu[i+1]-cu[i]),0,1))*(len(Q[i])-1);j=min(len(Q[i])-2,int(v));x=mix(Q[i][j],Q[i][j+1],v-j);P=V(flip(x))+V((0,0,.014));d=V((-.35,.55,.75)).normalized();pen.location=P;pen.rotation_euler=d.to_track_quat('Z','Y').to_euler();h=P+d*.045
        H.hand('r',tuple(V((h.x-.050,h.y+.062,h.z+.012))-V(H.rig.location)),dirn=(.42,-1,-.35));H.curl('r',1.0,.55);H.hand('l',(.20,-.60,.79-H.sitz),dirn=(-.4,-1,-.1));H.curl('l',.2);a(t,pitch=.55,yaw=-.05);mv(t/T,t)
    return up
@shot('b12','b04+3.9',K,12)
def b12(T):
    "sorry to bother you"
    kitchen(.6);H=seat(who('tunde'),0,.12,0);a=Act(H,2);L=laptop((0,-.42,.763),rot=PI);[(H.hand(q,(s*.13,-.40,.80-H.sitz),dirn=(-s*.2,-1,-.12)),H.curl(q,.45)) for q,s in(('l',1),('r',-1))];z=H.h+H.sitz;area((0,-.60,1.0),(0,0,z-.1),.28,8,'#8fc8ff');area((-.9,-.7,z+.4),(0,.1,z-.1),.5,16,'#ffe0b0');mv=dolly((.36,-1.02,z+.04),(.24,-.86,z-.02),(0,.1,z-.13),lens=42)
    def up(t,T):a(t,pitch=.20-.12*ss(1.4,2.0,t),mouthSmile=.35*ss(1.5,2.2,t),browInnerUp=.4,mouthPress=.35*(1-ss(1.4,1.8,t)),talk=.45*float(.5<t<1.6));mv(t/T,t)
    return up
class Heli:
    def __init__(s,k=1):
        P=pbr('hel','#4a5244',.45,.4,.5,'#9a9a88',scale=5);K=pbr('helk','#15171a',.4,.6,.4);G=mat('helg','#0a1420',rough=.06,coat=1);R=s.R=link(bpy.data.objects.new('heli',None));o=sphere(1,P,(0,0,0),64);o.scale=(1.05,2.3,1.12);c=sphere(1,G,(0,-1.05,.12),48);c.scale=(.92,1.32,.86);O=[o,c,cyl((0,1.4,.45),(0,6.4,.85),.42,.15,24,'#454',P),box(.09,.9,1.5,'#454',(0,6.45,1.35),(-.35,0,0),m=P,bev=.03),box(1.7,.5,.06,'#454',(0,5.6,.8),m=P,bev=.02),cyl((0,.1,1.0),(0,.1,1.72),.16,.12,20,'#222',K),box(1.0,1.9,.5,'#454',(0,.5,1.05),m=P,bev=.16)]
        for x in(-1,1):O+=[tube(curve([(x*1.15,-2.1,-1.40),(x*1.15,-1.7,-1.62),(x*1.15,1.4,-1.62)],10),.06,10,'#222',K)]+[cyl((x*.7,y,-.85),(x*1.15,y,-1.6),.045,.045,10,'#222',K) for y in(-.9,.9)]
        s.r=link(bpy.data.objects.new('rot',None));s.r.location=(0,.1,1.75);B=[box(.30,5.6,.035,'#111',(0,2.9,0),m=K,bev=.008) for _ in range(1)];s.b=[]
        for i in range(4):q=link(B[0].copy());q.parent=s.r;q.rotation_euler=(0,0,i*PI/2);q.location=(-2.9*S(i*PI/2),2.9*C(i*PI/2),0);s.b.append(q)
        bpy.data.objects.remove(B[0]);s.tr=box(.06,1.5,.12,'#111',(.16,6.45,1.35),m=K,bev=.004);O+=[s.tr,s.r];s.n=[sphere(.07,em('nr','#ff2010',60),(-1.1,.2,-.2),12),sphere(.07,em('ng','#20ff60',60),(1.1,.2,-.2),12),sphere(.09,em('nw','#ffffff',80),(0,6.7,2.1),12)];O+=s.n
        for o in O:o.parent=R
        R.scale=(k,)*3;l=bpy.data.lights.new('beam','SPOT');l.energy=26000;l.spot_size=.42;l.spot_blend=.35;l.shadow_soft_size=.12;l.color=hx('#eaf2ff');s.l=link(bpy.data.objects.new('beam',l));sphere(.17,em('srch','#f4f8ff',120),(0,-1.6,-1.0),20).parent=R
    def __call__(s,t,p,r=(0,0,0),aim=(0,0,0)):s.R.location=p;s.R.rotation_euler=r;s.r.rotation_euler.z=t*31;s.tr.rotation_euler.x=t*47;s.n[2].hide_render=t%.9>.12;s.l.location=V(p)+V((0,-1.6,-1.25));look(s.l,V(aim))
@shot('b13','b05-.6',A,10)
def b13(T):
    "a helicopter on the football pitch"
    M=night(1.0,ridge=False,rocks_=10,seed=8);h=Heli();g0=M.h(0,14);W=mat('goal','#e8e6e0',rough=.4);[tube([(x-3.6,y,M.h(x,y)-.1),(x-3.6,y,M.h(x,y)+2.4),(x+3.6,y,M.h(x,y)+2.4),(x+3.6,y,M.h(x,y)-.1)],.06,10,'#fff',W) for x,y in((-2,30),)];town_=E1.city();[windows(town_,'#ffd090',900,5,.55)];inst(town_,(-20,130,-2),.3,260/town_.dimensions.x);faraway(420,(60,200),(-120,120),(0,10),5);D=dust('#b89a7c',26,lum=.55,thick=.30);P=[]
    for i,(n,x,y,c,s_) in enumerate((('tunde',.35,.4,'77_02',1),('worker2',-2.9,1.2,'82_08',.3),('girl',1.7,.9,'77_02',3),('worker3',2.9,2.2,'82_08',.8))):P.append(Player(n,c,onground(M,x,y),PI+.15*(-1)**i,s_,i,walk=False))
    l=area((0,13,4),(0,2,1.2),3,900,'#eaf2ff');area((-4,-3,4),(0,1,1.2),2,240,'#ffc890');area((0,9,12),(0,14,2),5,2600,'#c8dcff');mv=dolly((-2.6,-4.4,1.35),(-1.5,-3.6,1.5),(.4,12,3.2),(.4,12,2.4),lens=26)
    def up(t,T):
        z=g0+1.65+7.5*(1-ease(t/3.0));h(t,(.6*math.sin(t*.8),14,z),(-.06*(1-ss(2,3,t)),.03*math.sin(t*1.6),.5),(.2,2,M.h(0,2)));[p(t,look=(0,14,z)) for p in P];k=ss(.3,1.6,t);D([(V((.0+C(i*2.4)*(2.5+9*u),13+S(i*2.4)*(2.5+9*u),g0+.2)),u,2.1*k+.01) for i in range(26) for u in [((t*.75+i/26*3.1)%1)]]);mv(t/T,t)
    return up
# ---- the hill
def trio(M,general=True,ilse=True,tunde=True,pos=None):
    "the three of them, each with their own recorded way of standing"
    P={};q=dict(general=(-.75,0,.15),ilse=(.05,.55,-.1),tunde=(.95,.2,-.3));q.update(pos or {})
    for n,c,s,on in(('general','77_02',.5,general),('ilse','82_08',.3,ilse),('tunde','77_02',4,tunde)):
        if on:x,y,r=q[n];P[n]=Player(n,c,onground(M,x,y),r,s,len(P)*3+1,walk=False)
    X={}
    if general:X['cap']=fieldcap(P['general'].H)
    if ilse:X['cig']=cig(P['ilse'].H)
    if tunde:X['hs']=headset(P['tunde'].H)
    return P,X
def ride(X):[x() for x in X.values()]
SKY=lambda t:((-150+9*t,520-4*t,300-9*t),(.45,.55+.03*t,.9))     # the ship as seen from the hill
@shot('c01','b06-.3',K,10)
def c01(T):
    "on that hill, beside the cannon"
    M,c=hill();P,X=trio(M,pos=dict(general=(-1.1,0,PI-.25),ilse=(.0,.5,PI-.1),tunde=(1.2,.1,PI-.45)));an=ash(260,(12,12,6),(0,-1,3),r=.008);area((-3,-4,4),(0,0,1),2,130,'#ffc890');area((4,3,5),(0,0,1),2,200,'#8fb0ff');mv=dolly((-2.4,-5.6,1.0),(-1.5,-4.9,1.3),(12,40,24),(9,40,16),lens=22)
    def up(t,T):
        for n,p in P.items():p(t,look=(60,170,110))
        ride(X);an(t);mv(t/T,t)
    return up
@shot('c02','b06+3.3',K,12)
def c02(T):
    "General Reyes, with the ash coming down on his cap"
    M,c=hill(1.0,(-60,190,-6));P,X=trio(M,ilse=False,tunde=False,pos=dict(general=(0,0,-.35)));p=P['general'];z=p.H.h+M.h(0,0);cup=mug();an=ash(200,(4,4,3),(0,0,z-.2),r=.007);key(z,0,0,.75);mv=dolly((.72,-1.18,z-.20),(.50,-1.04,z-.14),(0,0,z-.14),lens=36)
    def up(t,T):p(t,look=(.4,-9,z+4.2),mouthPress=.2,browDown=.2);p.grab('r',(-.06,-.36,z-.46),dirn=(.5,-1,.1),curl=.8);cup.location=(-.02,-.41,z-.50);ride(X);an(t);mv(t/T,t)
    return up
@shot('c03','b06+7.4',K,12)
def c03(T):
    "a thin, furious woman with a cigarette"
    M,c=hill(1.0,(60,200,-6));P,X=trio(M,general=False,tunde=False,pos=dict(ilse=(0,0,.35)));p=P['ilse'];z=p.H.h+M.h(0,0);W=dust('#c8ccd4',9,lum=.9,thick=.16);an=ash(160,(4,4,3),(0,0,z-.2),r=.006);key(z,0,0,.8,cool='#8fb8ff');mv=dolly((-.85,-1.35,z-.10),(-.52,-1.02,z-.12),(0,0,z-.15),lens=38)
    def up(t,T):p(t,look=(.9,-5,z+.9),browDown=.65,mouthPress=.35,noseSneer=.25,eyeSquint=.3);ride(X);wisp(W,t,X['cig'].at((.032,-.166,-.083)),9,.8);an(t);mv(t/T,t)
    return up
@shot('c04','b06+11.6',K,10)
def c04(T):
    "she had built most of what I'd corrected"
    M,c=hill(1.0,(20,150,-6),.6);P,X=trio(M,general=False,pos=dict(ilse=(-.55,0,.7),tunde=(.75,.35,-.75)));an=ash(220,(8,8,5),(0,0,2.4),r=.008);area((-2.6,-3,3.2),(0,0,1.4),1.2,90,'#ffd8a8');area((2.6,2,3),(0,0,1.4),1.2,130,'#8fb8ff');W=dust('#c8ccd4',9,lum=.7,thick=.14);mv=dolly((.3,-4.3,1.15),(.1,-3.5,1.35),(.1,3,2.6),lens=28)
    def up(t,T):P['ilse'](t,look=(.75,.35,1.6),browDown=.6,mouthPress=.3);P['tunde'](t,look=(-.55*ss(.8,1.5,t)+3*(1-ss(.8,1.5,t)),0,1.6),browInnerUp=.5,mouthPress=.3);ride(X);wisp(W,t,X['cig'].at((.032,-.166,-.083)),9,.8);an(t);mv(t/T,t)
    return up
@shot('c05','b07-.25',K,12)
def c05(T):
    "she had not forgiven me"
    M,c=hill(1.0,(60,200,-6));P,X=trio(M,general=False,tunde=False,pos=dict(ilse=(0,0,.2)));p=P['ilse'];z=p.H.h+M.h(0,0);W=dust('#c8ccd4',9,lum=.9,thick=.16);key(z,0,0,.7);mv=dolly((.42,-.94,z-.08),(.34,-.84,z-.09),(0,0,z-.13),lens=44)
    def up(t,T):p(t,look=(.9,-1.6,z-.25),browDown=.8,eyeSquint=.5,mouthPress=.4,noseSneer=.3);ride(X);wisp(W,t,X['cig'].at((.032,-.166,-.083)),9,.7);mv(t/T,t)
    return up
@shot('c06','b08-.3',K,12)
def c06(T):
    "It's coming down, said somebody in my headset"
    M,c=hill(1.0,(-70,190,-6));P,X=trio(M,general=False,ilse=False,pos=dict(tunde=(0,0,.1)));p=P['tunde'];z=p.H.h+M.h(0,0);an=ash(160,(4,4,3),(0,0,z-.2),r=.006);key(z,0,0,.75);mv=dolly((-.72,-1.05,z-.06),(-.50,-.90,z-.10),(0,0,z-.12),lens=40)
    def up(t,T):p(t,look=(.6-1.2*ss(1.4,2.2,t),-6,z-.2+4.5*ss(1.4,2.2,t)),eyeWide=.6*ss(1.5,2.1,t),browInnerUp=.3+.5*ss(1.5,2.1,t),jawOpen=.18*ss(1.6,2.4,t));p.grab('l',(.135,-.03,z-.155),pole=(1,-.2,-.6),dirn=(-.25,.15,1),curl=.35);ride(X);an(t);mv(t/T,t)
    return up
@shot('c07','b09-.4',K,10)
def c07(T):
    "sliding across the stars"
    M,c=hill(1.3,None,tents=1);P,X=trio(M,pos=dict(general=(-1.1,0,PI+.35),ilse=(.0,.5,PI+.3),tunde=(1.2,.1,PI+.4)));W=Wreck(lambda t:((-330+22*t,900,520-14*t),(.45,.4+.06*t,.9+.02*t)),52);l=lamp((-30,60,50),(0,0,1),9000,s=14);area((-3,-4,4),(0,0,1),2,40,'#ffc890');mv=dolly((.4,-5.2,1.0),(.2,-4.8,1.1),(-8,40,17),(-5,40,15),lens=24)
    def up(t,T):W(t);flick(l,t);[p(t,look=(-60+4*t,170,95)) for p in P.values()];ride(X);mv(t/T,t)
    return up
@shot('c08','b09+4.4',K,10)
def c08(T):
    "one side of it had begun to glow"
    starworld(1.2);W=Wreck(lambda t:((.4*t,0,-.25*t),(.30+.02*t,.5+.06*t,.7)),3.0,n=56);sun((.6,.7,-.4),1.6,'#9fb8ff');mv=dolly((-3.4,-10.5,2.4),(-.8,-9.6,.9),(.4,0,.1),(1.6,0,-.8),lens=32)
    def up(t,T):W(t);mv(t/T,t)
    return up
def nightcity(C_,lit=.55):
    "windows only on walls, dark roofs, streets glowing a little"
    windows(C_,'#ffd090',900,9,lit)
    for m in {x for x in C_.data.materials if x}:
        t=m.node_tree;L=t.links.new
        for b in [n for n in t.nodes if n.type=='BSDF_PRINCIPLED']:
            E=b.inputs['Emission Strength']
            if not E.links:continue
            g=nd(t,'ShaderNodeNewGeometry');x=nd(t,'ShaderNodeSeparateXYZ');L(g.outputs['Normal'],x.inputs[0]);a=nd(t,'ShaderNodeMath',operation='ABSOLUTE');L(x.outputs[2],a.inputs[0]);q=nd(t,'ShaderNodeMath',operation='LESS_THAN');L(a.outputs[0],q.inputs[0]);q.inputs[1].default_value=.35;y=nd(t,'ShaderNodeMath',operation='MULTIPLY');L(E.links[0].from_socket,y.inputs[0]);L(q.outputs[0],y.inputs[1]);L(y.outputs[0],E)
    regrade(C_,sat=.4,val=.55,tint='#8890a8') if 0 else [regrade_m(m,sat=.4,val=.6,tint='#98a0b8') for m in {x for x in C_.data.materials if x}];return C_
def town(cx,cy,w,l,seed=3,lit=.42,bw=62,road=16):
    "a whole city at night from the air: every block, every lit window, every street"
    g=np.random.default_rng(seed);nx,ny=int(w/bw),int(l/bw);B=[];W=[[],[]];R=[];q4=lambda L,a,b,c,d:L.extend((a,b,c,d))
    for i in range(nx):
        for j in range(ny):
            x0,y0=cx+(i-nx/2)*bw,cy+(j-ny/2)*bw;e=max(abs(i/nx-.5),abs(j/ny-.5))*2+.25*noise.noise(V((i*.13,j*.13,seed)))
            if e>.93:continue
            c=max(0,1-math.hypot(i/nx-.5,j/ny-.55)*2.4)
            for u in(0,1):
                for v in(0,1):
                    if g.random()<.06:continue
                    s_=(bw-road)/2;a=x0+road/2+u*s_+1.2;b=y0+road/2+v*s_+1.2;dx=s_*g.uniform(.66,.92);dy=s_*g.uniform(.66,.92);h=g.uniform(5,14)+(g.random()**3)*70*c+6*c;B.append((a,b,dx,dy,h));lv=int(h/3.4)
                    for z in range(lv):
                        for k in range(int(dx/3.6)):
                            if g.random()<lit:x=a+1.2+k*3.6;q4(W[int(g.random()<.22)],(x,b-.12,1.1+z*3.4),(x+1.7,b-.12,1.1+z*3.4),(x+1.7,b-.12,2.7+z*3.4),(x,b-.12,2.7+z*3.4))
                        if z%2==0:
                            for X,sg in((a-.12,1),(a+dx+.12,-1)):
                                for k in range(int(dy/4)):
                                    if g.random()<lit*.8:y=b+1.2+k*4;q4(W[0],(X,y,1.1+z*3.4),(X,y+1.8,1.1+z*3.4),(X,y+1.8,2.7+z*3.4),(X,y,2.7+z*3.4))
            q4(R,(x0-road*.30,y0,.05),(x0+road*.30,y0,.05),(x0+road*.30,y0+bw,.05),(x0-road*.30,y0+bw,.05));q4(R,(x0,y0-road*.30,.06),(x0+bw,y0-road*.30,.06),(x0+bw,y0+road*.30,.06),(x0,y0+road*.30,.06))
            for k in(.2,.7):
                for X,Y in((x0+road*.42,y0+k*bw),(x0+k*bw,y0+road*.42)):q4(W[0],(X-.6,Y-.6,8),(X+.6,Y-.6,8),(X+.6,Y+.6,8),(X-.6,Y+.6,8));q4(W[0],(X-.5,Y,7.4),(X+.5,Y,7.4),(X+.5,Y,8.4),(X-.5,Y,8.4))
    V_=[];F=[]
    for a,b,dx,dy,h in B:k=len(V_);V_+=[(a+p*dx,b+q*dy,z) for z in(0,h) for p,q in((0,0),(1,0),(1,1),(0,1))];F+=[(k,k+1,k+5,k+4),(k+1,k+2,k+6,k+5),(k+2,k+3,k+7,k+6),(k+3,k,k+4,k+7),(k+4,k+5,k+6,k+7)]
    m,t,bb=shader('townw');L=t.links.new;tc=nd(t,'ShaderNodeTexCoord');vo=nd(t,'ShaderNodeTexNoise');vo.inputs['Scale'].default_value=.03;L(tc.outputs['Object'],vo.inputs['Vector']);cr=nd(t,'ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.35;cr.color_ramp.elements[0].color=(.10,.075,.06,1);cr.color_ramp.elements[1].position=.65;cr.color_ramp.elements[1].color=(.26,.22,.19,1);L(vo.outputs[0],cr.inputs[0]);L(cr.outputs[0],bb.inputs['Base Color']);bb.inputs['Roughness'].default_value=.85
    obj('town_b',V_,F,m,None,0)
    for L_,n,c,e in((W[0],'tw1','#ffc070',7),(W[1],'tw2','#d8e6ff',5),(R,'tst','#ff9a3c',.15)):obj(n,L_,[(k,k+1,k+2,k+3) for k in range(0,len(L_),4)],em(n,c,e),None,0)
def cityview(at=(0,0,0),w=900,n=3,lit=.55):
    "Antofagasta from the air: real blocks, windows lit, street lamps"
    C_=nightcity(city(),lit);k=w/C_.dimensions.x;O=[inst(C_,(at[0]+(i-(n-1)/2)*w*1.02,at[1]+j*w*C_.dimensions.y/C_.dimensions.x*1.02,at[2]),0,k) for i in range(n) for j in range(n)];park(C_);g=np.random.default_rng(4);V_=[];F=[]
    for i in range(2600):x,y=g.uniform(-w*n*.5,w*n*.5),g.uniform(-w*.4,w*n*.8);x,y=(round(x/w*4)*w/4,y) if i%2 else (x,round(y/w*5)*w/5);x+=at[0];y+=at[1];d=.8;q=len(V_);V_+=[(x-d,y,at[2]+9),(x+d,y,at[2]+9),(x,y+d,at[2]+9+d),(x,y-d,at[2]+9+d)];F+=[(q,q+1,q+2),(q,q+1,q+3)]
    obj('lamps',V_,F,em('stl2','#ffb860',14),None,0);return O
@shot('c09','b09+8.0',K,10)
def c09(T):
    "longer than the city underneath it"
    HAZE.update(c='#0a1226',e=.5);starworld(.8);box(9000,9000,1,'#222',(0,1500,-1),m=pm('salt2','red_laterite_soil_stones',.02,'#5a564e',.5,.3),bev=0);town(0,1500,2600,3600,seed=3);W=Wreck(lambda t:((-420+34*t,1500-20*t,900-40*t),(.35,.35+.04*t,.8)),420,n=56,B=Booms(5));sun((.4,.6,-.6),.5,'#8fa8e0');mv=dolly((-160,-560,210),(-60,-480,170),(-60,900,420),(20,900,330),lens=24)
    def up(t,T):W(t);mv(t/T,t)
    return up
@shot('c10','b10-.3',K,12)
def c10(T):
    "Where?"
    M,c=hill(1.0,(-60,190,-6));P,X=trio(M,ilse=False,tunde=False,pos=dict(general=(0,0,.1)));p=P['general'];z=p.H.h+M.h(0,0);l=lamp((-3,-5,5),(0,0,z-.1),260,s=1.2);an=ash(160,(4,4,3),(0,0,z-.2),r=.006);key(z,0,0,.6);mv=dolly((-.46,-1.00,z-.10),(-.36,-.86,z-.10),(0,0,z-.13),lens=42)
    def up(t,T):flick(l,t);p(t,look=(-1.0,-6,z+3.6-3.7*ss(.1,.5,t)),talk=float(.25<t<.75),browDown=.55,mouthPress=.2);ride(X);an(t);mv(t/T,t)
    return up
def street(n=16,seed=3,dance=True,lit=1,seated=0):
    "a street in Antofagasta: real house fronts, strings of lamps, people"
    HAZE.update(c='#0a1226',e=.5);starworld(.8);C_=city();windows(C_,'#ffd090',900,4,.45);k=300/C_.dimensions.x;F=pm('road','concrete_floor_worn_001',.35,'#7a746a',.8,.4);box(60,160,.1,'#555',(0,50,-.05),m=F,bev=0)
    g=np.random.default_rng(seed);cols=['#c86a4a','#d8b070','#6a9aa8','#c8c0b0','#8aa07a','#b88a9a'];Wd=em('winl','#ffd090',3.2*lit);Dk=mat('wind','#141a24',rough=.15,coat=1);T=pbr('trim','#d8d0c0',.6)
    for s in(-1,1):
        y=-6
        while y<70:
            w=float(g.uniform(5,8));h=float(g.uniform(5.5,11));c=cols[int(g.integers(6))];x=s*(6.2+w/2*0+2.5);box(5,w-.06,h,c,(x,y+w/2,h/2),m=pm('wall'+c[1:],'concrete_wall_008',.35,c,1.3,.6),bev=.02);fx=s*(6.2-.02);box(.22,w,.18,'#ddd',(fx,y+w/2,h),m=T,bev=.02)
            for f in range(int(h//2.8)):
                for q in(.27,.73):
                    zz=1.25+f*2.8;d=f==0 and q<.5;hh=2.1 if d else 1.25;box(.06,1.05,hh,'#fff',(fx,y+w*q,zz if not d else 1.05),m=Wd if g.random()<.55 else Dk,bev=0);[box(.10,.07,hh+.1,'#ddd',(fx-s*.03,y+w*q+e*.56,zz if not d else 1.05),m=T,bev=.005) for e in(-1,1)];box(.14,1.25,.08,'#ddd',(fx-s*.03,y+w*q,(zz if not d else 1.05)+hh/2+.03),m=T,bev=.005)
                if f>0 and g.random()<.5:box(.8,w*.8,.10,'#bbb',(fx-s*.4,y+w/2,.55+f*2.8),m=T,bev=.01);[cyl((fx-s*.78,y+w*.12+i*w*.076,.6+f*2.8),(fx-s*.78,y+w*.12+i*w*.076,1.45+f*2.8),.012,.012,6,'#222',Dk) for i in range(11)]
            y+=w
    Bm=em('fairy','#ffd890',22*lit);K_=mat('wire','#0c0c0e');sp=sphere(.05,Bm,(0,0,-900),12)
    for i,y in enumerate(range(-3,46,5)):
        p=[(x,y+1.2*math.sin(i+x*.2),4.9-1.0*(1-(x/6.2)**2)+.3*math.sin(i*2)) for x in np.linspace(-6.2,6.2,19)];tube(p,.008,5,'#111',K_);[link(sp.copy()).__setattr__('location',q) for q in p[1:-1]]
        if i<6:point((0,y,3.7),150*lit,'#ffd090',.5)
    return g
CLO=[('worker','60_01'),('worker2','60_02'),('girl','55_02'),('worker3','60_03'),('worker2','60_05'),('worker','60_04')]
@shot('c11','b11-.2',A,10)
def c11(T):
    "out in the streets, still celebrating"
    street();P=[]
    for i,(n,c) in enumerate(CLO):x,y=((-1.3,1.6),(.2,.9),(1.7,1.9),(-2.6,4.0),(.6,4.4),(2.9,4.9))[i];P.append(Player(n,c,(x,y,0),i*2.2,2.2+i*1.3,i,mouthSmile=.7,eyeSquint=.3,jawOpen=.12))
    g=np.random.default_rng(2);D=ash(170,(11,16,6),(0,4,3),seed=5,col='#d8a040',r=.022,v=.7);area((-3,-3,3.6),(0,2,1.2),1.6,150,'#ffd8a0');mv=dolly((-2.0,-3.6,1.3),(.4,-3.0,1.55),(.2,4,1.5),lens=26)
    def up(t,T):[p(t) for p in P];D(t);mv(t/T,t)
    return up
@shot('c12','b11+3.6',A,10)
def c12(T):
    "four hundred thousand people"
    street(seed=8);P=[]
    for i,(n,c) in enumerate((('girl','60_02'),('worker3','60_01'),('worker2','55_02'))):x,y=((-.55,.4),(.35,.7),(1.5,2.2))[i];P.append(Player(n,c,(x,y,0),i*2.6+.3,7+i*1.7,i+4,mouthSmile=.9,eyeSquint=.4,jawOpen=.15))
    D=ash(170,(9,12,6),(0,3,3),seed=6,col='#c84a3a',r=.02,v=.7);area((-2.4,-2,3),(0,.6,1.3),1.2,110,'#ffd8a0');mv=dolly((1.5,-2.5,1.35),(.3,-2.2,1.5),(0,.8,1.42),lens=32)
    def up(t,T):[p(t) for p in P];D(t);mv(t/T,t)
    return up
@shot('c13','b12-.4',K,10)
def c13(T):
    "nobody spoke"
    M,c=hill(1.0,(70,170,-6));P,X=trio(M,pos=dict(general=(-.62,0,.25),ilse=(.10,.45,.05),tunde=(.85,.55,-.1)));l=lamp((-3,-6,5),(0,0,1.5),420,s=1.4);an=ash(220,(6,6,4),(0,0,2),r=.007);area((1.8,1.8,2.6),(0,.3,1.5),.8,90,'#8fb8ff');area((-1.4,-2.4,2.2),(0,.3,1.5),.8,34,'#ffe0b8');mv=dolly((-1.1,-2.9,1.62),(.55,-2.5,1.58),(.05,.3,1.52),(.35,.4,1.52),lens=34)
    def up(t,T):
        k=ss(1.9,2.6,t);flick(l,t);P['general'](t,look=(-1+2*k,-5+5.4*k,2.2-.5*k),mouthPress=.45,mouthFrown=.35,browDown=.3);P['ilse'](t,look=(-1.2+2.4*k,-5+5.4*k,1.2+.5*k),mouthPress=.35,browDown=.4);P['tunde'](t,look=(-.6,-6,3.4),talk=float(1.7<t<2.6),browInnerUp=.4);ride(X);an(t);mv(t/T,t)
    return up
@shot('c14','b13-.2',K,12)
def c14(T):
    "it was me"
    M,c=hill(1.0,(-70,190,-6));P,X=trio(M,general=False,ilse=False,pos=dict(tunde=(0,0,.1)));p=P['tunde'];z=p.H.h+M.h(0,0);l=lamp((-3,-5,5),(0,0,z-.1),240,s=1.2);an=ash(160,(4,4,3),(0,0,z-.2),r=.006);key(z,0,0,.7);mv=dolly((.40,-1.10,z-.08),(.26,-.82,z-.11),(0,0,z-.125),lens=42)
    def up(t,T):k=ss(.9,1.4,t);flick(l,t);p(t,look=(1.6*k*math.sin(t*2),-6,z+2.6*(1-k)),eyeWide=.75*k,browInnerUp=.4+.5*k,jawOpen=.10*(1-k),mouthPress=.6*k);ride(X);an(t);mv(t/T,t)
    return up
@shot('c15','b14-.3',K,12)
def c15(T):
    "the cannons push"
    M,c=hill(1.0,(-70,190,-6));P,X=trio(M,general=False,ilse=False,pos=dict(tunde=(0,0,.1)));H=P['tunde'].H;p=Player(H,'18_08',onground(M,0,0),.1,5,2,walk=False);z=H.h+M.h(0,0);l=lamp((-3,-5,5),(0,0,z-.1),220,s=1.2);an=ash(160,(4,4,3),(0,0,z-.2),r=.006);key(z,0,0,.8);mv=dolly((-.75,-1.65,z-.25),(-.50,-1.42,z-.22),(0,0,z-.26),lens=36)
    def up(t,T):flick(l,t);p(t,look=(-1.2+.5*math.sin(t),-4,z+.1),talk=1,browInnerUp=.6,eyeWide=.3);ride(X);an(t);mv(t/T,t)
    return up
@shot('c16','b14+3.9',A,12)
def c16(T):
    "it's just a door, and it opens outward. Turn the chair, and it pulls"
    m=heartset();O=cupparts(m);[alpha(o,0) for o in O];b,g=splinter(.42);b.location=g.location=(0,0,.08);alpha(g,1.1);R=link(bpy.data.objects.new('turn',None));[setattr(o,'parent',R) for o in O+[b,g]];l=point((0,0,.12),60,'#8fdcff',.1);area((-2.2,-2.6,2.4),(0,0,-.1),1.4,110,'#ffe8c8');area((2.4,1.8,1.6),(0,0,-.1),1.2,150,'#6fa8ff');M_=live('flow','#9fe4ff',18);bm=bmesh.new();bmesh.ops.create_cone(bm,segments=6,radius1=1,radius2=.1,depth=16);me=bpy.data.meshes.new('fl');bm.to_mesh(me);bm.free();me.materials.append(M_);g_=np.random.default_rng(3);Q=[(link(bpy.data.objects.new('fl',me)),g_.random(3)) for _ in range(110)];mv=dolly((1.3,-3.2,1.0),(-.6,-3.1,.8),(0,0,.25),lens=34)
    def up(t,T):
        k=ease((t-2.6)/1.3);R.rotation_euler=(PI*k,0,.3*t);l.data.energy=60+20*math.sin(t*9);s=1-2*k
        for o,q in Q:
            u=(q[0]+t*.55)%1;u=u if s>0 else 1-u;a=q[1]*2*PI+t*.4;r=.10+.55*u**1.3*(.5+q[2]);o.location=(r*C(a),r*S(a),.15+1.9*u);d=V((.55*C(a),.55*S(a),1.9))*(1 if s>0 else -1);o.rotation_euler=d.to_track_quat('Z','Y').to_euler();o.scale=(.007,)*3;alpha(o,math.sin(PI*u)*abs(s))
        mv(t/T,t)
    return up
@shot('c17','b14+8.5',K,12)
def c17(T):
    "you could catch it"
    M,c=hill(1.0,(-70,190,-6));P,X=trio(M,pos=dict(general=(-.75,-.1,.9),ilse=(.75,.0,-.9),tunde=(0,.75,0)));l=lamp((-3,-5,5),(0,0,1.5),300,s=1.4);an=ash(200,(6,6,4),(0,0,2),r=.007);area((1.5,-1.9,2.5),(0,.5,1.5),.7,50,'#ffe0b8');area((1.6,2.2,2.6),(0,.3,1.5),.8,90,'#8fb8ff');mv=dolly((.10,-2.6,1.60),(.02,-1.9,1.56),(0,.6,1.50),lens=34)
    def up(t,T):flick(l,t);P['tunde'](t,look=(0,-2,1.75),talk=float(t<1.3),browInnerUp=.6,eyeWide=.4);P['general'](t,look=(0,.75,1.55),browDown=.3);P['ilse'](t,look=(0,.75,1.55),browDown=.5);ride(X);an(t);mv(t/T,t)
    return up
@shot('c18','b15-.3',K,12)
def c18(T):
    "the cigarette had gone out in her mouth"
    M,c=hill(1.0,(60,200,-6));P,X=trio(M,general=False,tunde=False,pos=dict(ilse=(0,0,.05)));p=P['ilse'];z=p.H.h+M.h(0,0);l=lamp((-3,-5,5),(0,0,z-.1),220,s=1.2);[setattr(o,'hide_render',True) for o,_ in X['cig'].O[1:]];an=ash(160,(4,4,3),(0,0,z-.2),r=.006);key(z,0,0,.75);mv=dolly((.40,-1.10,z-.08),(.22,-.80,z-.10),(0,0,z-.125),lens=42)
    def up(t,T):k=ss(1.2,2.2,t);flick(l,t);p(t,look=(-.5,-4,z-.2),browDown=.7*(1-k),eyeWide=.35*k,browOuterUp=.35*k,eyeSquint=.35*(1-k),jawOpen=.05*k);ride(X);an(t);mv(t/T,t)
    return up
@shot('c19','b16-.25',K,12)
def c19(T):
    "that's idiotic. How long to turn it?"
    M,c=hill(1.0,(60,200,-6));P,X=trio(M,general=False,pos=dict(ilse=(-.35,.2,.55),tunde=(.55,-.55,PI-.55)));p=P['ilse'];z=p.H.h+M.h(0,0);l=lamp((-3,-5,5),(0,0,z-.1),240,s=1.2);an=ash(160,(4,4,3),(0,0,z-.2),r=.006);key(z,-.35,.2,.8);mv=dolly((1.05,-1.45,z-.06),(.95,-1.30,z-.08),(-.25,.2,z-.16),lens=36)
    def up(t,T):flick(l,t);p(t,look=(.55,-.55,z-.2),talk=float(t<.95 or 1.3<t<2.7),browDown=.6*(1-ss(1,1.6,t)),browOuterUp=.4*ss(1,1.6,t));P['tunde'](t,look=(-.35,.2,z-.12));ride(X);an(t);mv(t/T,t)
    return up
@shot('c20','b17-.2',K,12)
def c20(T):
    "I don't know. Four minutes?"
    M,c=hill(1.0,(-70,190,-6));P,X=trio(M,general=False,ilse=False,pos=dict(tunde=(0,0,-.2)));p=P['tunde'];z=p.H.h+M.h(0,0);l=lamp((-3,-5,5),(0,0,z-.1),240,s=1.2);an=ash(160,(4,4,3),(0,0,z-.2),r=.006);key(z,0,0,.7);mv=dolly((-.45,-1.0,z-.10),(-.36,-.88,z-.11),(0,0,z-.125),lens=42)
    def up(t,T):flick(l,t);p(t,look=(-1.2,-3,z+.1),talk=float(.2<t<1.35),browInnerUp=.8,eyeWide=.3,mouthFrown=.15);ride(X);an(t);mv(t/T,t)
    return up
@shot('c21','b18-.2',K,12)
def c21(T):
    "it hits in six. Run"
    M,c=hill(1.0,(-60,190,-6));P,X=trio(M,ilse=False,tunde=False,pos=dict(general=(0,0,0)));p=P['general'];z=p.H.h+M.h(0,0);l=lamp((3,-5,5),(0,0,z-.1),320,s=1.2);an=ash(160,(4,4,3),(0,0,z-.2),r=.006);key(z,0,0,.7);mv=dolly((.10,-1.12,z-.10),(.06,-.72,z-.11),(0,0,z-.125),lens=42)
    def up(t,T):flick(l,t);p(t,look=(.2,-4,z),talk=float(t<1.25 or 2.0<t<2.45),browDown=.7,eyeWide=.3*ss(1.9,2.1,t));ride(X);an(t);mv(t/T,t)
    return up
# ---- the run
def heli_clip():pass
@shot('d01','b19-.3',A,10)
def d01(T):
    "so I ran"
    M,c=hill(1.0,(70,230,-6),.3);tu=Player('tunde','113_07',onground(M,-3.6,-1.5),PI*.62,.5,2,browInnerUp=.5,eyeWide=.3,jawOpen=.2);il=Player('ilse','113_07',onground(M,-5.6,-1.0),PI*.62,.9,5,browDown=.6,jawOpen=.2);h=headset(tu.H);w=wrench();l=lamp((-8,-10,9),(0,0,1),2600,s=3);area((4,4,4),(0,0,1),2,260,'#8fb8ff');an=ash(260,(14,12,5),(1,0,2.4),r=.009);P=dust('#8a7a6a',12,lum=.25,thick=.3);mv=dolly((-1.0,-6.2,1.0),(3.0,-5.6,1.15),(-2.6,0,1.1),(3.4,3.2,1.1),lens=28,shake=.012,e=False)
    def up(t,T):
        flick(l,t);tu(t);il(t);h();hold(tu.H,w,'r');an(t)
        for p in(tu,il):p.at=(p.at[0],p.at[1],p.at[2])
        q=tu.H._pm('pelvis').translation;P([(V((tu.at[0]+q.x-.5*i*.5,tu.at[1]+q.y-.25*i*.5,tu.at[2]+.05)),((t*1.6+i*.21)%1),.32) for i in range(8)]);mv(t/T,t);x=V((tu.at[0]+q.x,tu.at[1]+q.y,1.05));mv.o.location=V(mix((-1.2,-6.0,.95),(3.2,-4.6,1.1),t/T));look(mv.o,x+V((.4,.3,0)))
    return up
class Tower:
    "the iron stair up the side of the cannon, night all round"
    def __init__(s,who_,n=26,first=-7,start=0,speed=1.75,at=(0,0,0),seed=2):
        HAZE.update(c='#0a1226',e=.5);starworld(1.0,'#22345e',1.0);sun((.6,.5,-.6),.5,'#9db8ff');s.H=who(who_);s.c=climb(10);drive(s.H,s.c,0);s.P,s.d=stairs(s.H,s.c,at,PI,n,1.05,first);s.p=Player(s.H,'77_02',at,PI,start,seed,speed=speed);s.p.c=s.c;s.p.stance=None;s.p.st=start;s.p.walk=True;s.at=at
        W=pm('hull','metal_plate_02',.22,'#7a6a5a',.5,.5,rough=.5,metal=.7);K=pbr('hpipe','#4a3a2c',.5,.8,.7,'#a08a70',scale=3)
        d=s.P[-1]-s.P[0];nrm=V((-s.d.y,s.d.x,0));s.n=nrm
        for i in range(-2,9):
            for z in range(-3,7):b=box(2.36,.35,2.36,'#765',tuple(s.P[0]+s.d*(i*2.4)+nrm*(-1.35)+V((0,0,z*2.4))),m=W,bev=.03);b.rotation_euler=(0,0,math.atan2(s.d.y,s.d.x))
        [tube([tuple(s.P[0]+s.d*x+nrm*(-1.05)+V((0,0,z))) for x in(-6,22)],r,12,'#543',K) for z,r in((-2.2,.09),(-1.95,.05),(8.8,.12),(5.2,.07))]
        for i in range(0,n+1,5):q=s.P[min(i,len(s.P)-1)]+nrm*(-1.10)+V((0,0,2.2));sphere(.06,em('slamp','#ffb060',30),tuple(q),12);point(tuple(q+nrm*.15),70,'#ffb060',.06)
        faraway(500,(120,500),(-400,400),(-60,-46),3)
    def pos(s,z=0):s.H.PM={};return V(s.H.rig.location)+s.H._pm('pelvis').translation+V((0,0,z))
@shot('d02','b19+2.6',A,10)
def d02(T):
    "two hundred iron stairs, in sandals"
    W=Tower('tunde',20,-6);h=headset(W.H);w=wrench();n=W.n;l=lamp(tuple(W.P[8]+n*3+V((0,0,2))),tuple(W.P[8]),160,'#ff9a58',1.5);o=dolly((0,0,0),(0,0,1),(0,1,0),lens=30)
    def up(t,T):W.p(t,jawOpen=.25,browInnerUp=.5);h();hold(W.H,w,'r');q=W.pos();flick(l,t);o.o.location=q+n*2.5-W.d*.5+V((0,0,-.55+.25*t/T));look(o.o,q+W.d*.15+V((0,0,-.05)))
    return up
@shot('d03','b19+5.2',A,10)
def d03(T):
    "Ilse behind me, swearing"
    W=Tower('ilse',20,-6);c=cig(W.H);n=W.n;l=lamp(tuple(W.P[8]+n*3+V((0,0,2))),tuple(W.P[8]),200,'#ff9a58',1.5);o=dolly((0,0,0),(0,0,1),(0,1,0),lens=34)
    def up(t,T):W.p(t,talk=1,browDown=.8,noseSneer=.4);c();q=W.pos();flick(l,t);o.o.location=q+W.d*2.3+n*.55+V((0,0,1.55));look(o.o,q+V((0,0,.38)))
    return up
@shot('d04','b19+7.9',A,10)
def d04(T):
    "the whole tower was still hot from the battle"
    W=Tower('tunde',26,-7,speed=1.75);h=headset(W.H);n=W.n;l=lamp(tuple(W.P[10]+n*5+V((0,0,-2))),tuple(W.P[10]),700,'#ff7a38',3);B_=Booms(4);S_=dust('#b0a8a0',12,lum=.35,thick=.22);g=np.random.default_rng(3);Q=[(tuple(W.P[int(g.integers(3,22))]+n*-1.1+V((0,0,g.uniform(-2.5,3)))),g.random()) for _ in range(12)];o=dolly((0,0,0),(0,0,1),(0,1,0),lens=26)
    def up(t,T):W.p(t);h();q=W.pos();flick(l,t);S_([(V(p)+n*(.25+.7*u)+V((0,0,1.5*u)),u,.5) for p,r in Q for u in [((t*.5+r)%1)]]);o.o.location=q+n*(5.2-.6*t/T)-W.d*2.2+V((0,0,-2.6));look(o.o,q+W.d*.6+V((0,0,.6)))
    return up
@shot('d05','b20-.3',K,10)
def d05(T):
    "five minutes"
    starworld(1.0);E,o,c=earth(30,(0,20,-36),(-.8,-.6,.35),rot=2.4);W=Wreck(lambda t:((.3*t,0,.6-.45*t),(.35+.05*t,.5+.08*t,.9)),2.2,n=50);mv=dolly((-2.6,-7.2,2.6),(-2.0,-6.6,2.0),(0,0,.4),(.3,0,-.2),lens=32)
    def up(t,T):W(t);mv(t/T,t)
    return up
@shot('d06','b21-.3',K,10)
def d06(T):
    "they had stopped dancing. Somebody had pointed"
    street();P=[]
    for i,(n,c,x,y,r,st) in enumerate((('girl','77_02',-.35,.1,.15,1),('worker','82_08',.75,.8,-.2,.3),('worker2','77_02',-1.5,1.3,.3,3),('worker3','82_08',1.9,2.0,-.3,.8),('worker2','77_02',.1,2.6,0,5),('worker','77_02',-2.6,3.4,.2,2))):P.append(Player(n,c,(x,y,0),r,st,i,walk=False,browInnerUp=.6,eyeWide=.3,jawOpen=.12))
    l=lamp((-6,-14,14),(0,1,1.4),2600,s=5);D=ash(90,(9,9,6),(0,2,3),seed=5,col='#d8a040',r=.02,v=.4);mv=dolly((.9,-3.3,1.15),(.25,-2.6,1.2),(0,1,1.55),lens=30)
    def up(t,T):
        flick(l,t);k=ss(.5,1.3,t)
        for i,p in enumerate(P):p(t,look=(-4,-14,1.5+9*ss(.9+.18*i,1.6+.18*i,t)))
        H=P[0].H;s=V((-.18,-.03,H.h*.80));e=s+V((-.12,-.52,.30))*k+V((-.10,.02,-.50))*(1-k);H.hand('r',tuple(e),pole=(.2,.6,-1),dirn=tuple(mix((0,-.1,-1),(-.2,-1,.6),k)));H.curl('r',.3+.6*k,.4);b=H.rig.pose.bones
        for j in('01','02','03'):b[f'index_{j}_r'].rotation_euler=(.05,0,0)
        D(t);mv(t/T,t)
    return up
def bridge(alarm=1):
    "the bridge of the ship: ribs, a wheel, and the city coming up in the window"
    starworld(.8);E1.lair('#ff4a2a');K=pbr('whl','#2a2220',.4,.85,.8,'#b08a60',scale=6);G=pbr('whg','#8a5a22',.35,1,.6,'#ffd890',scale=12);R=link(bpy.data.objects.new('wheel',None));O=[tube([(.60*C(a),0,.60*S(a)) for a in np.linspace(0,2*PI,65)],.045,14,'#222',K),tube([(.40*C(a),0,.40*S(a)) for a in np.linspace(0,2*PI,65)],.016,8,'#a80',G),cyl((0,-.08,0),(0,.10,0),.12,.12,28,'#a80',G,.01)]
    for i in range(6):a=i*PI/3;O.append(beam((.10*C(a),0,.10*S(a)),(.74*C(a),0,.74*S(a)),.045,.045,'#222',K,.008));O.append(sphere(.055,G,(.76*C(a),0,.76*S(a)),16))
    for o in O:o.parent=R
    R.location=(0,-.76,1.27);box(2.8,.6,.86,'#222',(0,-1.52,.43),m=pm('cons','metal_plate_02',.5,'#5a4a46',.5,.3,rough=.4,metal=.7),bev=.05);cyl((0,-1.30,.75),(0,-.86,1.27),.10,.08,16,'#222',K);m=em('clt','#ff5a30',7);g=np.random.default_rng(3);[box(.03+.08*g.random(),.03,.008,'#f53',(g.uniform(-1.25,1.25),-1.32-.4*g.random(),.866),m=m,bev=0) for _ in range(40)]
    [tube(curve([(x,-4.6,0),(x*1.05,-4.9,2.4),(x*.6,-4.4,5.6)],16),.12,8,'#222',K) for x in(-4.6,-2.4,2.4,4.6)];g=np.random.default_rng(6);V_=[];F=[]
    for i in range(5200):
        r=abs(g.normal(0,1));x,y=g.normal(0,900),g.uniform(-2600,900);x=round(x/70)*70+g.normal(0,5) if g.random()<.6 else x;y=round(y/90)*90+g.normal(0,5) if g.random()<.4 else y;d=2.0+3*g.random();q=len(V_);V_+=[(x-d,y-d,0),(x+d,y-d,0),(x+d,y+d,0),(x-d,y+d,0)];F.append((q,q+1,q+2,q+3))
    cl=obj('citylights',V_,F,em('cty','#ffc070',16),None,0);return R,cl
def rim(R,a,r=.60):return R.matrix_world@V((r*C(a),0,r*S(a))) if 0 else V(R.location)+Matrix.Rotation(-R.rotation_euler.y,3,'Y').inverted()@V((r*C(a),0,r*S(a)))
def steer(R,S_,t,strain=1,**k):
    th=.55*math.sin(t*.9)*ss(0,1,t)+.10*noise.noise(V((t*4,0,0)));R.rotation_euler=(0,-th,0);c=V(R.location);g=[c+V((s*.60*C(b+s*0),.03,.60*S(b))) for s,b in((1,.35+th),(-1,.35-th))];S_(t,g,strain,**k)
@shot('d07','b22-.3',K,10)
def d07(T):
    "one old soldier left standing"
    R,cl=bridge();S_=Pilot();fl=point((-3.6,2.5,2.6),0,'#ff5a28',.3);B_=Booms(3);P=Plume(B_,lambda t:(-4.2,3.5,.4),22,.55,1.7,(0,0,1.5),1,.4,4,1.8,.9);P2=Plume(B_,lambda t:(4.4,6,.2),20,.7,2.0,(0,0,1.6),1,.4,5,1.8,.9);sp=sparks((1.8,1.0,4.6),60,3,dirn=(0,0,-1),r=.012,sp=2);cl.location=(0,-1500,-420);cl.rotation_euler=(-.42,0,.1);area((-1.8,-2.6,3.0),(0,-.2,1.7),1,190,'#ff9a60');area((2.2,1.8,3.2),(0,0,1.8),1,160,'#8fb0ff');mv=dolly((-3.1,-3.0,1.75),(-2.3,-2.6,1.85),(0,-.35,1.6),lens=27)
    def up(t,T):steer(R,S_,t,1,nod=.12,look=.1);P(t);P2(t);sp(t,1 if t%1.7<.7 else 0);fl.data.energy=420*(.8+.5*noise.noise(V((t*7,0,0))));mv(t/T,t);look(mv.o,(0,-.35,1.6),.12+.05*math.sin(t*.9))
    return up
@shot('d08','b22+3.6',K,10)
def d08(T):
    "the lights of the city coming up at him"
    R,cl=bridge();S_=Pilot();sp=sparks((-1.8,-1.0,4.6),50,3,dirn=(0,0,-1),r=.012,sp=2);area((-3,2.5,3.2),(0,0,2),1,160,'#ff7a40');mv=dolly((1.15,2.7,2.75),(.85,2.1,2.65),(0,-6,1.7),lens=24)
    def up(t,T):steer(R,S_,t,1);u=t/T;cl.location=(-60*u,-1500+420*u,-420+250*u);cl.rotation_euler=(-.42-.10*u,.06*u,.1);sp(t,1 if t%1.3<.5 else 0);mv(u,t);look(mv.o,(0,-6,1.7),-.14-.05*math.sin(t*.8))
    return up
@shot('d09','b22+7.3',K,12)
def d09(T):
    "he was trying to miss"
    R,cl=bridge();S_=Pilot();area((-1.1,-2.2,1.5),(0,-.3,1.85),.4,60,'#ffc080');area((1.5,.9,2.9),(0,0,1.9),.6,110,'#8fb0ff');l=point((1.6,.9,2.7),60,'#ff5a28',.2);l.data['e']=60;cl.location=(0,-1500,-700);sp=sparks((.9,.8,3.4),50,3,dirn=(0,0,-1),r=.008,sp=2);mv=dolly((-.85,-2.15,2.14),(-.55,-1.80,2.20),(0,-.25,1.86),lens=36)
    def up(t,T):steer(R,S_,t,1.6,nod=.10+.1*math.sin(t*1.3),look=.12*math.sin(t*.8),mouth=.6+.4*math.sin(t*2.1));flick(l,t);sp(t,1 if t%1.5<.6 else 0);mv(t/T,t);look(mv.o,(0,-.25,1.86),.10*math.sin(t*.9))
    return up
def gunset(at=(-250,900,620),k=1,flood=1,y=230,seed=5):
    "the hill, with a cannon that can turn and aim"
    M=night(1.0,ridge=False,rocks_=150,seed=seed);Gun.parts(CAN,165);c=Gun((0,y,-6),k,.0);c.aim(V(at));area((-90,y-110,4),(0,y,70),16,8e5*flood,'#ffc88a');area((95,y-80,6),(0,y,80),16,5.5e5*flood,'#ffb070');area((-60,y+120,110),(0,y,90),24,9e5,'#7fa8ff');faraway(700,(420,680));return M,c
@shot('d10','b23-.4',K,10)
def d10(T):
    "it was right above us"
    M,c=gunset((-500,900,430));W=Wreck(lambda t:((-520+30*t,900,430-26*t),(.45,.5+.05*t,.9)),75);l=lamp((-60,60,70),(0,0,1),16000,s=14);an=ash(200,(12,12,6),(0,-1,3),r=.008);mv=dolly((-3,-9,1.4),(-2,-8,1.6),(-20,120,58),lens=22)
    def up(t,T):W(t);flick(l,t);an(t);mv(t/T,t)
    return up
def hatchset():
    "high on the cannon's side: a grated walkway, a round hatch, machinery behind it"
    HAZE.update(c='#0a1226',e=.5);starworld(1.0,'#22345e',1.0);W=pm('hull','metal_plate_02',.22,'#7a6a5a',.5,.5,rough=.5,metal=.7);K=pbr('hpipe','#4a3a2c',.5,.8,.7,'#a08a70',scale=3);D=pbr('door','#6a4a2c',.42,.85,.7,'#c8a070',scale=5)
    for i in range(-3,4):
        for z in range(-1,4):
            if not(i==0 and z==1):box(1.36,.3,1.36,'#765',(i*1.4,.62,-.05+z*1.4),m=W,bev=.03)
    bm=bmesh.new();n=64;o=[bm.verts.new((.72*max(-1,min(1,1.42*C(a))),.47,1.35+.72*max(-1,min(1,1.42*S(a))))) for a in np.linspace(0,2*PI,n,endpoint=False)];i_=[bm.verts.new((.46*C(a),.47,1.35+.46*S(a))) for a in np.linspace(0,2*PI,n,endpoint=False)];d_=[bm.verts.new((.46*C(a),.95,1.35+.46*S(a))) for a in np.linspace(0,2*PI,n,endpoint=False)]
    for j in range(n):k=(j+1)%n;bm.faces.new((o[j],o[k],i_[k],i_[j]));bm.faces.new((i_[j],i_[k],d_[k],d_[j]))
    me=bpy.data.meshes.new('frame');bm.to_mesh(me);bm.free();me.materials.append(W);link(bpy.data.objects.new('frame',me));tube([(.50*C(a),.45,1.35+.50*S(a)) for a in np.linspace(0,2*PI,65)],.035,12,'#654',K)
    dr=link(bpy.data.objects.new('door',None));O=[cyl((-.48,-.05,0),(-.48,.03,0),.475,.475,64,'#654',D,.012),tube([(-.48+.20*C(a),-.10,.20*S(a)) for a in np.linspace(0,2*PI,49)],.018,10,'#222',K),cyl((-.48,-.10,0),(-.48,-.05,0),.05,.05,20,'#222',K)]+[beam((-.48,-.10,0),(-.48+.2*C(a),-.10,.2*S(a)),.02,.02,'#222',K,.003) for a in(0,2.1,4.2)]+[cyl((-.48+.40*C(a),-.07,.40*S(a)),(-.48+.40*C(a),-.045,.40*S(a)),.022,.022,8,'#222',K) for a in np.linspace(0,2*PI,12,endpoint=False)]
    for q in O:q.parent=dr
    dr.location=(.48,.45,1.35);[box(1.05,.05,.03,'#444',(x*1.1,-.2+y*.11,-.015),m=K,bev=.003) for x in range(-3,4) for y in range(-9,6)];[cyl((-4,-1.25,z),(4,-1.25,z),.02,.02,10,'#444',K) for z in(.5,.98)];[cyl((x,-1.25,0),(x,-1.25,.98),.018,.018,10,'#444',K) for x in range(-4,5)];[tube([(x,.42,-1),(x,.42,5)],r,12,'#543',K) for x,r in((-1.05,.06),(-1.22,.035),(1.2,.07),(1.42,.04))]
    sphere(.06,em('slamp','#ffb060',30),(-.95,.32,2.35),12);point((-.95,.15,2.3),75,'#ffb060',.06);faraway(500,(-500,-120),(-400,400),(-100,-80),3);return dr
@shot('d11','b24-.3',A,10)
def d11(T):
    "the hatch was stuck"
    dr=hatchset();tu=Player('tunde','62_08',(-.42,-.16,0),PI+.25,1.5,2,walk=False,browDown=.4);il=Player('ilse','77_02',(.62,-.18,0),PI-.55,1,5,walk=False,browDown=.7,mouthPress=.4);h=headset(tu.H);w=wrench();sp=sparks((-.12,.34,1.42),40,3,dirn=(-.3,-1,.3),r=.004,sp=1.8);l=lamp((-3,-5,4),(0,0,1.3),420,s=1.6);area((2.2,-1.2,2.6),(0,.2,1.3),.8,55,'#8fb8ff');mv=dolly((-1.9,-2.5,1.75),(-1.4,-2.2,1.65),(.05,.1,1.28),lens=28,shake=.006)
    def up(t,T):
        flick(l,t);u=(t*1.25)%1;s=ss(0,.45,u)*(1-ss(.52,.60,u));hit=math.exp(-((u-.60)%1)*14) if t>.4 else 0;tu(t);e=V((-.12,.26,1.46))*(1-s)+V((-.52,-.30,1.98))*s;tu.grab('r',tuple(e),pole=(.5,.6,-.6),dirn=tuple(mix((.5,1,.1),(.1,.2,1),s)),curl=.95);tu.grab('l',(-.30,.30,1.12),dirn=(.2,1,.2),curl=.3);hold(tu.H,w,'r',tilt=(-1.2,0,0));h();v=((t+.35)*1.25)%1;q=ss(.45,.62,v)*(1-ss(.70,1,v));il.at=(.62-.10*q,-.18+.17*q,0);il(t);il.H.PM={};il.H.hand('l',(-.18,-.34,1.18));sp(t,1 if hit>.25 else 0);dr.location=V((.48,.45,1.35))+V((0,.012*hit,0));mv(t/T,t);mv.o.location+=V((0,0,.012*hit*math.sin(t*90)))
    return up
@shot('d12','b24+3.6',A,10)
def d12(T):
    "and it opened"
    dr=hatchset();tu=Player('tunde','77_02',(-.45,-.34,0),PI+.1,1,2,walk=False,browInnerUp=.5);il=Player('ilse','77_02',(.50,-.52,0),PI-.2,4,5,walk=False,browDown=.4);h=headset(tu.H);bl=point((0,.62,1.35),0,'#8fdcff',.06);g=em('in','#bfeaff',5);sphere(.022,g,(0,.80,1.35),24);[box(1.4,.05,1.4,'#222',(0,1.25,1.35),m=pm('hback','metal_plate_02',.5,'#5a5048',.5,.4,rough=.4,metal=.8),bev=0)];CUx=pbr('cuh','#a8602c',.35,1,.5,'#ffc090',scale=300);[tube([(q*C(a),1.0+.06*(i%3),1.35+q*S(a)) for a in np.linspace(0,2*PI,49)],.018,10,'#a63',CUx) for i,q in enumerate((.14,.21,.28,.35,.42))];l=lamp((-3,-5,4),(0,0,1.3),200,s=1.6);S_=dust('#c8d8e0',10,lum=.9,thick=.2);mv=dolly((.9,-2.4,1.85),(.35,-2.0,1.75),(-.05,.3,1.38),lens=30)
    def up(t,T):flick(l,t);k=ease((t-.25)/1.1);dr.rotation_euler=(0,0,2.0*k);bl.data.energy=150*k;tu(t,look=(0,.9,1.35),eyeWide=.5*k);il(t,look=(0,.9,1.35),eyeWide=.4*k);h();S_([(V((.35*C(i*2.4)*(.6+u),.30-.9*u,1.35+.35*S(i*2.4)*(.6+u))),u,.34) for i in range(10) for u in [min(1,max(-1,(t-.35-.05*i)/1.5))]]);mv(t/T,t)
    return up
def chamber(k=.055,rings=True):
    "inside: fins, copper, and the cup"
    m=heartset();bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=0;S0=link(bpy.data.objects.new('cup',None));O=cupparts(m,k*2.0);[alpha(o,0) for o in O];b,g=splinter(.050);b.location=g.location=(0,0,.012);[setattr(o,'parent',S0) for o in O+[b,g]];CU=pbr('cu','#a8602c',.35,1,.5,'#ffc090',scale=400);K=pbr('fin','#4a4e54',.35,.9,.6,'#b8bcc4',scale=400)
    for i in range(28):
        a=i/28*2*PI
        if S(a)<-.72:continue
        b_=box(.012,.20,.42,'#555',(.36*C(a),.36*S(a),0),m=K if i%2 else CU,bev=.002);b_.rotation_euler=(0,0,a+PI/2+PI/2)
    [tube([(r*C(a),r*S(a),z) for a in np.linspace(0,2*PI,65)],.012,10,'#a63',CU) for r,z in(((.27,-.17),(.27,.18),(.255,.05)) if rings else ((.27,-.17),))];cyl((0,0,-.40),(0,0,-.075),.10,.05,40,'#555',K,.004);return S0,g
@shot('d13','b25-.3',K,14)
def d13(T):
    "a splinter no longer than an eyelash, shining"
    C0,g=chamber();alpha(g,1);l=point((0,0,.05),2.2,'#8fdcff',.012);area((-.25,-.35,.30),(0,0,0),.12,1.6,'#ffe0b0');area((.25,.1,.25),(0,0,0),.12,1.2,'#8fb8ff');d=dusty(60,(.3,.3,.25),(0,0,.06),r=.0005,col='#cfeeff',es=10);mv=dolly((.17,-.30,.16),(.06,-.215,.115),(0,0,0),lens=40)
    def up(t,T):alpha(g,1+.35*math.sin(t*7)+.2*math.sin(t*17));l.data.energy=2.0*(1+.25*math.sin(t*7));d(t*.15);mv(t/T,t)
    return up
@shot('d14','b25+4.2',A,12)
def d14(T):
    "my bare hand"
    C0,g=chamber(rings=False);C0.location=(0,0,1.35);[setattr(o,'location',o.location+V((0,0,1.35))) for o in bpy.data.objects if o.parent is None and o.type=='MESH' and o.location.z<1 and o!=C0 and max(o.dimensions)<.9 or o.name.startswith('tubeX')];alpha(g,1);H=who('tunde');p=Player(H,'77_02',(-.12,-.78,1.35-H.h+.16),PI,1,2,walk=False);h=headset(H);l=point((0,-.02,1.41),5,'#8fdcff',.02);area((-.8,-.3,2.0),(-.1,-.7,1.5),.3,30,'#ffc890');area((.5,.1,1.9),(-.1,-.7,1.6),.3,14,'#9fd0ff');mv=dolly((.15,.29,1.47),(.10,.25,1.45),(-.05,-.5,1.40),lens=24)
    def up(t,T):
        u=ease(t/(T*.95));p(t,look=(0,0,1.36),browInnerUp=.7,eyeWide=.4,mouthPress=.4,eyeSquint=.2);e=V((.02,-.40,1.20))*(1-u)+V((.035,-.115,1.345))*u;p.grab('r',tuple(e),pole=(.4,-.2,-1),dirn=(-.1,1,.10),curl=.30);H.curl('r',.30,.15);h();alpha(g,1+.35*math.sin(t*7));l.data.energy=5*(1+.25*math.sin(t*7));mv(t/T,t)
    return up
@shot('d15','b26-.2',A,14)
def d15(T):
    "I turned the cup around"
    C0,g=chamber();alpha(g,1);H=who('tunde');z0=-.02;p=Player(H,'77_02',(-.18,-.62,z0-1.18),PI,1,2,walk=False);l=point((0,0,.06),2.4,'#8fdcff',.012);area((-.25,-.35,.35),(0,-.05,0),.12,2.2,'#ffe0b0');mv=dolly((.27,-.16,.24),(.24,-.18,.20),(0,-.03,.0),lens=34)
    def up(t,T):u=ease((t-.5)/1.7);C0.rotation_euler=(0,PI*u,0);p(t);a=-.5+1.6*u;p.grab('r',(.045+.05*C(a)*.4,-.165,.005+.03*S(a)),pole=(.4,-.2,-1),dirn=(-.25,1,.05),curl=.6);H.turn('hand_r',0,0,0) if 0 else None;H.curl('r',.62,.45);k=1-.8*u;alpha(g,(1+.3*math.sin(t*7))*k+1.6*ss(.9,1,u));l.data.energy=2.2*(k+1.5*ss(.9,1,u));mv(t/T,t)
    return up
# ---- the breath
class Flow:
    "light going the wrong way: streaks that run out of the sky and into the barrels"
    def __init__(s,n=260,r=.8,L=60,col='#9fe4ff',es=26,seed=3):
        m=live('flow',col,es);bm=bmesh.new();bmesh.ops.create_cone(bm,segments=6,radius1=1,radius2=.15,depth=L/r);me=bpy.data.meshes.new('fl');bm.to_mesh(me);bm.free();me.materials.append(m);g=np.random.default_rng(seed);s.O=[(link(bpy.data.objects.new('fl',me)),g.random(4)) for _ in range(n)];s.r=r
        for o,_ in s.O:o.visible_shadow=False
    def __call__(s,t,tips,src,wide,on=1,sp=.55):
        for i,(o,q) in enumerate(s.O):
            u=(q[0]+t*sp*(.7+.6*q[3]))%1;w=u*u;e=V(tips[i%len(tips)]);a=q[1]*2*PI+.8*w;d=V(src)-e;d_=d.normalized();x=d_.orthogonal().normalized();y=d_.cross(x);f=lambda v:e+d*(1-v)+(x*C(q[1]*2*PI+.8*v)+y*S(q[1]*2*PI+.8*v))*wide*(1-v)**1.6*(.15+.85*q[2]);A_,B_=f(w),f(min(1,w+.02));o.location=A_;o.rotation_euler=(B_-A_).to_track_quat('Z','Y').to_euler();k=s.r*(1-.7*w);o.scale=(k,k,s.r*(.4+1.1*w));alpha(o,on*math.sin(PI*min(1,u*1.0))*(.35+.65*w))
def breathing(at=(-250,900,560),**k):
    M,c=gunset(at,**k);T_=c.tips();m=live('mouth','#8fdcff',30);S_=[sphere(5,m,tuple(x),24) for x in T_];l=point(tuple(sum(T_,V())/4+V((0,-22,0))),0,'#7fd0ff',14);return M,c,T_,S_,l
@shot('d16','b26+2.9',A,10)
def d16(T):
    "the cannon breathed in"
    M,c,T_,S_,l=breathing();P,X=trio(M,tunde=False,ilse=False,pos=dict(general=(-1.3,0,PI-.1)));f=Flow(260);an=ash(260,(14,14,7),(0,0,3.4),r=.009,v=-.0);D=dusty(200,(14,18,5),(0,4,2.4),r=.010,col='#c8b8a0',es=.5);mv=dolly((-3.4,-8.2,1.5),(-2.8,-7.4,1.6),(-3,120,52),lens=20)
    def up(t,T):k=ss(.9,3.0,t);f(t,T_,(-300,900,640),170,k,.35+.2*k);[alpha(s,.05+1.3*k) for s in S_];[setattr(s,'scale',(1.35-.35*k,)*3) for s in S_];l.data.energy=9e5*k;P['general'](t,look=(-10,230,130));ride(X);an(t);D(t);mv(t/T,t)
    return up
@shot('d17','b28+1.4',A,10)
def d17(T):
    "it ran down out of the sky and into the barrels"
    M,c,T_,S_,l=breathing();f=Flow(520,.7,60);W=Wreck(lambda t:((-250+14*t,900,520-10*t),(.45,.5+.03*t,.9)),70);t0=sum(T_,V())/4;mv=dolly(tuple(t0+V((-95,-120,-40))),tuple(t0+V((-70,-105,-34))),tuple(t0+V((-12,40,10))),lens=26)
    def up(t,T):f(t,T_,(-250,900,520),190,1,.55);W(t);[alpha(s,1.4+.3*math.sin(t*11)) for s in S_];l.data.energy=1.3e6;mv(t/T,t)
    return up
class Lift:
    "loose ground getting up and flying: grit and stones that rise, gather speed and go"
    def __init__(s,M,n=420,box_=(16,16),to=(0,200,110),seed=4):
        g=np.random.default_rng(seed);p=gltf('namaqualand_boulder_05',1);[regrade_m(m,sat=.4,val=.9,tint='#8a8078',rough=.95) for m in p.data.materials];park(p);s.to=V(to);s.O=[]
        for i in range(n):x,y=g.uniform(-.5,.5)*box_[0],g.uniform(-.35,.65)*box_[1];s.O.append((inst(p,(0,0,-900),0,float(.008+.05*g.random()**4)),V((x,y,M.h(x,y)+.01)),g.random(4)))
        s.D=dust('#a08a74',26,lum=.30,thick=.26);s.Q=[(V((g.uniform(-.6,.6)*box_[0],g.uniform(-.3,.8)*box_[1],0)),g.random()) for _ in range(26)];s.M=M
    def __call__(s,t,t0=.3):
        for o,p,q in s.O:
            u=t-t0-1.6*q[0];o.location=p if u<0 else p+V((.05*math.sin(u*5+q[1]*9),0,.10*u))+(s.to-p).normalized()*(1.1+2*q[2])*u*u*(1+.6*u);o.rotation_euler=(q[1]*6+max(0,u)*4*q[2],q[2]*6+max(0,u)*3,q[3]*6)
        s.D([(V((p.x,p.y,s.M.h(p.x,p.y)+.1))+(s.to-p).normalized()*(5*u*u)+V((0,0,.5*u)),u,1.0) for p,r in s.Q for u in [(((t-t0)*.45+r)%1) if t>t0+.8*r else -1]])
@shot('d18','b28+5.0',A,10)
def d18(T):
    "all the loose dust on that hill got up and flew toward it"
    M,c,T_,S_,l=breathing();P,X=trio(M,tunde=False,pos=dict(general=(-.9,.3,PI-.15),ilse=(.7,.8,PI+.1))) if 0 else trio(M,tunde=False,ilse=False,pos=dict(general=(-.9,.3,PI-.15)));L=Lift(M,460);f=Flow(320);area((-5,-4,5),(0,1,1),2,150,'#ffc890');blue=area((0,40,40),(0,0,1),14,14000,'#8fd8ff');mv=dolly((.9,-4.6,.42),(.5,-4.0,.62),(-1,30,10),lens=24)
    def up(t,T):L(t);f(t,T_,(-300,900,640),170,1,.5);[alpha(s,1.3) for s in S_];l.data.energy=9e5;P['general'](t,look=(-5,230,110));ride(X);mv(t/T,t)
    return up
@shot('d19','b28+8.0',K,12)
def d19(T):
    "Reyes, with the ground leaving round him"
    M,c=hill(1.0,(-60,190,-6));P,X=trio(M,ilse=False,tunde=False,pos=dict(general=(0,0,.1)));p=P['general'];z=p.H.h+M.h(0,0);bl=area((-1.5,-5,4),(0,0,z-.1),1.4,150,'#8fd8ff');an=ash(260,(4,4,3),(0,0,z-.2),r=.007,v=-1.3,col='#b0a090');key(z,0,0,.45);mv=dolly((.50,-1.15,z-.12),(.40,-1.0,z-.10),(0,0,z-.13),lens=38)
    def up(t,T):bl.data.energy=150*(1+.3*math.sin(t*9));p(t,look=(-1,-6,z+1.7),eyeWide=.7,noblink=1,browOuterUp=.4,jawOpen=.10);ride(X);an(t);mv(t/T,t)
    return up
JERK=lambda t,t0:math.exp(-max(0,t-t0)*2.2)*math.sin(max(0,t-t0)*13)
@shot('d20','b29-.4',A,10)
def d20(T):
    "that enormous burning thing gave a jerk, like a fish when it feels the hook"
    starworld(1.1);t0=2.0;path=lambda t:((.5*min(t,t0)+.35*JERK(t,t0),0,1.2-.75*min(t,t0)-.16*max(0,t-t0)+.55*ss(t0,t0+.25,t)*math.exp(-max(0,t-t0)*1.6)),(.35+.06*min(t,t0)-.42*ss(t0,t0+.5,t)+.16*JERK(t,t0),.5+.07*t+.22*JERK(t,t0+.05),.75));W=Wreck(path,3.0,n=60);f=Flow(200,.022,1.1);B_=W.B;g=np.random.default_rng(3);[B_.fire(t0+.05+.12*i,(1.0+g.uniform(-1,1),g.uniform(-1,1),-.3+g.uniform(-.8,.8)),.5,1.2) for i in range(5)];sun((.6,.7,-.4),1.4,'#9fb8ff');R=rocks(60,V((.8,.8,.6)),(.02,.10),4,tint='#3a3230');mv=dolly((-3.6,-11,1.8),(-2.6,-10.4,1.2),(.4,0,.2),(.8,0,-.2),lens=31)
    def up(t,T):
        W(t);B_(t);p=V(path(t)[0]);f(t,[(-9,-9,-14)],tuple(p),1.8,ss(0,.8,t),.5)
        for r,v in R:u=max(0,t-t0);r.hide_render=u<=0;r.location=V((1.0,-.2,-.3))+v*4.2*u+V((0,0,-.5*u*u));r.rotation_euler=(v.x*u*9,v.y*u*9,0)
        mv(t/T,t);mv.o.location+=V((0,0,.06*JERK(t,t0)))
    return up
@shot('d21','b30-.3',K,10)
def d21(T):
    "it didn't stop falling, but it slowed"
    M,c,T_,S_,l=breathing((-430,900,330));f=Flow(360,.8,70);W=Wreck(lambda t:((-430+14*t,900,300-7*t),(.12,.35+.02*t,.9)),95);lm=lamp((-60,60,70),(0,0,1),14000,s=14);P,X=trio(M,pos=dict(general=(-1.5,0,PI+.1),ilse=(-.4,.6,PI),tunde=(8,0,0)),tunde=False);mv=dolly((-3.2,-7,1.0),(-2.6,-6.2,1.2),(-28,120,48),lens=22)
    def up(t,T):f(t,T_,(-430,900,300),130,1,.6);W(t);[alpha(s,1.3) for s in S_];l.data.energy=9e5;flick(lm,t);[p(t,look=(-40,200,80)) for p in P.values()];ride(X);mv(t/T,t)
    return up
# ---- over the city, and down
@shot('d22','b31-.3',A,10)
def d22(T):
    "it came over the city so low that it put out every window"
    street(seed=5);P=[]
    for i,(n,c,x,y,r,st) in enumerate((('girl','105_32',-.9,2.2,2.9,2.5),('worker','113_07',1.4,5.5,.2,1),('worker3','113_07',-1.6,8.5,-.1,.6),('worker2','113_07',.4,11,.1,1.4))):P.append(Player(n,c,(x,y,0),r,st,i,browInnerUp=.7,jawOpen=.3,eyeWide=.4))
    Wr=Wreck(lambda t:((-14+3*t,150-34*t,40-.8*t),(.05,.10,.12)),19,n=40);l=area((0,20,26),(0,8,0),14,0,'#ff7a30');mv=dolly((.3,-3.2,1.0),(.1,-3.6,.9),(0,20,8.5),(0,16,12),lens=20,shake=.02)
    def up(t,T):
        Wr(t);[p(t) for p in P];k=ss(.6,2.6,t);l.data.energy=30000*k*(.8+.3*noise.noise(V((t*8,0,0))));m=bpy.data.materials.get('winl')
        for n_ in m.node_tree.nodes:
            if n_.type=='BSDF_PRINCIPLED':n_.inputs['Emission Strength'].default_value=3.2*(1-ss(2.2,2.5,t))*(1 if t<1.9 else .5+.5*float(math.sin(t*60)>0))
        mv(t/T,t)
    return up
@shot('d23','b31+3.7',A,10)
def d23(T):
    "people lay flat in the streets"
    street(seed=9,lit=.02);P=[]
    for i,(n,x,y,r) in enumerate((('girl',-1.0,.2,.35),('worker2',1.0,.5,-.3),('worker',-2.3,2.6,.6),('worker3',2.2,3.0,-.5))):
        H=who(n);H.stand();H.rig.location=(x,y,.13);H.rig.rotation_euler=(PI/2,0,r);[H.hand(q,(s*.13,.06,H.h-.08+.02*s),pole=(1,-.3,-.2),dirn=(-s*.5,.2,1)) for q,s in(('l',1),('r',-1))];H.foot('l',(.13,.0,.10));P.append((H,Act(H,i,dict(browInnerUp=.7,eyeWide=.4))))
    Wr=Wreck(lambda t:((-12+2*t,46-15*t,17-.2*t),(.03,.08+.02*t,.1)),16,n=44,B=Booms(6));l=area((0,8,14),(0,1,0),12,5200,'#ff7a30');E_=ash(260,(12,14,8),(0,3,4),seed=8,col='#ff7a30',r=.02,v=1.6,glow_=9);mv=dolly((.2,-3.4,.75),(-.2,-2.9,.80),(0,3,1.0),(0,3,1.6),lens=22,shake=.02)
    def up(t,T):Wr(t);l.data.energy=5200*(.8+.35*noise.noise(V((t*8,0,0))));[a(t,yaw=.5*math.sin(t+i),pitch=-.45) for i,(H,a) in enumerate(P)];E_(t);mv(t/T,t)
    return up
@shot('d24','b31+7.4',A,10)
def d24(T):
    "all black iron and fire, with pieces dripping off it"
    HAZE.update(c='#0a1226',e=.5);starworld(.8);box(9000,9000,1,'#222',(0,1500,-1),m=pm('salt2','red_laterite_soil_stones',.02,'#5a564e',.5,.3),bev=0);town(0,700,1500,2100,seed=4,lit=.30);W=Wreck(lambda t:((-120+30*t,520-70*t,205-5*t),(.04,.10+.02*t,.25)),95,n=60);g=np.random.default_rng(3);rk=rocks(26,V((1,1,1)),(1.4,3.4),4,tint='#3a2a22');hot=em('hot','#ff7a28',12);D=[(r,sphere(float(g.uniform(1.2,2.6)),hot,(0,0,-900),12),g.random(4)) for r,_ in rk];sun((.4,.6,-.6),.6,'#8fa8e0');mv=dolly((-330,-170,190),(-250,-230,165),(-60,420,130),(0,260,130),lens=26)
    def up(t,T):
        W(t)
        for r,s,q in D:
            u=(t*.30+q[0])%1*3.2;b=t-u;p=W.pt(b,((q[1]-.5)*2.2,(q[2]-.5)*2,-.5))+V((0,-20*u,-9.8*1.6*u*u));z=p.z<1;r.location=p;s.location=p+V((0,0,.6));r.hide_render=s.hide_render=bool(z);r.rotation_euler=(u*3,u*2,q[3]*6)
        mv(t/T,t)
    return up
def desert(top='#0a1024',low='#2a2030',st=1.0,e=2.4,sun_=(2.75,.05),hz=.86,tint='#a89078'):
    marssky(sun_,low=low,top=top,st=st,energy=e);sun((.8,.25,-.55),2.0,'#ff9c80');return torn(low,.75,0)
class Cloud:
    "a wall of dust that boils up along a line and keeps climbing"
    def __init__(s,n=60,col='#a88468',lum=.55,seed=3,thick=.42):s.D=dust(col,n,lum=lum,thick=thick);g=np.random.default_rng(seed);s.q=g.random((n,5));s.n=n
    def __call__(s,t,src,r,rise,wide,life=4):
        P=[]
        for i,q in enumerate(s.q):
            u=((t/life)+q[0])%1;b=t-u*life;p=V(src(b)) if b>0 else None;P.append((p+V(((q[1]-.5)*wide*(1+2*u),(q[2]-.5)*wide*(.5+u),rise*u**.8*(.4+q[3]))),u,r*(.6+.8*q[4])) if p is not None else (V((0,0,0)),-1,1))
        s.D(P)
@shot('d25','b32-.3',A,10)
def d25(T):
    "past them, and down on the open desert"
    desert(low='#a8604c',top='#1a2850');faraway(500,(-1400,-900),(-900,900),(0,20),4);W=Wreck(lambda t:((-160+20*t,1500-150*t,330-46*t),(.16-.02*t,.08,.10)),150,n=60);mv=dolly((-300,-260,30),(-280,-240,34),(-120,1200,240),(-80,700,110),lens=30)
    def up(t,T):W(t);mv(t/T,t)
    return up
@shot('d26','b32+3.0',A,10)
def d26(T):
    "it put out two of its claws, as you'd put out your hands"
    desert(low='#a8604c',top='#1a2850');t0=2.2;v=110;path=lambda t:((0,420-v*min(t,t0)-(v*.8)*(1-math.exp(-max(0,t-t0)*.7))/.7,max(96,215-54*t) if t<t0 else 96-14*ss(t0,t0+1,t)+9*JERK(t,t0)),(.10-.14*ss(t0,t0+.8,t)+.04*JERK(t,t0),.06*JERK(t,t0),.06));W=Wreck(path,120,n=60);C1,C2=Cloud(46,seed=3),Cloud(46,seed=4);B_=W.B;[B_.fire(t0+.02+.16*i,(-70+140*(i%2),420-v*t0-150-i*16,16),30+6*i,1.5) for i in range(5)];mv=dolly((-420,-330,34),(-400,-420,44),(0,260,120),(0,-10,60),lens=28,shake=.4)
    def up(t,T):
        W(t);B_(t);f=lambda x:(lambda b:None if False else (x,path(b+t0)[0][1]-130,4))
        for c,x in((C1,-78),(C2,78)):c(t-t0,f(x),62,190,60,3.4)
        mv(t/T,t);mv.o.location+=V((0,0,3.2*JERK(t,t0)))
    return up
@shot('d27','b32+7.0',A,10)
def d27(T):
    "the claws go into the ground"
    desert(low='#a8604c',top='#1a2850');v=95;path=lambda t:((0,250-v*(1-math.exp(-t*.35))/.35,84-3*t+3*math.sin(t*7)*math.exp(-t*.3)),(-.05+.012*math.sin(t*9),.02*math.sin(t*7),.04));W=Wreck(path,120,n=56);C1,C2=Cloud(56,seed=5),Cloud(56,seed=6);R=rocks(70,V((1,1,1)),(2,7),7,tint='#6a5444');g=np.random.default_rng(4);q=g.random((70,4));mv=dolly((95,-330,9),(120,-420,12),(0,60,55),(0,-120,50),lens=24,shake=.5)
    def up(t,T):
        W(t);[c(t+3,lambda b,x=x:(x,path(max(0,b-3))[0][1]-125,4),58,170,60,3.0) for c,x in((C1,-74),(C2,74))]
        for i,(r,_) in enumerate(R):u=((t+3)/2.6+q[i][0])%1*2.6;b=max(0,t-u);p=V((-74 if i%2 else 74,path(b)[0][1]-140,2))+V(((q[i][1]-.5)*70*u,-46*q[i][2]*u-20*u,(38+46*q[i][3])*u-19*u*u));r.location=p;r.hide_render=bool(p.z<0);r.rotation_euler=(u*5*q[i][1],u*4,u*3)
        mv(t/T,t)
    return up
def torn(col,amt=.55,rip=1):
    "open desert with nine kilometers of ditch ripped through it, banks thrown up either side, a mound pushed ahead of the ship"
    f=lambda n,a,b,p:np.concatenate([-(np.linspace(0,1,n)**p)[::-1][:-1]*a,np.linspace(0,1,n)**p*b]);X=f(110,4200,4200,2.3);Y=np.concatenate([np.linspace(-1700,-330,40)[:-1],np.linspace(-330,900,190)[:-1],900+8600*np.linspace(0,1,110)**1.9]);N=noise.noise;V_=[];Z=[]
    for y in Y:
        w=100*(1+.22*N(V((0,y*.006,3)))+.10*N(V((0,y*.03,5))));c=22*N(V((0,y*.0016,9)));k=ss(-230,-90,y)*rip
        for x in X:
            a=abs(x-c)/w*(1+.16*N(V((x*.02,y*.025,1)))+.07*N(V((x*.07,y*.08,2))));h=5*N(V((x*.004,y*.004,0)))+16*N(V((x*.0011,y*.0011,6)))*min(1,abs(x)/500)
            if a<3:
                r=N(V((x*.045,y*.05,4)))+.5*N(V((x*.12,y*.13,8)));q=-44*max(0,1-(a/.92)**2.4) if a<.92 else 0;b=30*math.exp(-((a-1.12)/.20)**2)*(1+.9*r);h+=(q+b+(5*r if a<1.5 else 0))*k
            m=math.exp(-((y+250)/60)**2)*math.exp(-(x/115)**2);h+=34*rip*m*(1+.6*N(V((x*.05,y*.05,7))));V_.append((x,y,h));Z.append(a*1.0 if k>.2 or m*rip>.2 else 9)
    n=len(X);F=[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(len(Y)-1) for j in range(n-1)];o=obj('torn',V_,F,haze(pm('dsalt','red_laterite_soil_stones',.09,'#c0a084',.9,.6),col=col,near=6000,far=12000,amt=amt),None,0);o.data.materials.append(haze(pm('dearth','rocks_ground_05' if os.path.isdir(AS+'/pbr/rocks_ground_05') else 'red_laterite_soil_stones',.12,'#8a604a',1.0,.5),col=col,near=6000,far=12000,amt=amt));me=o.data;me.polygons.foreach_set('material_index',[1 if Z[f[0]]<1.42 else 0 for f in F]);me.polygons.foreach_set('use_smooth',[True]*len(F))
    for m in me.materials:
        for b in [n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED']:
            for l in list(b.inputs['Roughness'].links):m.node_tree.links.remove(l)
            b.inputs['Roughness'].default_value=1;b.inputs['Specular IOR Level'].default_value=.03
    return o
def rest_(path=((0,0,58),(-.10,.10,.05)),k=120,fire=.6,B=None,smoke=1):return Wreck(lambda t:path,k,n=44,fire=fire,smoke=smoke,B=B,glow_=1)
PINK=dict(low='#d89a94',top='#5a5a80',st=.55,e=2.4,sun_=(2.75,.05))
def ground2(col,hole=160):
    "desert with room for the ditch"
    return haze(pm('dsalt','red_laterite_soil_stones',.02,'#b09a86',.8,.4),col=col,near=800,far=9000,amt=.86)
@shot('d28','b33-.3',K,10)
def d28(T):
    "it dug a ditch nine kilometers long"
    marssky(PINK['sun_'],low='#8a5a68',top='#2a3050',st=.9,energy=2.6);torn('#8a5a68');sun((.8,.25,-.50),7,'#ffb49c');W=rest_(((0,-60,48),(-.12,.10,.05)));C1=Cloud(64,'#a87a74',.36,3);C2=Cloud(56,'#a87a74',.34,4);mv=dolly((-430,-600,250),(-330,-680,330),(60,500,0),(60,800,0),lens=22)
    def up(t,T):W(t);C1(t+9,lambda b:(-90,((b*733)%1)*1500-150,10),110,300,160,8);C2(t+9,lambda b:(90,((b*517)%1)*3500-150,10),130,340,200,9);mv(t/T,t)
    return up
@shot('d29','b33+3.0',A,10)
def d29(T):
    "the ground jumped under us, once, and then again"
    M,c=hill(1.0,(70,170,-6));P=[Player(n,k,onground(M,x,y),r,s,i,walk=False,browInnerUp=.5,eyeWide=.5) for i,(n,k,x,y,r,s) in enumerate((('general','77_02',-1.0,0,.2,1),('ilse','77_02',.1,.5,-.1,2),('tunde','77_02',1.1,.1,-.3,3)))];X=[fieldcap(P[0].H),headset(P[2].H)];cup=mug();cup.location=V(onground(M,-1.7,-1.0));G=ash(300,(8,8,.5),(0,0,.2),r=.01,v=0,col='#b09a80');l=lamp((-8,-16,6),(0,0,1),1500,s=4);area((3,2,4),(0,0,1.2),1.5,160,'#8fb8ff');sm=[(o,o.location.copy()) for o in bpy.data.objects if o.name.startswith('tent')];mv=dolly((-.6,-4.6,.85),(-.4,-4.3,.9),(0,.2,1.05),lens=26)
    def up(t,T):
        J=[abs(JERK(t,a)) for a in(.5,1.9)];j=max(J);flick(l,t)
        for i,p in enumerate(P):
            p.at=(p.at[0],p.at[1],M.h(p.at[0],p.at[1])+.05*j);p(t,look=(-3,-9,1.6));H=p.H
            for b_ in('spine_01','spine_02'):A_=H._pm(b_).copy();R=(Matrix.Rotation(.20*j*(1 if i!=1 else -.8),3,'X')@Matrix.Rotation(.10*j*(-1)**i,3,'Y')@A_.to_3x3()).to_4x4();R.translation=A_.translation;H._set(b_,R)
            [H.hand(q,tuple(V((s*(.24+.25*j),-.12-.25*j,.80+.30*j))*(H.h/1.75))) for q,s in(('l',1),('r',-1))]
        [x() for x in X];cup.rotation_euler=(0,1.5*ss(.55,.95,t),t*0);cup.location=V(onground(M,-1.7,-1.0))+V((0,0,.12*J[0]+.04*ss(.55,.95,t)));G(t);[setattr(o,'location',q.location+V((0,0,.35*j))) for o,_,q in ()];mv(t/T,t);mv.o.location+=V((.03*JERK(t,.5),0,.14*JERK(t,.5)+.14*JERK(t,1.9)))
    return up
@shot('d30','b33+6.4',K,10)
def d30(T):
    "the dust went up as high as the clouds, and turned pink"
    marssky(PINK['sun_'],low='#e0a09a',top='#5a6090',st=.7,energy=1.5);torn('#d8948c',.7,0);W=rest_(((120,2300,40),(-.12,.10,.05)),150);C1=Cloud(70,'#f0a89c',1.0,3,.34);C2=Cloud(70,'#ffc0a8',1.15,4,.32);sun((.8,.35,-.42),4.5,'#ffac90');mv=dolly((-160,-40,14),(-120,0,30),(100,2300,330),(100,2300,430),lens=28)
    def up(t,T):
        k=.5+.5*t/T;W(t);C1(t+30,lambda b:(((b*773)%1-.5)*2600+120,2500+((b*331)%1)*500,40),330,900*k,300,26);C2(t+30,lambda b:(((b*419)%1-.5)*3400+120,2900+((b*233)%1)*700,60),420,1250*k,400,30);mv(t/T,t)
    return up
def dawnhill(cap=True):
    "the hill at first light, pink dust hanging over everything"
    HAZE.update(c='#d8988e',e=.42);marssky((2.9,.07),low='#e0a49c',top='#7078a0',st=.75,energy=1.5);M=Mars(seed=5,rocks=150,clear=1.6,ridge=False);HAZE.update(c='#cfa27c',e=.75);area((-6,-8,7),(0,0,1),5,420,'#ffd0bc');sun((.85,.35,-.24),3.4,'#ffb294');return M
@shot('d31','b34-.3',K,10)
def d31(T):
    "then everything was quiet"
    M=dawnhill();P=[Player(n,'77_02',onground(M,x,y),r,s,i,walk=False) for i,(n,x,y,r,s) in enumerate((('general',-1.2,0,PI-.1,1),('ilse',.1,.4,PI+.05,2),('tunde',1.3,.1,PI+.1,3)))];X=[fieldcap(P[0].H),headset(P[2].H)];W=rest_(((40,560,14),(-.12,.10,.05)),44,.5);C1=Cloud(40,'#e8b0a4',.62,3,.26);an=ash(200,(12,12,6),(0,0,3),r=.008,v=.22,col='#c8a8a0');mv=dolly((-.3,-6.6,1.25),(-.1,-6.0,1.35),(4,60,10),lens=26)
    def up(t,T):W(t);C1(t+30,lambda b:(((b*773)%1-.5)*700,620+((b*331)%1)*140,8),80,190,60,26);[p(t,look=(40,560,30)) for p in P];[x() for x in X];an(t);mv(t/T,t)
    return up
def lowest(H,c,q='r',yaw=0,at=(0,0,0)):
    "when and where the hand is nearest the ground"
    B=[]
    for t in np.arange(0,c['dur']-.1,.1):drive(H,c,t,yaw=yaw,at=at);M=H._pm('hand_'+q);p=V(at)+M.translation+M.to_3x3()@V((0,.10,0));B.append((p.z,t,p))
    return min(B,key=lambda x:x[0])
@shot('d32','b35-.25',A,10)
def d32(T):
    "he bent down, and picked up his cup"
    M=dawnhill();H=who('general');c=load('26_09');at=onground(M,0,0);z,t0,p=lowest(H,c,'r',.5,at);P=Player(H,'26_09',at,.5,max(0,t0-2.1),1);cap=fieldcap(H);cup=mug();lie=V((p.x,p.y,M.h(p.x,p.y)+.041));W=rest_(((90,560,14),(-.12,.10,.05)),44,.5);C1=Cloud(40,'#e8b0a4',.62,3,.26);an=ash(180,(8,8,5),(0,0,2),r=.007,v=.22,col='#c8a8a0');area((-2,-3,2.6),(0,0,1),1.2,70,'#ffe0cc');mv=dolly((-1.4,-3.5,.72),(-1.2,-3.1,.95),(0,0,.75),(0,0,1.05),lens=28)
    def up(t,T):
        P(t);cap();k=ss(2.05,2.25,t);W(t);C1(t+30,lambda b:(((b*773)%1-.5)*700,620+((b*331)%1)*140,8),80,190,60,26);an(t);H.PM={};h=V(at)+H._pm('hand_r')@V((0,.10,0));H.curl('r',.3+.6*k,.5)
        cup.location=lie*(1-k)+(h+V((0,0,-.03)))*k;cup.rotation_euler=(PI/2*(1-ss(2.1,3.0,t)),0,.6);mv(t/T,t)
    return up
@shot('d33','b35+3.3',K,12)
def d33(T):
    "I suppose we'd better go and see if anyone's hurt"
    M=dawnhill();P=Player('general','77_02',onground(M,0,0),.15,1,1,walk=False);z=P.H.h+M.h(0,0);cap=fieldcap(P.H);cup=mug();tu=Player('tunde','77_02',onground(M,1.0,1.1),-.1,3,3,walk=False);hs=headset(tu.H);an=ash(160,(5,5,3),(0,0,z-.3),r=.006,v=.2,col='#c8a8a0');area((-1.0,-1.6,z+.3),(0,0,z-.1),.6,26,'#ffe0cc');area((1.4,.9,z+.4),(0,0,z-.1),.6,40,'#ffa898');mv=dolly((-.55,-1.40,z-.12),(-.42,-1.14,z-.13),(.08,0,z-.17),lens=38)
    def up(t,T):P(t,look=(.8,-6,z-.2),talk=float(.35<t<3.6),mouthDimple=.2,browOuterUp=.25,browInnerUp=.15);P.grab('r',(-.10,-.30,z-.40),dirn=(.5,-1,.1),curl=.85);cup.location=(-.05,-.36,z-.445);cap();tu(t,look=(-.2,0,z-.1),browInnerUp=.4);hs();an(t);mv(t/T,t)
    return up
@shot('d34','b35~.1',K,10)
def d34(T):
    "the wreck, quiet, in the pink dust"
    marssky((2.75,.05),low='#e0a09a',top='#5a6090',st=.7,energy=1.5);torn('#e0a09a');sun((.8,.25,-.20),2.4,'#ffb49c');W=rest_(((0,-60,48),(-.12,.10,.05)),120,.5);C1=Cloud(60,'#e8b0a4',.55,3,.20);sun((.8,.35,-.45),4.5,'#ffac90');mv=dolly((-150,-560,16),(-90,-430,20),(0,-60,62),lens=30)
    def up(t,T):W(t);C1(t+30,lambda b:(((b*773)%1-.5)*900,250+((b*331)%1)*900,10),120,150,100,24);mv(t/T,t)
    return up
@shot('d35','b35~2.6',A,14)
def d35(T):
    "in the dark behind a broken window, somebody lifts his head"
    bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=0;E1.lair('#3a1008');[setattr(l,'energy',0) for l in bpy.data.lights];S_=Pilot((0,1.2,-.35));K=pm('hull2','metal_plate_02',.5,'#4a3e38',.5,.5,rough=.5,metal=.7);g=np.random.default_rng(6)
    for i in range(16):
        a=i/16*2*PI;r=1.32+.22*g.random();o=box(1.5,.12,1.1,'#443',(r*1.15*C(a),-.9,1.75+r*S(a)),(0,-a,0),m=K,bev=.02);o.rotation_euler=(g.uniform(-.12,.12),-a+g.uniform(-.25,.25),0)
    r_=area((-1.4,-2.6,2.6),(0,.6,1.9),.6,240,'#ffb0a0');b=point((.9,2.4,2.4),0,'#ff3a18',.1);f=area((.25,-.9,1.1),(0,.6,1.95),.25,0,'#ffd0b8');d=dusty(130,(2.4,2.4,2),(0,-.4,1.8),r=.0012,col='#ffc0b0',es=1.2);mv=dolly((-.10,-2.7,1.80),(-.04,-2.05,1.82),(0,.6,1.86),lens=38)
    def up(t,T):
        k=ease((t-1.0)/1.3);b.data.energy=420*(.3+.7*float(noise.noise(V((t*6,0,0)))>-.1));f.data.energy=170*ss(1.0,2.0,t);th=.05*math.sin(t);S_(t,[V((.62,.0,.72)),V((-.62,.1,.70))],.2,nod=.75*(1-k),look=.35*(1-k),mouth=.25*k);d(t*.4);mv(t/T,t)
    return up
