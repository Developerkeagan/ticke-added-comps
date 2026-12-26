"""Small Bones, Episode 1. Every shot, in order. Times come from the narration (timing.js)."""
from sets import *
# ================= ACT ONE: MARS
def march(T,n=3):pass
@shot('a01','start',fps=8)
def a01(T):
    starworld();H=hall(4);S=[]
    for i,(x,y) in enumerate(((0,-9.5),(-2.2,-11.5),(2.3,-11.8),(-4.2,-14),(4.4,-14.4),(0,-14.8))):
        o=exo() if i%2==0 else proto('a1e6be12',1.86);S.append((o,Walk(o,stride=.42,arms=.35 if i%2 else 0),V((x,y,0)),i))
    m=glb('e45e96a4',3.1,loc=(-1.1,-17.5,0));m2=glb('662b8d12',2.6,loc=(3.4,-18.5,0));spot((0,-26,7),(0,-8,1),26000,'#cfe4ff',.6);dolly_=dolly((.6,-1.2,.75),(.4,-2.2,.95),(0,-10,1.5),lens=30,focus=(0,-9,1.4));d=dusty(120,(12,10,5),(0,-8,2.5),r=.008)
    def up(t,T):
        for o,w,p,i in S:w(t*4.6+i*.9);o.location=p+V((0,t*1.05,0));o.rotation_euler=(0,0,PI)
        m.location.y=-17.5+t*1.05;m.rotation_euler.z=PI;m2.rotation_euler.z=PI;bpy.context.scene.frame_set(int(t*24)+20);d(t);dolly_(t/T,t)
    return up
@shot('a02','a1+3.3')
def a02(T):
    starworld();E,o,c=earth(10,(0,0,0),(-.75,.62,.12),rot=2.9,lights=1.5);mv=dolly((3,-31,3),(2,-26,2.6),(.6,0,.8),lens=42)
    def up(t,T):o.rotation_euler.z=2.9+t*.012;c.rotation_euler.z=2.9+t*.016;mv(t/T,t)
    return up
def chip(M,x=0,y=0,L_=.03):
    "one small bone, lifted out of the skeleton"
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components as cc
    f=fossil(.5);me=f.data;n=len(me.vertices);E=np.zeros(len(me.edges)*2,int);me.edges.foreach_get('vertices',E);E=E.reshape(-1,2);k,l=cc(coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),shape=(n,n)),directed=False);X=np.array([v.co for v in me.vertices]);best=None
    for i in np.argsort(-np.bincount(l))[:160]:
        q=X[l==i];d=np.sort(q.max(0)-q.min(0));sc=abs(d[2]/max(d[1],1e-6)-2.4)+(len(q)<250)*9+(d[2]<.012)*5
        if best is None or sc<best[0]:best=(sc,i,q)
    I=set(np.where(l==best[1])[0].tolist());o=link(f.copy());o.data=me.copy();bm=bmesh.new();bm.from_mesh(o.data);bm.verts.ensure_lookup_table();bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.index not in I],context='VERTS');bm.to_mesh(o.data);bm.free();park(f);q=best[2];ln=(q.max(0)-q.min(0)).max();o.data.transform(Matrix.Scale(L_/ln,4)@Matrix.Translation(-V((q.min(0)+q.max(0))/2)));o.location=(x,y,M.h(x,y)+.006);o.rotation_euler=(.5,1.2,.6);return o
@shot('a03','a2-.2',exp=.2)
def a03(T):
    marssky((-1.0,.35));M=Mars(fine=1.2,n=420,rocks=0);k=chip(M);ps=[inst(q,(x,y,M.h(x,y)-.004),r,s) for q,x,y,r,s in((M.kinds[2],.12,.08,1,.03),(M.kinds[3],-.10,.14,2,.045),(M.kinds[0],.2,.3,3,.08),(M.kinds[4],-.25,.4,1,.1),(M.kinds[1],-.06,-.05,1,.012),(M.kinds[2],.06,-.07,1,.009))];z=M.h(0,0);mv=dolly((.10,-.42,z+.20),(.03,-.20,z+.09),(0,0,z+.010),lens=85,focus=(0,0,z+.02),f=4)
    def up(t,T):alpha(k,.55*ss(2.2,T-.3,t)*(.75+.25*math.sin(t*3)));mv(t/T,t)
    return up
@shot('b01','b1-.6')
def b01(T):
    marssky((-.8,.5));M=Mars(cliff=16,rocks=240);D=Cliff(M);D.set(0);mv=dolly((-11,-16,5),(-7,-9,3.2),(1,16,6.5),(0,16,5),lens=26)
    def up(t,T):mv(t/T,t)
    return up
def wface(T,yaw=0):
    m=box(8,.1,6,'#10131c',(0,2.6,2),m=pbr('bk','#1a2032',.3,.7),bev=0);H=watcher();H.stand();z=H.h;area((-1.7,-1.8,z+.5),(0,0,z-.2),.8,95,'#ffe8d0');area((1.7,1.6,z+.4),(0,0,z-.2),1,190,'#7fc0ff');area((-1.5,1.9,z+.2),(0,0,z-.2),.8,90,'#8fd0ff');[tube(curve([(x,2.4,0),(x,2.4,3.4)],3),.02,6,'#fff',em('wl','#7fc8ff',10)) for x in(-1.6,-.8,.8,1.6)];return H,z,Act(H,2)
@shot('b02','b2')
def b02(T):
    H,z,a=wface(T);mv=dolly((.42,-1.95,z-.30),(.28,-1.35,z-.22),(.02,0,z-.24),lens=60,focus=(0,-.1,z-.2))
    def up(t,T):a(t,yaw=-.35+.45*ease(t/T));mv(t/T,t)
    return up
@shot('b03','b2+3.2')
def b03(T):
    starworld(.6);W=pbr('oorinwall','#1a1f30',.28,.75,.3,'#7088b0',coat=.4,scale=3,bump=.05);box(14,14,.1,'#222',(0,0,-.05),m=W,bev=0);[tube([(5*C(a)*.8,3+k,.05+4*S(a)) for a in np.linspace(0,PI,30)],.06,8,'#fff',em('wl','#7fc8ff',6)) for k in(1,2.5)];E,o,c=earth(1.0,(0,1.6,1.9),(.6,-.8,.4),rot=.4,energy=4);A=[]
    for i,(x,y,r) in enumerate(((-.95,-.2,PI-.35),(.85,-.5,PI+.3),(2.0,.4,PI+.9))):H=watcher(robe=['#2b3350','#3a2c3c','#26403c'][i]);H.stand();H.rig.location=(x,y,0);H.rig.rotation_euler=(0,0,r);A.append(Act(H,i))
    area((0,1.2,3.2),(0,-1,1.4),1.5,160,'#7fc0ff');area((-3,-3,3),(0,0,1.5),1.5,60,'#ffd8b0');mv=dolly((-.5,-4.2,1.6),(.3,-3.6,1.7),(0,1.4,1.75),lens=32)
    def up(t,T):o.rotation_euler.z=.4+t*.08;c.rotation_euler.z=.4+t*.09;[a(t) for a in A];mv(t/T,t)
    return up
@shot('b04','b3')
def b04(T):
    starworld();E,o,c=earth(10,(0,0,0),(.8,.45,.15),rot=5.2,lights=1.2);g=np.random.default_rng(3);B=Booms(3);q=[V((-3.2+g.uniform(-3,3),-9,g.uniform(-2.5,4))) for _ in range(9)];[B.fire(.5+i*.42,p.normalized()*10.1,.22,1.1) for i,p in enumerate(q)];mv=dolly((-6,-23,2),(-5.6,-20,2.2),(-2.6,-8,.8),lens=48)
    def up(t,T):B(t);mv(t/T,t)
    return up
@shot('b05','b3+3.4')
def b05(T):
    H,z,a=wface(T);l=point((-.5,-1.2,z-.1),0,'#ff9a50',.1);mv=dolly((-.17,-.62,z-.235),(-.13,-.50,z-.235),(-.035,-.08,z-.245),lens=70,focus=(-.035,-.12,z-.24),f=4)
    def up(t,T):a(t);l.data.energy=9*abs(noise.noise(V((t*5,0,0))));mv(t/T,t)
    return up
def cliffset(sun=(-.8,.55),**k):marssky(sun);M=Mars(cliff=16,rocks=200,**k);return M,Cliff(M)
def stroll(H,M,p0,p1,t,t0,t1,gait=3.4):
    u=np.clip((t-t0)/(t1-t0),0,1);p=V(mix(p0,p1,u));mv=0<u<1;H.rig.location=(p.x,p.y,M.h(p.x,p.y)+.015*abs(math.sin(t*gait))*mv);d=V(p1)-V(p0);H.rig.rotation_euler=(0,0,math.atan2(d.x,-d.y));k=H.h/1.75;b=H.rig.data.bones
    for q,x,f in(('l',1,0),('r',-1,PI)):s=math.sin(t*gait+f)*mv;H.foot(q,(x*.085*k,b['foot_'+q].head_local.y+.20*k*s,b['foot_'+q].head_local.z+.09*k*max(0,math.cos(t*gait+f))*mv));H.aim('upperarm_'+q,(x*.16,.10+.22*s,-1));H.aim('lowerarm_'+q,(x*.07,-.2+.2*s,-1))
@shot('b06','b4',fps=8)
def b06(T):
    M,D=cliffset();W=[watcher(robe=c) for c in('#2b3350','#3a2c3c')];[w.stand() for w in W];A=[Act(w,i) for i,w in enumerate(W)];mv=dolly((-3.6,6.2,1.6),(-2.6,7.4,1.75),(.1,16,2.3),lens=30);P=dust('#b98a68',6);l=T
    def up(t,T):
        D.set(ss(0,1.6,t))
        for i,w in enumerate(W):stroll(w,M,(.55-1.2*i,20.5+i,0),(.5-1.35*i,13.6-.5*i,0),t,.7+.3*i,3.9+.3*i);A[i](t,yaw=.25-.4*i)
        P([(V((x,14.6,.3)),(t-.1)/2.4,1.0) for x in(-1.4,0,1.4)]);mv(t/T,t)
    return up
@shot('b07','b4+3.4',fps=8)
def b07(T):
    M,D=cliffset();W=[watcher(robe=c) for c in('#2b3350','#3a2c3c')];[w.stand() for w in W];mv=dolly((3.4,6.4,1.8),(2.2,5.2,2.2),(0,16,2.5),lens=30);P=dust('#b98a68',8)
    def up(t,T):
        D.set(1-ss(1.7,3.4,t));[stroll(w,M,(.5-1.2*i,14.2-.4*i,0),(.4-.9*i,21.5,0),t,0,2.6) for i,w in enumerate(W)];[setattr(o,'hide_render',t>3.5) for w in W for o in w.objs];P([(V((x,14.7,.2+z)),(t-2.9-.1*abs(x))/2.6,1.1) for x in(-1.5,0,1.5) for z in(0,1.8)]);mv(t/T,t)
    return up
@shot('b08','b5')
def b08(T):
    starworld();m=rockmat('mp',tint='#e0a884',scale=.14,sat=.55,val=1.1,hz=False,attr='zz');o=sphere(10,planetm('mars',['#2e1a12','#7a3f22','#b87048','#6a3520','#d8a880'],sc=2.6,turb=.35,stretch=1.1));atmo(10.12,'#e8a878',es=.9,sd=(1,-.6,.2));sun((-1,.75,-.35),3.2,'#fff0dc');area((-7,-22,7),(-1.6,-15.5,2.6),3,900,'#fff0dc');s=glb('6c92c08a',1.4,loc=(-1.6,-15.5,2.6));s.rotation_euler=(.5,.3,1.2);mv=dolly((-4,-21,3.4),(-3.2,-20.4,3.2),(-.8,-10,1.6),lens=40)
    def up(t,T):s.location=(-1.8+t*.10,-15.5,2.4+t*.03);s.rotation_euler.z=1.2+t*.03;o.rotation_euler.z=t*.012;mv(t/T,t)
    return up
@shot('b09','b5+3.1')
def b09(T):
    M,D=cliffset((.7,.42));D.set(0);mv=dolly((-1,4,1.7),(-.6,6,1.8),(0,16,3.4),lens=30)
    def up(t,T):mv(t/T,t)
    return up
def dig(L_=1.1,sink=.12,sun=(-.7,.5),glow_=0,rk=90):
    marssky(sun);M=Mars(fine=3,n=460,rocks=rk,clear=0,center=(0,0));[setattr(o,'hide_render',True) for o in M.rocks if o.location.xy.length<1.1];f=lying(fossil(L_),(0,0,M.h(0,0)),.4,sink);alpha(f,glow_);d=np.hypot(M.X*.8,M.Y);M.Z+=.10*np.exp(-((d-.85)/.22)**2)*(1+.5*np.array([[noise.noise(V((x*4,y*4,1))) for x in M.X[0]] for y in M.Y[:,0]]))-.03*np.exp(-(d/.6)**4);M.base=M.Z.copy();M.refresh();f.location.z-=.02;return M,f
@shot('b10','b6')
def b10(T):
    M,f=dig(sink=.05);z=f.location.z;S=[o for o in bpy.data.objects if o.type=='LIGHT'][0];mv=dolly((-1.5,-1.7,.75),(-1.1,-1.5,.95),(0,0,.05),lens=36);P=dust('#cfa27c',10)
    def up(t,T):
        u=t/T;f.location.z=z-.17*ease(u);a=-1.2+3.2*u;S.rotation_euler=V((math.sin(a)*.8,-math.cos(a)*.5,.55)).to_track_quat('Z','Y').to_euler();P([(V((-3+((t*1.6+i*.7)%6),.4+.8*math.sin(i*2.4),.02)),((t*.27+i*.117)%1),.55) for i in range(10)]);mv(u,t)
    return up
@shot('b11','b6+5.2')
def b11(T):
    M,f=dig(sink=.10,sun=(1.1,.3));mv=dolly((.95,-.95,.50),(.80,-.70,.34),(.30,-.05,.02),lens=48,focus=(.32,-.1,.05),f=5)
    def up(t,T):mv(t/T,t);alpha(f,.25*ss(1.5,T,t))
    return up
def drive(R,M,t,y0,v=.35,x=lambda s:.35*math.sin(s*.35),warm=[0],last=[None]):
    "roll the rover along, pressing every wheel into the ground as it goes"
    if last[0] is not R:last[0]=R;warm[0]=-9
    s1=t*v
    while warm[0]<s1:
        s=warm[0]=min(s1,warm[0]+.05);P=R.place(x(s),y0-s,math.atan2(x(s+.1)-x(s),.1)*-1*-1,s);M.press(P,cleat=s)
    M.refresh();return P if 0 else R.P
@shot('c01','c1-.4',fps=6)
def c01(T):
    marssky((1.9,.5));M=Mars(rocks=300);R=Rover(M.h);mv=dolly((-4.8,-5.6,.85),(-3.9,-5.9,.75),(.3,.9,1.0),(.2,-.6,1.0),lens=30)
    def up(t,T):drive(R,M,t,2.2,.42);R.head.rotation_euler=(.1,0,.5*math.sin(t*.7));mv(t/T,t)
    up.stateful=True;return up
@shot('c02','c1+2.6',fps=8)
def c02(T):
    marssky((1.3,.45));M=Mars(rocks=200,fine=5);R=Rover(M.h);mv=dolly((-2.9,-1.9,.42),(-2.7,-2.5,.40),(-1.05,-.6,.18),(-1.05,-1.3,.18),lens=42,focus=(-1.1,-1,.2))
    def up(t,T):drive(R,M,t,.6,.34,lambda s:0);mv(t/T,t)
    up.stateful=True;return up
@shot('c03','c2+.2',fps=6)
def c03(T):
    marssky((-2.2,.3));M=Mars(seed=8,rocks=420);R=Rover(M.h);mv=dolly((6.5,-7,2.4),(7.5,-5.5,3.6),(0,1,.9),(0,-.8,.8),lens=32)
    def up(t,T):drive(R,M,t,3,.40);mv(t/T,t)
    up.stateful=True;return up
def edge(M,on=1):
    "a shelf of soft ground with the bones inside it"
    f=lying(fossil(1.1),(-1.25,-2.55,M.h(-1.2,-2.5)),.9,.29);d=np.hypot((M.X+1.15)*.9,M.Y+2.35);M.pit=d;return f
@shot('c04','c3',fps=8)
def c04(T):
    marssky((1.0,.45));M=Mars(rocks=160,fine=5);h0=M.h;R=Rover(M.h);f=edge(M);b=M.base.copy();mv=dolly((-3.7,-3.4,.75),(-3.2,-3.3,.62),(-1.1,-1.6,.25),(-1.15,-2.0,.12),lens=38);P=dust('#c39470',7);K=[inst(M.kinds[i%5],(0,0,-50),i,.03+.02*(i%4)) for i in range(14)]
    def up(t,T):
        k=ss(1.5,2.5,t);M.base=b-.27*k*np.exp(-(M.pit/.62)**4);M.Z=np.minimum(M.Z,M.base+.02);R.g=lambda x,y:h0(x,y)-.27*k*math.exp(-(math.hypot((x+1.15)*.9,y+2.35)/.62)**4);drive(R,M,min(t,2.7),-.45+.25,.30,lambda s:0);P([(V((-1.2+.25*S(i*2),-2.2+.3*C(i*2),.05)),(t-1.6-.12*i)/2.2,.7) for i in range(7)])
        for i,o in enumerate(K):u=np.clip((t-1.55-.04*i)/.8,0,1);x=-1.15+.75*S(i*1.9)*(1-.45*u);y=-2.35+.72*C(i*1.9)*(1-.45*u);o.location=(x,y,h0(x,y)-.17*u*(1 if u<1 else 1)+.0) if t>1.5 else (0,0,-50);o.rotation_euler=(u*3,u*2+i,i)
        mv(t/T,t)
    up.stateful=True;return up
@shot('c05','c3+3.6')
def c05(T):
    M,f=dig(sink=.14,sun=(1.0,.4));mv=dolly((-1.5,-1.4,.9),(-.55,-.85,.42),(.1,0,.02),(.28,-.1,.03),lens=42);P=dust('#cfa27c',6)
    def up(t,T):P([(V((.4*S(i*2),.4*C(i*2),.05)),(t+.6-.1*i)/3,.55) for i in range(6)]);mv(t/T,t)
    return up
@shot('c06','c4-.6')
def c06(T):
    M,D=cliffset((-2.4,.5));D.set(.62);R=Rover(M.h);R.place(-3.0,-5,.7,0);W=[watcher(robe=c) for c in('#2b3350','#3a2c3c')];A=[]
    for i,w in enumerate(W):w.stand();w.rig.location=(-.45+.95*i,18.0+.25*i,M.h(0,16)+.0);A.append(Act(w,i))
    z=M.h(0,16);mv=dolly((.35,20.4,z+2.0),(.15,19.9,z+2.0),(-1.4,0,1.1),lens=30,focus=(0,18,2))
    def up(t,T):[a(t,yaw=.15-.3*i,pitch=.05) for i,a in enumerate(A)];R.head.rotation_euler=(0,0,.3*math.sin(t));mv(t/T,t)
    return up
@shot('c07','c4+2.6')
def c07(T):
    H,z,a=wface(T);mv=dolly((-.40,-1.1,z-.22),(-.34,-.95,z-.22),(0,0,z-.24),lens=62,focus=(0,-.1,z-.2))
    def up(t,T):a(t,yaw=.25,pitch=.05+.12*ease(t/T));mv(t/T,t)
    return up
# ---- Earth hears
@shot('d01','d1-.3')
def d01(T):
    [glb('f01a91e9',h,loc=p,rot=r) for h,p,r in((9,(0,0,0),.5),(7,(9,11,0),.4),(7,(-10,14,0),.7),(6,(20,24,0),.5))];l=point((1.2,-.6,1.2),60,'#ff5030',.1);area((-8,-8,6),(0,0,4),3,900,'#9fc0ff');mv=dolly((-6,-10,1.2),(-4.6,-9.4,1.3),(.4,0,5.2),lens=26)
    def up(t,T):[setattr(d.rotation_euler,'z',.5+.05*t) for d in D];l.data.energy=60*(math.sin(t*4)>0);mv(t/T,t)
    return up
@shot('d02','d2-.4')
def d02(T):
    M,f=dig(sink=.05);mv=dolly((.1,-.25,2.3),(-.1,-.2,1.75),(0,.02,0),lens=42)
    def up(t,T):mv(t/T,t)
    return up
@shot('d03','d2+2.6')
def d03(T):
    M,f=dig(sink=.05,sun=(.9,.35));mv=dolly((-.9,-.6,.30),(.85,-.75,.30),(-.35,.1,.05),(.35,-.12,.05),lens=50,focus=(0,0,.06),f=5)
    def up(t,T):mv(t/T,t)
    return up
def city(lit=1):
    e=glb('a2d5c7bf');P=points(kids(e));k=300/(P[:,0].max()-P[:,0].min());e.scale=e.scale*k;bpy.context.view_layer.update();return e
@shot('d04','d3-.6',fps=6)
def d04(T):
    starworld();E,o,c=earth(10,(0,0,0),(-.9,.3,.1),rot=2.2,lights=2.2);B=Booms(5);g=np.random.default_rng(2);[B.fire(.2+i*.22,V((g.uniform(-5,3),-9,g.uniform(-1,6))).normalized()*10.12,g.uniform(.22,.5),1.0) for i in range(24)];mv=dolly((-2,-17.5,4.6),(-1,-16,4.4),(-.8,-8,2.6),lens=40)
    def up(t,T):B(t);o.rotation_euler.z=2.2+.01*t;mv(t/T,t)
    return up
@shot('d05','d3+3.2')
def d05(T):
    hdri('small_hangar_01',.55,2.2);A=[];box(40,40,.1,'#222',(0,0,-.05),m=pm('grd','concrete_floor_worn_001',.3,'#6a6a70',.5),bev=0)
    for i,(n,x,y,r) in enumerate((('worker',-.9,.2,.2),('worker2',0,0,0),('worker3',.85,.35,-.2),('girl',.42,-.45,-.1))):H=who(n);H.stand();H.rig.location=(x,y,0);H.rig.rotation_euler=(0,0,r);A.append(Act(H,i,dict(mouthSmile=.75,cheekSquint=.4,browInnerUp=.3,jawOpen=.15),pitch=-.35))
    B=[area((-3+3*i,-3,4),(0,0,1.5),1.5,0,c) for i,c in enumerate(('#ffb060','#ff6a5a','#7ab8ff'))];area((0,3,3),(0,0,1.5),2,60,'#ffe0c0');area((0,-3,3),(0,0,1.5),2,90,'#fff0e0');mv=dolly((-.3,-2.9,1.45),(.2,-2.6,1.5),(0,0,1.42),lens=38)
    def up(t,T):[a(t) for a in A];[setattr(b.data,'energy',260*max(0,math.sin(t*2.3+i*2.1))**2) for i,b in enumerate(B)];mv(t/T,t)
    return up
def labset(n='wanjiru',tray=True):
    hdri('small_empty_room_3',.22,1.0);box(10,10,.1,'#333',(0,0,-.05),m=pm('lf','concrete_floor_worn_001',.4,'#7a7f88',.6),bev=0);d=gltf('metal_office_desk',.78);X=points([d]);d.location=(0,.75,0);top=.78;f=None
    if tray:box(.86,.46,.016,'#aaa',(0,.72,top+.012),m=pbr('tray','#9aa0a8',.22,1,.3),bev=.006);f=lying(fossil(.62),(0,.72,top+.024),PI/2+.1,0);
    return f,top
@shot('d06','d4-.2')
def d06(T):
    f,z=labset();W=who('wanjiru');W.stand();W.rig.location=(.05,1.55,0);W.turn('spine_02',pitch=.10);[W.hand(q,(x*.24,-.36,z+.05),dirn=(0,-1,-.1)) for q,x in(('l',1),('r',-1))];a=Act(W,1,dict(browInnerUp=.35,browDown=.15));area((0,.6,2.6),(0,.8,.8),.5,46,'#fff0dc');area((-2,.2,2),(0,1.5,1.4),1,70,'#9fc4ff');area((1.6,3,2.2),(0,1.4,1.5),1,90,'#ffc890');mv=dolly((-.95,-1.1,1.5),(-.55,-.85,1.45),(0,1.1,1.12),(0,1.3,1.25),lens=40)
    def up(t,T):a(t,pitch=.42-.12*ss(2.5,T,t),yaw=.1);mv(t/T,t)
    return up
@shot('d07','d4+3.9')
def d07(T):
    f,z=labset();W=who('wanjiru');W.stand();W.rig.location=(.05,1.55,0);a=Act(W,1,dict(browInnerUp=.5,browDown=.25,mouthPress=.3));area((0,.4,2.2),(0,1.5,1.5),.5,40,'#fff0dc');area((-1.8,.6,1.9),(0,1.5,1.5),1,60,'#9fc4ff');area((1.4,2.8,2),(0,1.5,1.5),.8,90,'#ffc890');mv=dolly((.35,.42,1.52),(.24,.66,1.53),(.05,1.5,1.53),lens=55,focus=(.05,1.44,1.55))
    def up(t,T):a(t,pitch=.22-.18*ease(t/T),yaw=-.05);mv(t/T,t)
    return up
@shot('d08','d5')
def d08(T):
    f,z=labset();area((-.6,.2,1.7),(0,.7,z),.3,16,'#fff0dc');area((1,1.8,1.5),(0,.7,z),.6,26,'#9fc4ff');mv=dolly((-.42,.18,z+.26),(-.10,.12,z+.22),(-.05,.72,z+.03),(.12,.72,z+.03),lens=48,focus=(0,.66,z+.05),f=4)
    def up(t,T):mv(t/T,t)
    return up
@shot('d09','d5+3.0')
def d09(T):
    f,z=labset();W=who('wanjiru');W.stand();W.rig.location=(.05,1.55,0);a=Act(W,3,dict(browInnerUp=.4,browDown=.2));area((0,.4,2.2),(0,1.5,1.5),.5,40,'#fff0dc');area((1.8,.6,1.9),(0,1.5,1.5),1,60,'#9fc4ff');area((-1.4,2.8,2),(0,1.5,1.5),.8,90,'#ffc890');mv=dolly((-.40,.70,1.50),(-.34,.80,1.52),(.05,1.5,1.53),lens=58,focus=(.03,1.44,1.55))
    def up(t,T):a(t,talk=1 if t<T-.7 else 0,pitch=.08,yaw=-.25);mv(t/T,t)
    return up
@shot('d10','d6-.2')
def d10(T):
    marssky((-1.2,.18),low='#c89a7c',top='#5a4a48',st=.8);M=Mars(seed=12,rocks=240);R=Rover(M.h)
    for k in range(120):P=R.place(0,6-k*.05,0,k*.05);M.press(P,cleat=k*.05)
    M.refresh();mv=dolly((-7,-13,2.0),(-13,-22,9),(0,0,1.2),lens=30)
    def up(t,T):mv(t/T,t)
    return up
@shot('d11','d6+3.7')
def d11(T):
    f,z=labset();W=who('wanjiru');W.stand();W.rig.location=(.05,1.55,0);a=Act(W,5);area((0,.4,2.2),(0,1.5,1.5),.5,36,'#fff0dc');area((-1.8,.6,1.9),(0,1.5,1.5),1,50,'#9fc4ff');area((1.4,2.8,2),(0,1.5,1.5),.8,100,'#ffb070');mv=dolly((.12,.72,1.54),(.07,.98,1.55),(.05,1.5,1.55),lens=58,focus=(.05,1.44,1.56))
    def up(t,T):u=ss(1.5,3.0,t);a(t,talk=float(t<2.6),browInnerUp=.3+.5*u,eyeWide=.55*u,jawOpen=.10*u,pitch=.05);mv(t/T,t)
    return up
# ================= THE MEETING
CAST=dict(chair=(0,3.52,0),reyes=(1.2,2.2,-PI/2),minister=(-1.2,.75,PI/2),aide=(1.2,-.75,-PI/2),worker3=(-1.2,2.2,PI/2))
def meeting(names,W=None,light=1):
    council(light*1.35);P={}
    for i,n in enumerate(names):x,y,r=CAST[n];H=who(n);seat(H,x,y,r);[H.hand(q,(s*.17,-.40,.80-H.sitz),dirn=(-s*.35,-1,-.05)) for q,s in(('l',1),('r',-1))];P[n]=Act(H,i)
    if W:H=who('wanjiru');H.stand();H.rig.location=(0,-3.62,0);H.rig.rotation_euler=(0,0,PI);P['w']=Act(H,7,dict(browInnerUp=.25));P['W']=H
    return P
@shot('e01','e1-.3')
def e01(T):
    e=glb('26ea6b3b',2.9);regrade(e,val=.6);P=points(kids(e));area((0,-2,2.6),(0,0,0),1,190,'#dfeaff');area((0,2.6,2.6),(0,2,0),1,170,'#ffe0c0');area((0,4.6,2.0),(0,0,1.3),.8,60,'#cfe0ff');O=[]
    for x in(-.75,.75):o=exo() if 0 else proto('0d0e50a1',1.85);o.location=(x,3.4,.05);O.append(Alive(o,x));break
    W=who('wanjiru');W.stand();A=Act(W,1);mv=dolly((.15,4.9,1.5),(.1,4.6,1.5),(0,-1,1.35),lens=28);H=type('F',(),dict(h=lambda s,x,y:.06))();O[0].o.hide_render=True
    def up(t,T):stroll(W,H,(0,-2.2,0),(0,2.2,0),t,-.5,T+.6,4.2);A(t);mv(t/T,t)
    return up
@shot('e02','e2-.3')
def e02(T):
    P=meeting(['chair','reyes','minister','aide'],1);W=P.pop('W');mv=dolly((-3.6,-6.2,3.2),(-2.6,-5.6,2.6),(.1,.6,.9),lens=22)
    def up(t,T):[a(t,yaw=0) for a in P.values()];mv(t/T,t)
    return up
@shot('e03','e2+2.6')
def e03(T):
    P=meeting(['chair','reyes','worker3'],0);P.pop('W',0);mv=dolly((-.3,.5,1.35),(.1,.9,1.3),(.1,3.4,1.15),lens=34)
    def up(t,T):[a(t,yaw={'chair':0,'reyes':-.5,'worker3':.5}[n]) for n,a in P.items()];mv(t/T,t)
    return up
@shot('e04','e3-.2')
def e04(T):
    P=meeting([],1);W=P.pop('W');s=box(.42,.30,.003,'#eee',(0,-2.75,.785),m=pm('photo','red_sand',1.5,'#e8c0a0',1.2),bev=0);f=lying(fossil(.30),(0,-2.75,.77),PI/2,.02);mv=dolly((.75,-1.7,1.45),(.5,-1.9,1.5),(0,-3.0,1.10),(0,-3.4,1.38),lens=36)
    def up(t,T):
        u=ss(0,1.0,t)*(1-ss(1.6,2.6,t));[W.hand(q,(s_*(.20-.05*u),-.30-.32*u,.92-.08*u),dirn=(-s_*.3,-1,-.25)) for q,s_ in(('l',1),('r',-1))];W.turn('spine_01',pitch=.10+.22*u);P['w'](t,talk=float(t>1.7),pitch=.25*u);y=-3.05+.35*ss(.1,1.0,t);s.location.y=y;f.location.y+=0;f.hide_render=t<.9;mv(t/T,t)
    return up
@shot('e05','e3+3.2')
def e05(T):
    P=meeting([],1);W=P.pop('W');area((-1.2,-2.2,2.2),(0,-3.6,1.5),.5,34,'#fff0dc');mv=dolly((.30,-2.72,1.52),(.20,-2.9,1.54),(0,-3.62,1.53),lens=50,focus=(0,-3.55,1.55))
    def up(t,T):P['w'](t,talk=float(t<T-1),browInnerUp=.6,eyeWide=.15);mv(t/T,t)
    return up
@shot('e06','e4-.2')
def e06(T):
    P=meeting(['chair','reyes'],0);area((-.9,2.0,2.1),(0,3.5,1.2),.5,30,'#fff0dc');mv=dolly((-.25,2.1,1.25),(-.12,2.35,1.24),(0,3.5,1.22),lens=48,focus=(0,3.4,1.25))
    def up(t,T):P['chair'](t,browDown=.5,mouthFrown=.25,pitch=.05);P['reyes'](t,yaw=-.7);mv(t/T,t)
    return up
@shot('e07','e4+3.0')
def e07(T):
    starworld();E,o,c=earth(10,(-7,6,-4),(1,-.5,.2),rot=.8);m=sphere(1.4,planetm('moon',['#4a4a4c','#7a7a7c','#9a9896','#5a5a5c'],sc=2.4,turb=.2,stretch=1),(5.2,-3,2.6));s=glb('666833e1',.10,loc=(-.6,-11,.55));s.rotation_euler=(.1,.1,-1.2);l=point((0,0,0),0);mv=dolly((-.2,-13.6,.9),(.1,-13.3,.95),(1.2,-3,1.2),lens=32)
    def up(t,T):s.location=(-.7+t*.05,-11+t*.05,.55+t*.02);mv(t/T,t)
    return up
@shot('e08','e4a-.3')
def e08(T):
    P=meeting(['minister','worker3'],0);area((.4,.3,2.0),(-1.2,.75,1.2),.5,28,'#fff0dc');mv=dolly((-.10,.05,1.28),(-.22,.22,1.26),(-1.15,.78,1.22),lens=46,focus=(-1.1,.75,1.25))
    def up(t,T):k=1-ss(1.0,1.6,t);P['minister'](t,talk=1-k,yaw=-.55,mouthSmile=.35+.4*k,jawOpen=.32*k*abs(math.sin(t*7)),eyeSquint=.5*k,pitch=-.12*k);P['worker3'](t,yaw=-.2,mouthSmile=.5);mv(t/T,t)
    return up
@shot('e09','e4b-.2')
def e09(T):
    P=meeting(['minister','aide'],1);W=P.pop('W');area((1.0,-2.4,2.1),(0,-3.6,1.5),.5,30,'#fff0dc');mv=dolly((.45,-.2,1.42),(.25,-.8,1.46),(0,-3.6,1.46),lens=48,focus=(0,-3.55,1.5));[W.hand(q,(s*.20,-.30,.95),dirn=(-s*.3,-1,-.2)) for q,s in(('l',1),('r',-1))]
    def up(t,T):P['w'](t,talk=1,browDown=.35);P['minister'](t,yaw=-.8);P['aide'](t,yaw=.8);mv(t/T,t)
    return up
@shot('e10','e4b+5.0')
def e10(T):
    P=meeting(['chair','reyes','minister','worker3'],1);P.pop('W');mv=dolly((-.55,-4.6,1.72),(-.35,-4.3,1.7),(.2,2.2,1.05),lens=34,focus=(0,2,1.1),f=4)
    def up(t,T):[a(t,talk=float(n=='w'),yaw={'reyes':.6,'minister':-.7,'worker3':-.6}.get(n,0)) for n,a in P.items()];mv(t/T,t)
    return up
@shot('e11','e5-.2')
def e11(T):
    P=meeting([],1);W=P.pop('W');area((-1.2,-2.2,2.2),(0,-3.6,1.5),.5,30,'#fff0dc');mv=dolly((-.16,-2.85,1.54),(-.08,-3.02,1.55),(0,-3.62,1.54),lens=52,focus=(0,-3.55,1.56))
    def up(t,T):P['w'](t,talk=float(t<4.6),browInnerUp=.4,browDown=.3);mv(t/T,t)
    return up
@shot('e12','e6-.4')
def e12(T):
    P=meeting(['chair','reyes','minister','aide','worker3'],0);mv=dolly((.05,-1.9,1.5),(0,-.9,1.35),(0,3.4,1.08),lens=30)
    def up(t,T):[a(t,yaw={'reyes':.55,'minister':-.5,'worker3':-.5,'aide':.4}.get(n,0),pitch=.12*ss(1,3,t),browInnerUp=.5) for n,a in P.items()];mv(t/T,t)
    return up
def tray(dark=1):
    hdri('small_empty_room_3',.05,1.0);T_=pm('ctable','dark_wood',.6,'#8a6a58',.5,.8,rough=.3,coat=.5);box(3,3,.05,'#432',(0,0,-.025),m=T_,bev=0);box(.80,.42,.016,'#aaa',(0,0,.010),m=pbr('tray','#9aa0a8',.2,1,.3),bev=.006);f=lying(fossil(.60),(0,0,.02),PI/2+.1,0);l=gltf('desk_lamp_arm_01',.62);l.location=(-.62,.34,0);l.rotation_euler=(0,0,-.6);b=em('bulb','#ffd8a0',0);bn=[n for n in b.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0];P=spot((-.36,.16,.52),(0,0,0),0,'#ffd8a0',1.1,.6,.05);c=[(-.62,.36,.008),(-.8,.1,.008),(-.72,-.2,.008),(-.52,-.34,.008),(-.36,-.33,.012)];tube(curve([V(q) for q in c],40),.0045,8,'#111',mat('cord','#0c0c0e',rough=.5));box(.045,.032,.024,'#0c0c0e',(-.335,-.33,.013),m=mat('cord','#0c0c0e',rough=.5),bev=.004);[box(.02,.0022,.007,'#ccc',(-.303,-.33+d,.013),m=pbr('prong','#d0c090',.25,1),bev=0) for d in(-.008,.008)];g=point((0,0,.12),0,'#70c8ff',.12);return f,P,g
@shot('e13','e7-.3')
def e13(T):
    f,P,g=tray();area((.8,-1,1.4),(0,0,0),.8,9,'#9fc4ff');mv=dolly((.35,-1.15,.62),(.22,-.95,.52),(-.05,0,.10),lens=42)
    def up(t,T):k=ss(1.6,2.0,t);P.data.energy=34*k*(.92+.08*math.sin(t*30));alpha(f,.18+.12*math.sin(t*2.5));mv(t/T,t)
    return up
@shot('e14','e7+4.6')
def e14(T):
    f,P,g=tray();P.data.energy=34;area((.8,-1,1.4),(0,0,0),.8,7,'#9fc4ff');mv=dolly((-.12,-.95,.30),(-.28,-.72,.14),(-.05,-.1,.06),(-.36,-.33,.02),lens=46,focus=(-.33,-.33,.02),f=4)
    def up(t,T):alpha(f,.25+.12*math.sin(t*2.5));mv(t/T,t)
    return up
@shot('e15','e8-.4')
def e15(T):
    f,P,g=tray();P.data.energy=10;mv=dolly((.42,-.52,.26),(.18,-.38,.18),(.02,0,.05),lens=48,focus=(.02,-.03,.06),f=4);d=dusty(60,(.9,.9,.4),(0,0,.25),r=.0012,col='#9fdcff',es=6)
    def up(t,T):k=ease(t/T);alpha(f,.3+1.5*k+.15*math.sin(t*4));g.data.energy=1.5+9*k;d(t*.5);mv(t/T,t)
    return up
@shot('e16','e9-.3')
def e16(T):
    P=meeting(['reyes'],0);g=area((.2,2.1,.95),(1.1,2.2,1.25),.3,11,'#70c8ff');mv=dolly((.20,1.85,1.28),(.34,1.95,1.28),(1.15,2.2,1.27),lens=50,focus=(1.1,2.2,1.28))
    def up(t,T):P['reyes'](t,talk=float(t>3.3 and t<5),pitch=.18-.18*ss(2.6,3.4,t),yaw=.15,browDown=.55);g.data.energy=11+3*math.sin(t*4);mv(t/T,t)
    return up
# ================= ACT TWO: THE SKARN
FIST=lambda h=3:park(proto('e4deac74',h))
def fleet(p,n,c,spread,s=(.8,1.2),seed=1,rot=(0,0,0)):
    g=np.random.default_rng(seed);O=[]
    for i in range(n):O.append((inst(p,tuple(V(c)+V(g.uniform(-1,1,3)*spread)),tuple(V(rot)+V(g.normal(0,.05,3))),float(g.uniform(*s))),g.random()))
    return O
@shot('f01','f1-.3')
def f01(T):
    starworld(1.2,'#2a1420',.8);p=FIST(3);O=fleet(p,26,(3,14,0),(18,22,7),seed=4,rot=(0,0,.4));o=sphere(9,planetm('gg',['#2a0e0a','#6a2414','#a8502a','#3a1410','#c87a48'],sc=1.1,turb=1.2,stretch=7),(-16,34,-6));atmo(9.15,'#ff7a40',(-16,34,-6),es=.8,sd=(1,-.6,.4));sun((-1,.6,-.4),4,'#ffd0a8');mv=dolly((0,-14,1.2),(1.4,-9,1.6),(0,10,.2),lens=30)
    def up(t,T):
        for a,q in O:a.location.y-=.0
        mv(t/T,t)
    return up
def lair(col='#ff5a2a'):
    box(30,30,.1,'#222',(0,0,-.05),m=pm('lf','metal_plate_02',.35,'#5a4a48',.45,.3,rough=.3,metal=.7),bev=0);W=pbr('rib','#1c1414',.4,.8,.7,'#8a6a50',scale=2,bump=.3);[tube(curve([(s*5.2,y,0),(s*5.6,y,3),(s*3.6,y,5.6),(0,y,6.6)],20),.34,8,'#222',W,taper=None) for y in(-4,0,4,8,12) for s in(-1,1)];m=em('lv',col,6);[box(.06,2.6,.05,'#fff',(s*4.9,y+2,1.2),m=m,bev=0) for y in(-4,0,4,8) for s in(-1,1)];[box(.3,30,8,'#222',(x,0,4),m=pm('lw','metal_plate_02',.25,'#6a5450',.4,.3,rough=.4,metal=.6),bev=0) for x in(-6.4,6.4)];box(14,.3,8,'#222',(0,13,4),m=bpy.data.materials['lw'],bev=0);area((0,2,6),(0,0,1),3,900,'#ffb890');area((-4,-4,3),(0,0,1.6),1.5,260,'#ff7a48');area((4,5,3.4),(0,0,1.8),1.5,420,'#8fb0ff')
@shot('f02','f2')
def f02(T):
    starworld(.4);lair();S=Skarn(1,loc=(0,0,0),rot=.25);X=Skarn(2,tint='#4a4650',loc=(-2.4,3.6,0),rot=.5);l=area((-.4,-2.6,1.5),(0,-.6,1.9),.4,60,'#7fd0ff');h=em('holo','#7fd0ff',3);g=np.random.default_rng(2);[box(.02+.20*g.random(),.004,.012,'#fff',(-.55+.05*g.random(),-1.75,1.25+.045*i),m=h,bev=0) for i in range(11)];box(.62,.03,.62,'#111',(-.42,-1.74,1.47),m=mat('slab','#0a1018',rough=.1,coat=1,alpha=.55),bev=.004);mv=dolly((-1.9,-4.0,1.7),(-1.2,-3.6,1.75),(.1,-.4,1.75),lens=36)
    def up(t,T):S.still(t,nod=.25);X.still(t);l.data.energy=60+14*noise.noise(V((t*4,0,0)));mv(t/T,t)
    return up
@shot('f03','f2+3.2')
def f03(T):
    starworld(.4);lair();S=Skarn(1,rot=.0);l=area((-.2,-2.8,1.3),(0,-.6,2.0),.4,75,'#7fd0ff');mv=dolly((-.8,-2.7,1.75),(-.45,-2.25,1.9),(.0,-.75,2.02),lens=46,focus=(0,-1,2.0))
    def up(t,T):S.still(t,look=-.25+.4*ease(t/T));mv(t/T,t)
    return up
def warband(n=14,seed=3,sun=(-.7,.30),top='#5a4a4c',low='#c88a68',**k):
    marssky(sun,low=low,top=top,st=.85,energy=4.6);M=Mars(seed=8,rocks=120,clear=0,**k);A=Skarn(1);bpy.context.view_layer.update();O=[realize(o) for o in A.r.children if o.type=='MESH'];p=park(join(O,'P_skarn'));[bpy.data.objects.remove(o) for o in list(A.r.children)+[A.r]];return M,p
@shot('f04','f3-.2',fps=8)
def f04(T):
    M,p=warband();g=np.random.default_rng(5);W=[]
    for i in range(3):o=inst(p,(0,0,0));o.data=p.data.copy();W.append(Walk(o,hip=.40,knee=.18,legs=4,ymid=.1,stride=.42))
    O=[]
    for r in range(9):
        for c in range(-5-r,6+r):O.append((inst(p,(0,0,0)),V((c*2.3+g.normal(0,.25),3+r*3.4+g.normal(0,.3),0)),int(g.integers(3))))
    for o,q,k in O:o.data=W[k].o.data
    for w in W:w.o.hide_render=True
    P=dust('#b9805e',16);mv=dolly((-3.5,-7.5,1.1),(-1.5,-8.5,1.5),(0,6,1.6),lens=30)
    def up(t,T):
        for i,w in enumerate(W):w(t*5+i*2.1)
        for o,q,k in O:y=q.y-t*1.15;o.location=(q.x,y,M.h(q.x,y)-.02);o.scale=(1.0,)*3
        P([(V((-7+(i*3.7)%15,5+(i*2.9)%12,.25)),(t*.35+i*.13)%1,1.4) for i in range(16)]);mv(t/T,t)
    return up
@shot('f05','f3+3.2')
def f05(T):
    starworld(1,'#2a1420',.6);o=sphere(10,planetm('w2',['#1c2a1c','#3a5a3a','#8a8a5a','#24403a','#c8b88a'],sc=2.2,turb=.8,stretch=1.6),(4,8,-7));atmo(10.2,'#a8e0b0',(4,8,-7),es=1.4,sd=(-1,-.5,.6));sun((1,.5,-.6),4.5);p=FIST(2.2);O=fleet(p,16,(-1,-2,3.6),(9,4,1.6),seed=9,rot=(-.9,0,.3));B=Booms(4);g=np.random.default_rng(6);R=[ray(f'r{i}','#ff5a30',18) for i in range(5)];[B.fire(.2+i*.33,V((4,8,-7))+(V((g.uniform(-7,3),-7.5,g.uniform(2,6)))).normalized()*10.1,g.uniform(.25,.6),1.6) for i in range(13)];mv=dolly((-3,-15,4.4),(-1.6,-14,4.8),(1.2,2,1.4),lens=30)
    def up(t,T):
        B(t)
        for i,r in enumerate(R):a=O[i*2][0].location;k=(t*1.1+i*.37)%1;b=V((4,8,-7))+(V((-6+2.4*i,-7.5,3+.6*i))).normalized()*10;r(a,b,.035,max(0,1-k*2.4))
        mv(t/T,t)
    return up
@shot('f06','f3a',fps=8)
def f06(T):
    M,p=warband(sun=(2.2,.16),low='#b85a38',top='#3a2a34');B=Booms(8);[B.fire(.3+.7*i,((-9+5*i)%17-8,22+3*(i%3),1.5),3.2,2.2) for i in range(7)];O=[(inst(p,(0,0,0)),V((c*2.6+.4*r,r*3.2,0))) for r in range(4) for c in range(-3-r,4+r)];w=Walk(O[0][0],hip=.40,knee=.18,legs=4,ymid=.1,stride=.42);[setattr(o,'data',w.o.data) for o,_ in O];P=dust('#6a4438',14);l=area((0,24,8),(0,0,1.5),10,9000,'#ff7a3a');area((-6,-9,5),(0,2,1.5),3,700,'#ffc0a0');mv=dolly((1.2,-6.6,.8),(.8,-7.6,1.0),(0,4,1.8),lens=30)
    def up(t,T):
        w(t*5.4);B(t)
        for o,q in O:y=q.y+2-t*1.3;o.location=(q.x,y,M.h(q.x,y)-.02)
        l.data.energy=7000*(1+.5*noise.noise(V((t*5,0,0))));P([(V((-8+(i*3.7)%17,6+(i*2.9)%14,.3)),(t*.33+i*.13)%1,1.6) for i in range(14)]);mv(t/T,t)
    return up
@shot('f07','f4-.3')
def f07(T):
    starworld(.4);lair();S=Skarn(1,rot=-.1);area((.9,-2.8,1.0),(0,-.8,2.0),.4,65,'#ff8a50');mv=dolly((.45,-2.35,1.95),(.22,-1.95,1.98),(.0,-.95,2.05),lens=52,focus=(0,-1.05,2.05))
    def up(t,T):S.still(t,look=.15,nod=.35-.35*ease(t/T));mv(t/T,t)
    return up
# ---- they are coming
@shot('g01','g1-.4')
def g01(T):
    M=night(1.5,rot=3.6);z0=M.h(0,0);t_=glb('7220b628',1.5);t_.rotation_euler=(0,0,2.5);H=who('girl');H.stand();t_.location=(0,0,z0);H.rig.location=(-.62,-.15,M.h(-.62,-.15));H.rig.rotation_euler=(0,0,1.9);A=Act(H,2);area((-3,-2.5,2.6),(0,0,1.2),1.5,120,'#9fbcff');area((2.4,1.8,1.5),(0,0,1.2),.6,30,'#ffb870');mv=dolly((-1.7,-3.5,1.0),(-1.2,-3.1,1.05),(-.15,0,1.15),lens=34)
    def up(t,T):A(t,pitch=.10-.35*ss(2.4,3.4,t),yaw=-.1);mv(t/T,t)
    return up
@shot('g02','g1+3.4')
def g02(T):
    night(1.5,rot=3.6);H=who('girl');H.stand();z=H.h;A=Act(H,2,dict(browInnerUp=.6,eyeWide=.4));area((-1,-1.6,z+.5),(0,0,z-.1),.6,16,'#9fbcff');area((1.3,.8,z+.2),(0,0,z-.1),.5,22,'#ffb870');mv=dolly((.18,-1.0,z-.22),(.12,-.82,z-.20),(0,0,z-.12),lens=55,focus=(0,-.08,z-.12))
    def up(t,T):A(t,pitch=-.32,jawOpen=.10+.12*ss(1,2,t),eyeWide=.3+.4*ss(.8,2,t));mv(t/T,t)
    return up
@shot('g03','g1+5.6')
def g03(T):
    night(1.2,rot=3.2);m=live('dot','#ffd8b0',60);bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=1,radius=1);me=bpy.data.meshes.new('d');bm.to_mesh(me);bm.free();me.materials.append(m);g=np.random.default_rng(3);O=[(link(bpy.data.objects.new('d',me)),g.normal(0,1,2),g.random()) for _ in range(200)];mv=dolly((0,0,1.4),(0,0,1.4),(0,60,34),(4,60,36),lens=34)
    def up(t,T):
        for o,q,r in O:o.location=(-14+t*3.0+q[0]*13,80,46+q[1]*5.5+t*.5);o.scale=(.10+.07*r,)*3;alpha(o,ss(r*1.2,r*1.2+.6,t)*(.6+.4*math.sin(t*5+r*20)))
        mv(t/T,t)
    return up
@shot('g04','g2-.2')
def g04(T):
    starworld(1.2);p=FIST(3);O=fleet(p,70,(0,34,0),(34,34,11),seed=7,rot=(0,0,.1));sun((-1,.8,-.5),4.5,'#ffe0c8');s=sphere(1.1,mat('sn','#fff',emit='#fff0d0',es=40),(-60,140,34),32);mv=dolly((4,-12,2.6),(2,-7,1.6),(0,20,.4),lens=28)
    def up(t,T):
        for a,q in O:a.location.y-=0;a.delta_location.y=-t*2.2
        mv(t/T,t)
    return up
@shot('g05','g2+2.6')
def g05(T):
    starworld(1.2);p=FIST(3);a=inst(p,(0,0,0),(0,0,.25),2.2);O=fleet(p,16,(-6,30,3),(26,18,8),seed=8,rot=(0,0,.25));sun((1,.7,-.5),5,'#ffe0c8');area((-8,-8,3),(0,0,0),4,2500,'#5a8aff');mv=dolly((-9,-6,2.6),(-6.6,-8.6,3.4),(.4,0,2.9),lens=30)
    def up(t,T):a.delta_location.y=-t*.8;mv(t/T,t)
    return up
@shot('g06','g3-.3')
def g06(T):
    P=meeting(['reyes','chair','aide'],1,.9);W=P.pop('W');m=pm('paper','concrete_wall_008',2,'#d8d4c4',1.5,.2,rough=.9,bump=.0005);box(1.05,.74,.004,'#eee',(0,1.35,.785),m=m,bev=0);k=em('ink','#0c2a78',.05);dr=proto('fe59a306',.40);bm=bmesh.new();bm.from_mesh(dr.data);g=.785
    E=[e for e in bm.edges if (len(e.link_faces)==1 or e.calc_face_angle(0)>.45) and (e.verts[0].co-e.verts[1].co).length>.0035];c=bpy.data.curves.new('ln','CURVE');c.dimensions='3D';c.bevel_depth=.0009
    for e in E:
        s=c.splines.new('POLY');s.points.add(1);[setattr(s.points[i],'co',(v.co.x*.9,1.17+v.co.z*.95,g+.004,1)) for i,v in enumerate(e.verts)]
    c.materials.append(k);link(bpy.data.objects.new('ln',c));bm.free();park(dr);mv=dolly((-.5,.1,1.75),(.15,.35,1.65),(0,1.45,.8),lens=36)
    def up(t,T):[a(t,pitch=.4) for a in P.values()];mv(t/T,t)
    return up
CAN='fe59a306'
def shed(y=11,w=26,h=11,lit=1):
    "steel hall: ribbed walls, columns, rows of lamps"
    hdri('hangar_interior',.30*lit,1.4);F=pm('pf','concrete_floor_worn_001',.25,'#8a8a90',.6);W=pm('sw','metal_plate_02',.16,'#6a7480',.55,.3,rough=.5,metal=.5);K=pbr('col','#3a4048',.45,.7,.6,scale=2);box(w*2.4,60,.1,'#333',(0,-10,-.05),m=F,bev=0);box(w*2.4,.3,h,'#444',(0,y,h/2),m=W,bev=0);[box(.3,60,h,'#444',(x,-10,h/2),m=W,bev=0) for x in(-w,w)];L=em('lamp','#ffe2b8',14*lit)
    for i in range(-5,6):x=i*w/5.5;box(.45,.5,h,'#333',(x,y-.45,h/2),m=K,bev=.02);box(1.6,.16,.10,'#fff',(x+w/11,y-.3,h*.72),m=L,bev=0);[beam((x,yy,h-.3),(x+w/5.5,yy,h-.3),.25,.45,'#333',K,.01) for yy in(-6,0,6)]
    [box(.18,2.2,.08,'#fff',(x,yy,h-.65),m=L,bev=0) for x in(-9,-3,3,9) for yy in(-8,-2,4)]
def plant():shed()
@shot('g07','g4-.2',fps=8)
def g07(T):
    plant();c=glb(CAN,5.2,loc=(0,5,0));S=[sparks((-.9,3.0,2.2),70,1,dirn=(-.4,-1,.3)),sparks((1.6,3.3,3.4),60,2,dirn=(.5,-1,.2)),sparks((-2.4,3.4,1.0),50,3,dirn=(-1,-.6,.5))];A=[]
    for i,(n,x,y,r) in enumerate((('worker',-1.7,1.0,2.7),('worker2',1.0,.2,-2.6))):H=who(n);H.stand();H.rig.location=(x,y,0);H.rig.rotation_euler=(0,0,r);A.append(Act(H,i))
    area((-5,-3,6),(0,3,2),2,500,'#ffd8a8');area((6,4,6),(0,4,2),2,700,'#9fc4ff');mv=dolly((-3.4,-3.6,1.2),(-2.2,-4.2,1.5),(0,4,2.4),lens=28)
    def up(t,T):[s(t,1 if noise.noise(V((t*1.4,i,0)))>-.18 else 0) for i,s in enumerate(S)];[a(t,pitch=-.2) for a in A];mv(t/T,t)
    return up
@shot('g08','g5-.2',fps=8)
def g08(T):
    plant();R=[glb('d855153c',2.6,loc=(-1.9,1.2,0),rot=.5),glb('d855153c',2.6,loc=(2.0,2.4,0),rot=-.7)];c=glb('b3fe00d6',2.2,loc=(.2,3.2,0));S=sparks((.0,2.5,1.4),80,4,dirn=(0,-1,.4));area((-4,-3,5),(0,2,1),2,380,'#ffe0b8');area((5,5,5),(0,3,1),2,520,'#9fc4ff');mv=dolly((1.7,-2.6,1.5),(.7,-2.9,1.35),(0,2.4,1.25),lens=32)
    def up(t,T):bpy.context.scene.frame_set(int(t*20)+1);[setattr(r.rotation_euler,'z',a+.35*math.sin(t*1.1+a)) for r,a in zip(R,(.5,-.7))];S(t,1 if t%1.6>.35 else 0);mv(t/T,t)
    return up
@shot('g09','g5a-.2')
def g09(T):
    plant();A=[];[H for H in ()]
    for i,(n,x,y,r) in enumerate((('worker3',-.85,.2,.35),('worker2',.05,.55,0),('worker',.95,.25,-.35))):H=who(n);H.stand();H.rig.location=(x,y,0);H.rig.rotation_euler=(0,0,r);[H.hand(q,(s*.2,-.42,1.02),dirn=(-s*.2,-1,.05)) for q,s in(('l',1),('r',-1))];H.turn('spine_02',pitch=.12);A.append(Act(H,i,dict(browDown=.3,browInnerUp=.2,eyeSquint=.3)))
    box(3.6,.7,.08,'#444',(0,-.42,.94),m=pbr('bench','#4a4e54',.35,.9,.6),bev=.01);p=[glb('0938591d',.1) for _ in ()];q=gltf('metal_office_desk',.7);park(q);[glb(k,h,loc=(x,-.42,.98),rot=rr) for k,h,x,rr in(('b3fe00d6',.34,-.80,.3),('a996292b',.42,.10,1),('b3fe00d6',.30,1.0,-.4))];area((0,-1.6,2.3),(0,.3,1.2),.8,60,'#ffe8c8');area((-2,2.4,2.6),(0,.3,1.3),1,140,'#ffb070');area((2.4,2,2.6),(0,.3,1.3),1,120,'#8fb8ff');mv=dolly((-1.3,-2.2,1.5),(1.0,-2.1,1.48),(0,.3,1.25),lens=40)
    def up(t,T):[a(t,pitch=.38+.08*math.sin(t*.8+i)) for i,a in enumerate(A)];mv(t/T,t,);mv.o.location.x=-1.3+2.3*t/T;look(mv.o,(0,.3,1.25))
    return up
def field(n=12,hz=.8,sun=(-1.1,.16),top='#4a5a80',low='#e8a878',st=.9,scale=1,**k):
    "twelve of them on a salt desert, taller than cathedrals"
    marssky(sun,low=low,top=top,st=st,energy=4.2);b=box(9000,9000,1,'#555',(0,3000,-.5),m=haze(pm('salt','red_laterite_soil_stones',.02,'#b0a494',.8,.3),col=low,near=600,far=8000,amt=.8),bev=0);p=park(proto(CAN,165));[haze(m,col=low,near=600,far=8000,amt=.8) for m in p.data.materials if m];return p
@shot('g10','g6-.3')
def g10(T):
    p=field();c=inst(p,(0,0,0),.5);C_=proto('a2d5c7bf',1);X=points([C_]);k=520/(X[:,0].max()-X[:,0].min());park(C_);a=inst(C_,(-60,-330,0),.1,k);[haze(m,col='#e8a878',near=600,far=8000,amt=.8) for m in C_.data.materials if m];mv=dolly((-60,-760,10),(-20,-700,24),(0,0,70),(0,0,95),lens=32)
    def up(t,T):mv(t/T,t)
    return up
@shot('g11','g6+2.4')
def g11(T):
    p=field();[inst(p,(-420+(i%4)*300+(i//4)*60,(i//4)*420+(i%4)*90,0),.75) for i in range(12)];mv=dolly((-820,-640,50),(-700,-600,130),(160,420,60),lens=30)
    def up(t,T):mv(t/T,t)
    return up
@shot('g12','g7-.3')
def g12(T):
    shed(6,14,7,.35);c=glb('b3fe00d6',2.4,loc=(0,0,0));P=points(kids(c));q=P[(P[:,2]>.62)&(P[:,2]<1.0)];c.location=(-float((q[:,0].min()+q[:,0].max())/2),-float((q[:,1].min()+q[:,1].max())/2),0);M_=type('M',(),dict(h=lambda s,x,y:0))();b=chip(M_,0,0,.16);b.rotation_euler=(.4,.9,.2);l=point((0,-.1,1.25),0,'#6fc8ff',.08);area((-2,-2,2.6),(0,0,1.2),.8,60,'#ffe0b8');area((2,1.6,2.4),(0,0,1.2),.8,90,'#8fb8ff');mv=dolly((.75,-2.3,1.45),(.35,-1.55,1.3),(0,0,1.22),lens=46,focus=(0,-.05,1.24));d=dusty(50,(1.4,1.4,1),(0,0,1.25),r=.0025,col='#9fdcff',es=8)
    def up(t,T):u=ease(t/2.6);b.location=(0,0,1.75-.50*u);b.rotation_euler.z=t*.6;k=ss(2.4,3.6,t);alpha(b,.25+2*k);l.data.energy=2+70*k*(.85+.15*math.sin(t*9));d(t);mv(t/T,t)
    return up
@shot('g13','g7+4.4')
def g13(T):
    p=field(sun=(2.6,.05),low='#d88a68',top='#26304e',st=.55);[inst(p,(-330+(i%4)*300+(i//4)*60,(i//4)*420+(i%4)*90,0),.6) for i in range(12)];l=[];mv=dolly((-420,-560,6),(-400,-520,10),(120,500,95),lens=28);H=who('reyes');H.stand();H.rig.location=(-418.6,-551.5,1.2);H.rig.rotation_euler=(0,0,PI-.55);box(8,8,1.2,'#555',(-418.6,-551,.6),m=pm('deck','concrete_floor_worn_001',.4,'#8a8078',.6),bev=.02);m=em('core','#6fc8ff',30);G=[link(bpy.data.objects.new('g',sphere(9,m,(0,0,-9000),24).data)) for _ in range(12)]
    mv=dolly((-420.6,-556.6,2.7),(-420.0,-555.6,2.8),(-60,300,60),lens=26)
    def up(t,T):
        for i,g in enumerate(G):g.location=(-330+(i%4)*300+(i//4)*60,(i//4)*420+(i%4)*90-30,62);g.scale=(ss(.6+.22*i,1.2+.22*i,t)*.8+.001,)*3
        mv(t/T,t)
    return up
# ---- the day
@shot('h01','h1-.4')
def h01(T):
    starworld();E,o,c=earth(30,(0,0,-34),(-.8,-.5,.35),rot=2.0,lights=1);p=FIST(3);O=fleet(p,54,(0,6,5.5),(22,16,3.2),seed=11,rot=(-.25,0,.15));mv=dolly((-9,-19,4.4),(-6,-17,5.4),(1,4,2.4),lens=28)
    def up(t,T):
        for a,q in O:a.delta_location.y=6*(1-ss(0,2.4,t))
        mv(t/T,t)
    return up
@shot('h02','h1+3.6')
def h02(T):
    starworld(.4);lair();S=Skarn(1,rot=.1);area((-.9,-2.8,1.2),(0,-.8,2.0),.4,70,'#ff8a50');mv=dolly((-.55,-2.6,1.75),(-.18,-1.85,1.95),(.0,-.95,2.03),lens=48,focus=(0,-1.05,2.03))
    def up(t,T):S.still(t,look=-.1,nod=-.25+.45*ss(1.2,2.2,t));mv(t/T,t)
    return up
def bunker(names=('reyes',)):
    hdri('hangar_interior',.06,1.0);W=pm('conc','concrete_wall_008',.4,'#8a8a90',.6,.3);box(12,.3,5,'#444',(0,3.2,2.4),m=W,bev=0);box(12,10,.1,'#333',(0,0,-.05),m=W,bev=0);g=np.random.default_rng(4)
    for i in range(5):
        x=-2.6+1.3*i;box(1.12,.06,.70,'#111',(x,2.9,1.75),m=pbr('bz','#15171b',.4,.8),bev=.01);m=em(f'sc{i}',['#2a6a9a','#9a3a2a','#2a8a6a'][i%3],1.3);box(1.02,.01,.60,'#fff',(x,2.86,1.75),m=m,bev=0);k=em('dt','#d8f0ff',5);[box(.012+.05*g.random(),.004,.010,'#fff',(x+g.uniform(-.44,.44),2.85,1.75+g.uniform(-.26,.26)),m=k,bev=0) for _ in range(34)]
    area((0,2.4,2.0),(0,0,1.4),2,45,'#7fb8ff');area((-1.4,-1.6,2.4),(0,0,1.4),.6,55,'#ffe0b8');area((1.8,1.4,2.3),(0,0,1.4),.6,70,'#ff9a60')
@shot('h03','h2-.3')
def h03(T):
    bunker();H=who('reyes');H.stand();a=Act(H,1,dict(browDown=.35));m=pbr('mic','#17181b',.4,.6);r=box(.055,.035,.13,'#111',(0,0,0),m=m,bev=.012);w=who('aide');w.stand();w.rig.location=(-.95,.7,0);w.rig.rotation_euler=(0,0,-.4);aw=Act(w,3);mv=dolly((.9,-1.6,1.6),(.55,-1.25,1.62),(0,0,1.6),lens=42,focus=(0,-.05,1.65));z=H.h
    def up(t,T):
        u=ease(t/1.1);p=V(mix((-.20,-.34,1.25),(-.065,-.235,z-.28),u));H.hand('r',p,pole=(.6,.3,-1),dirn=(.35,-.35,1));H.curl('r',.8,.5);r.location=p+V((.045,.0,.075));r.rotation_euler=(.2,.2,.5);a(t,talk=float(t>1.4),pitch=.08,yaw=.1);aw(t,yaw=.4);mv(t/T,t)
    return up
@shot('h04','h2+3.0')
def h04(T):
    bunker();H=who('reyes');H.stand();a=Act(H,4,dict(browDown=.4));z=H.h;mv=dolly((-.40,-.95,z-.14),(-.26,-.74,z-.14),(0,0,z-.15),lens=55,focus=(0,-.08,z-.13))
    def up(t,T):a(t,talk=float(t<2.4),mouthSmile=.55*ss(2.0,3.0,t),eyeSquint=.35*ss(2,3,t),pitch=.03);mv(t/T,t)
    return up
FIG='891bb91d'
def fighter():
    p=park(proto(FIG,.30));[regrade_m(m,sat=.6,val=.8,tint='#c8a090') for m in p.data.materials if m];return p
def trail(p,o):pass
@shot('h05','h3-.3',fps=8)
def h05(T):
    starworld();E,o,c=earth(30,(0,20,-36),(-.8,-.6,.35),rot=2.4);p=FIST(3);a=inst(p,(0,0,0),(-.1,0,.35),2.6);O=fleet(p,9,(4,26,4),(24,12,6),seed=12,rot=(-.1,0,.3));f=fighter();d=V((-.32,-1,-.10)).normalized()
    def fn(t,k):
        t0=.4+k[0]*3.6;u=t-t0
        if u<0:return None
        r=.35+1.7*k[1]+u*(.6+1.6*k[2]);an=k[3]*6.3+u*.4;return V((-.3,-3.6,3.3))+d*(u*(3.2+u*2.2))+V((r*C(an),0,r*S(an)*.7))
    s=swarm(f,150,fn,3,1.0);l=point((-.3,-3,3.4),0,'#ff6a30',.5);sun((.5,.6,-.6),1.5,'#ffd0b0');mv=dolly((-6.5,-13,4.6),(-5,-14.5,4.0),(0,-2,3.2),lens=30)
    def up(t,T):s(t);l.data.energy=5000*ss(.1,1,t);mv(t/T,t)
    return up
@shot('h06','h3+3.4',fps=8)
def h06(T):
    starworld();E,o,c=earth(30,(0,0,-32.5),(-.7,-.6,.3),rot=2.8);p=FIST(3);O=fleet(p,34,(0,34,6),(34,18,4),seed=13,rot=(-.2,0,.1));f=fighter();fn=lambda t,k:V(((k[0]-.5)*34+1.2*S(t*1.4+k[3]*9),34-(t*9+k[1]*44)%46,2.4+k[2]*4.2-(.03*t)+.5*S(t*1.7+k[4]*8)));s=swarm(f,520,fn,5,.9);mv=dolly((-2,-13,3.8),(2,-12,3.4),(0,8,2.8),lens=26)
    def up(t,T):s(t);mv(t/T,t,);look(mv.o,(0,8,2.8),.12*math.sin(t*.8))
    return up
@shot('h07','h4-1.6',fps=6)
def h07(T):
    p=field(sun=(2.6,.05),low='#b87860',top='#1c2440',st=.4);c=inst(p,(0,0,0),.55);[inst(p,(-330+i*170,500+i*260,0),.6) for i in range(8)];l=point((60,-150,130),0,'#6fc8ff',14);m=live('cg','#8fdcff',26);G=[sphere(8,m,(0,0,-9000),24) for _ in range(4)];X=[];M_=Matrix.Rotation(.55,3,'Z')
    for x,z in((-37,117),(-37,150),(34,117),(34,150)):X.append(M_@V((x,-92,z)))
    mv=dolly((250,-330,8),(215,-300,14),(6,-20,112),lens=30)
    def up(t,T):
        k=ss(.4,T-.4,t)
        for g,x in zip(G,X):g.location=x;g.scale=(.2+.95*k*(.92+.08*math.sin(t*17)),)*3;alpha(g,k)
        l.data.energy=6e7*k*k;mv(t/T,t)
    return up
@shot('h08','h4+.75',fps=12,spp=6)
def h08(T):
    p=field(sun=(2.6,.05),low='#b87860',top='#1c2440',st=.4);I=[(-250+i*190+(i%2)*50,i*300) for i in range(8)];[inst(p,(x,y,0),.45) for x,y in I];R=[ray(f'b{i}','#8fdcff',40) for i in range(8)];L=[point((x+30,y-120,230),0,'#8fdcff',30) for x,y in I[:4]];mv=dolly((-420,-640,16),(-400,-600,22),(150,300,230),lens=24,shake=.0)
    def up(t,T):
        for i,(r,(x,y)) in enumerate(zip(R,I)):
            u=t-.12-.21*i;k=0 if u<0 else math.exp(-((u%1.55))*1.9);a=V((x+45,y-85,150));r(a,a+V((900,-300,3800)),2.0+5*k,k*1.2)
            if i<4:L[i].data.energy=1.6e8*k
        s=max(0,.6-(t%1.55))*3.2;mv(t/T,t);mv.o.location+=V((noise.noise(V((t*19,0,0))),0,noise.noise(V((0,t*19,0)))))*s*2
    return up
def battle(seed,cam_,at,beams,booms,n=360,lens=28,speed=9,big=True,rot=2.8,look2=None):
    starworld();E,o,c=earth(30,(0,0,-32.5),(-.7,-.6,.3),rot=rot);p=FIST(3);g=np.random.default_rng(seed);O=fleet(p,26,(0,26,6),(30,16,4),seed=seed,rot=(-.2,0,.1));f=fighter();fn=lambda t,k:V(((k[0]-.5)*34+1.6*S(t*1.8+k[3]*9),30-(t*speed+k[1]*44)%46,1.6+k[2]*5+.8*S(t*2.1+k[4]*8)));s=swarm(f,n,fn,seed,.9);B=Booms(seed);T_=6;[B.fire(g.uniform(0,T_),(g.uniform(-13,13),g.uniform(-4,24),g.uniform(1.5,8)),g.uniform(.35,1.1),g.uniform(.8,1.5)) for _ in range(booms)]
    if big:[B.fire(.6+1.1*i,tuple(O[i][0].location+V((0,0,1.4))),3.4,2.6) for i in range(4)]
    R=[(ray(f'b{i}','#9fe0ff',34),V((g.uniform(-16,16),g.uniform(-2,22),-6)),V((g.uniform(-14,14),g.uniform(6,34),22)),g.random()) for i in range(beams)];l=[point((0,8,5),0,'#ffa060',2),point((-8,14,6),0,'#9fe0ff',2)];mv=dolly(*cam_,at,look2,lens=lens)
    def up(t,T):
        s(t);B(t);K=0
        for r,a,b,q in R:
            k=math.exp(-((t+q*1.4)%1.4)*2.4);sw=V((3*math.sin(t*.8+q*9),0,0));r(a+sw,b+sw*2,.05+.16*k,k);K=max(K,k)
        l[0].data.energy=9000*(.5+.5*noise.noise(V((t*7,0,0))));l[1].data.energy=9000*K
        for i in range(4):O[i][0].hide_render=t>1.5+1.1*i
        mv(t/T,t)
    return up
@shot('h09','h4+4.2',fps=12,spp=6)
def h09(T):return battle(21,((-3,-14,3.0),(1,-11,4.4)),(0,10,3.6),6,46)
@shot('h10','h4+7.4',fps=12,spp=6)
def h10(T):
    starworld();E,o,c=earth(30,(0,0,-32.5),(-.7,-.6,.3),rot=3.3);p=FIST(3);a=inst(p,(0,5,2.2),(-.1,.2,.5),2.6);f=fighter();fn=lambda t,k:V(((k[0]-.5)*24,22-(t*8+k[1]*40)%40,1+k[2]*7));s=swarm(f,150,fn,8,1);B=Booms(9);[B.fire(1.0+.28*i,(-1.6+.9*i,3.2-.5*(i%3),4.2+1.1*math.sin(i*2.1)),1.0+.5*i*.4,1.9) for i in range(8)];B.fire(2.9,(0,3,5),7.5,3.2);r=ray('big','#9fe0ff',50);l=point((0,0,6),0,'#ffa860',2);mv=dolly((-9,-11,3.2),(-7.6,-12.6,3.6),(0,4,4.8),lens=30)
    def up(t,T):
        s(t);B(t);k=ss(.5,.62,t)*(1-ss(1.5,1.9,t));r((-5,-14,-8),(3.4,18,13.5),.34*k+.01,k);l.data.energy=3e4*math.exp(-abs(t-3.2)*1.3);a.hide_render=t>3.5;mv(t/T,t);q=max(0,1-abs(t-3.1))*.25;mv.o.location+=V((noise.noise(V((t*21,0,0))),0,noise.noise(V((0,t*21,0)))))*q
    return up
@shot('h11','h4+11.2',fps=12,spp=6)
def h11(T):
    starworld();E,o,c=earth(30,(0,0,-32.5),(-.7,-.6,.3),rot=2.8);f=fighter();h=inst(f,(0,0,0),0,2.2);fn=lambda t,k:V(((k[0]-.5)*22,3+18*k[1]-t*.5,1+k[2]*6));s=swarm(f,120,fn,31,1);B=Booms(12);g=np.random.default_rng(5);[B.fire(.2+.17*i,(g.uniform(-6,6),g.uniform(5,16),g.uniform(2,6)),g.uniform(.5,1.3),1.2) for i in range(22)];R=[ray(f'b{i}','#9fe0ff',40) for i in range(4)];l=point((0,3,5),0,'#9fe0ff',1);mv=dolly((.3,-4.6,3.8),(-.2,-4.4,3.7),(0,6,3.4),lens=30)
    def up(t,T):
        s(t);B(t);p=V((.9*math.sin(t*1.7),.0,3.2+.35*math.sin(t*2.3)));h.location=p;h.rotation_euler=(.1*C(t*2.3),.6*math.cos(t*1.7),PI)
        for i,r in enumerate(R):k=math.exp(-((t+.37*i)%1.5)*2.6);x=(-3,2.6,-1.4,4.2)[i];r((x,1+2*i,-8),(x+1.5,6+2*i,16),.05+.14*k,k)
        l.data.energy=2500*max(math.exp(-((t+.37*i)%1.5)*2.6) for i in range(4));mv(t/T,t);mv.o.location+=V((.3*math.sin(t*1.7),0,.12*math.sin(t*2.3)));look(mv.o,(0,6,3.4),.16*math.sin(t*1.7))
    return up
@shot('h12','h4+14.6',fps=12,spp=6)
def h12(T):return battle(44,((9,-16,9),(5,-13,8)),(-1,9,3.2),9,80,n=260,rot=3.6)
@shot('h13','h4+17.8',fps=8)
def h13(T):
    M=night(1.0);P=[]
    for i,(n,x,y,r) in enumerate((('worker2',-.7,0,PI-.1),('girl',.05,-.1,PI),('worker',.85,.1,PI+.15))):H=who(n);H.stand();H.rig.location=(x,y,0);H.rig.rotation_euler=(0,0,r);P.append(Act(H,i))
    B=Booms(6);g=np.random.default_rng(8);[B.fire(g.uniform(-.6,5),(g.uniform(-60,60),110,g.uniform(28,70)),g.uniform(3,11),g.uniform(1.4,2.6)) for _ in range(34)];R=[ray(f'b{i}','#9fe0ff',26) for i in range(5)];l=area((0,30,30),(0,0,1.4),16,0,'#ffb070');area((0,-4,3),(0,0,1.4),2,20,'#7f9fd0');mv=dolly((.2,-3.4,1.25),(.1,-3.0,1.2),(.1,8,3.4),lens=26)
    def up(t,T):
        [a(t,pitch=-.42) for a in P];B(t);K=0
        for i,r in enumerate(R):k=math.exp(-((t+.31*i)%1.6)*1.8);K=max(K,k);r((-50+25*i,120,0),(-30+25*i,130,160),.35+.6*k,k)
        l.data.energy=26000*(.5+K);mv(t/T,t)
    return up
@shot('h14','h5+.4')
def h14(T):
    starworld();E,o,c=earth(30,(0,0,-33),(.9,-.3,.25),rot=3.0);p=FIST(3);g=np.random.default_rng(3);O=[]
    for i in range(16):
        q=inst(p,tuple(V((g.uniform(-15,15),g.uniform(2,34),g.uniform(-.5,7)))),tuple(g.uniform(0,6,3)),g.uniform(.5,1.4));q.data=p.data if i else p.data;O.append((q,V(g.normal(0,.05,3))))
    f=fighter();O+=[(inst(f,tuple(V((g.uniform(-14,14),g.uniform(-6,26),g.uniform(0,7)))),tuple(g.uniform(0,6,3)),g.uniform(.6,1.3)),V(g.normal(0,.16,3))) for _ in range(120)];R=rocks(90,V((10,10,3)),(.02,.32),4,tint='#5a5450');[setattr(r[0],'location',r[0].location+V((0,8,3))) for r in R];O+=R;b=[(o_,o_.rotation_euler.copy(),v) for o_,v in O];mv=dolly((-3,-13,3.4),(-.5,-12,3.0),(0,8,2.6),lens=28)
    def up(t,T):[setattr(o_,'rotation_euler',(r.x+v.x*t,r.y+v.y*t,r.z+v.z*t)) for o_,r,v in b];mv(t/T,t)
    return up
@shot('h15','h6-.3')
def h15(T):
    night(.8,rot=2.6);P=[]
    for i,(n,x,y,r) in enumerate((('worker3',-.62,.35,.25),('girl',-.05,0,0),('worker2',.55,.3,-.2))):H=who(n);H.stand();H.rig.location=(x,y,0);H.rig.rotation_euler=(0,0,r);P.append(Act(H,i,dict(browInnerUp=.65,eyeWide=.15,mouthFrown=.25)))
    l=area((0,-7,7),(0,0,1.4),4,900,'#ff9a58');area((-2.5,2,2.5),(0,0,1.4),1,60,'#8fb0ff');mv=dolly((-.6,-2.5,1.30),(-.25,-1.95,1.30),(-.05,0,1.34),lens=44,focus=(-.05,-.05,1.35))
    def up(t,T):[a(t,pitch=-.28) for a in P];l.data.energy=700*(1+.55*noise.noise(V((t*3.2,0,0))));mv(t/T,t)
    return up
@shot('h16','h6+3.4')
def h16(T):
    night(.9);m=live('ember','#ff8a40',50);bm=bmesh.new();bmesh.ops.create_cone(bm,segments=6,radius1=1,radius2=.05,depth=26);me=bpy.data.meshes.new('e');bm.to_mesh(me);bm.free();me.materials.append(m);g=np.random.default_rng(5);O=[(link(bpy.data.objects.new('e',me)),g.random(5)) for _ in range(90)];p=field if 0 else None;c=proto(CAN,60);c.location=(-46,150,-4);c.rotation_euler=(0,0,.5);d=V((.55,-.12,-.42)).normalized();mv=dolly((0,0,1.6),(0,0,1.6),(0,80,30),(-4,80,28),lens=26)
    def up(t,T):
        for o,q in O:u=(t*(.10+.12*q[3])+q[0])%1;o.location=V((-130+190*q[1],170+60*q[2],56+64*q[4]))+d*(u*95);o.rotation_euler=(-d).to_track_quat('Z','Y').to_euler();o.scale=(.16+.25*q[3],)*2+(.35+.5*q[2],);alpha(o,math.sin(PI*u)**.6*(.7+.3*math.sin(t*20+q[0]*50)))
        mv(t/T,t)
    return up
@shot('h17','h7-.4')
def h17(T):
    starworld();E,o,c=earth(30,(-6,22,-34),(1,-.4,.3),rot=1.0);p=FIST(3);a=inst(p,(0,0,0),(.3,.5,.9),2.0);g=np.random.default_rng(3);f=fighter();O=[(inst(f,tuple(V((g.uniform(-9,9),g.uniform(-4,14),g.uniform(-3,7)))),tuple(g.uniform(0,6,3)),g.uniform(.4,1)),V(g.normal(0,.12,3))) for _ in range(40)];H=[glb('781e531c',.5,loc=(-5.5+1.3*i,-5.6-.7*i,1.0+.5*i),rot=2.4) for i in range(3)];l=point((0,-1,3),200,'#ff5a30',.3);mv=dolly((-7,-11,2.6),(-5,-10.6,3.0),(0,0,3.0),lens=32)
    def up(t,T):a.rotation_euler=(.3+t*.02,.5,.9+t*.03);[setattr(o_.rotation_euler,'x',v.x*t*4) for o_,v in O];l.data.energy=260*(noise.noise(V((t*9,0,0)))>.05);[setattr(h,'location',h.location+V((.008,.02,.004))) for h in H];mv(t/T,t)
    return up
def dock(h=9,light=1):
    "the captured warship, indoors"
    shed(16,30,16,light);p=proto('e4deac74',h);p.rotation_euler=(0,0,.45);K=pbr('gan','#a87420',.45,.6,.6);[beam((x,y,0),(x,y,h*.9),.22,.22,'#a80',K,.01) for x in(-h*.8,h*.8) for y in(-3,3)];[beam((-h*.8,y,h*.9),(h*.8,y,h*.9),.25,.3,'#a80',K,.01) for y in(-3,3)];area((-8,-9,9),(0,0,4),4,2600*light,'#ffe4c0');area((9,6,10),(0,0,4),4,3800*light,'#9fc4ff');return p
@shot('h18','h8-.3')
def h18(T):
    dock();W=who('wanjiru');W.stand();W.rig.location=(-.5,-8.6,0);W.rig.rotation_euler=(0,0,PI);R=who('reyes');R.stand();R.rig.location=(.45,-8.5,0);R.rig.rotation_euler=(0,0,PI+.1);A=[Act(W,1),Act(R,2)];mv=dolly((-.3,-11.6,1.35),(-.1,-10.9,1.45),(0,0,3.8),lens=26)
    def up(t,T):A[0](t,pitch=-.3,yaw=.2*ss(1,2.4,t));A[1](t,pitch=-.25);mv(t/T,t)
    return up
