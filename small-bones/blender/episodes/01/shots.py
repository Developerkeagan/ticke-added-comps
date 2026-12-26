"""Small Bones, Episode 1. Every shot, in order. Times come from the narration (timing.js)."""
from sets import *
# ================= ACT ONE: MARS
def march(T,n=3):pass
@shot('a01','start',fps=8)
def a01(T):
    starworld();H=hall(4);gates(H)(1);S=[]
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
    M,f=dig(sink=.05,sun=(1.0,.35));P=points([f]);c=P.mean(0);d=P-c;ax=np.linalg.svd(d[::50],full_matrices=False)[2][0];u=d@ax;w=d-np.outer(u,ax);r=np.linalg.norm(w,axis=1);ft=P[np.argsort(-r)[:400]].mean(0);ft=P[np.linalg.norm(P-ft,axis=1)<.09].mean(0) if (np.linalg.norm(P-ft,axis=1)<.09).any() else P[np.argmax(r)];e1,e2=P[u>np.quantile(u,.985)],P[u<np.quantile(u,.015)];sk=(e1 if e1[:,2].max()>e2[:,2].max() else e2).mean(0);F,K=V(ft),V(sk);o=(F-V(c));o.z=0;o.normalize();mv=dolly(tuple(F+o*.34+V((0,0,.13))),tuple(F.lerp(K,.35)+o*.42+V((0,0,.17))),tuple(F+V((0,0,.01))),tuple(F.lerp(K,.62)+V((0,0,.03))),lens=52,f=5);l=point(tuple(F.lerp(K,.4)+V((0,0,.05))),0,'#7fd0ff',.02)
    def up(t,T):alpha(f,.03*ss(2.0,T-.6,t)*(.8+.2*math.sin(t*3)));mv(t/T,t)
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
    marssky((1.0,.45));M=Mars(rocks=160,fine=5);h0=M.h;R=Rover(M.h);f=edge(M);b=M.base.copy();mv=dolly((-3.7,-3.4,.75),(-3.2,-3.3,.62),(-1.1,-1.6,.25),(-1.15,-2.0,.12),lens=38);P=dust('#c39470',7,thick=.2);K=[inst(M.kinds[i%5],(0,0,-50),i,.010+.006*(i%4)) for i in range(14)]
    def up(t,T):
        k=ss(1.5,2.5,t);M.base=b-.22*k*np.exp(-(M.pit/.84)**4);M.Z=np.minimum(M.Z,M.base+.02);R.g=lambda x,y:h0(x,y)-.22*k*math.exp(-(math.hypot((x+1.15)*.9,y+2.35)/.84)**4);drive(R,M,min(t,2.7),-.45+.25,.30,lambda s:0);P([(V((-1.2+.25*S(i*2),-2.2+.3*C(i*2),.05)),(t-1.6-.12*i)/2.2,.7) for i in range(7)])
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
    hdri('rogland_clear_night',.9,1.2);D_=[glb('f01a91e9',h,loc=p,rot=r) for h,p,r in((9,(0,0,0),.5),(7,(9,11,0),.4),(7,(-10,14,0),.7),(6,(20,24,0),.5))];l=point((1.2,-.6,1.2),60,'#ff5030',.1);area((-8,-8,6),(0,0,4),3,900,'#9fc0ff');mv=dolly((-6,-10,1.2),(-4.6,-9.4,1.3),(.4,0,5.2),lens=26)
    def up(t,T):0;l.data.energy=60*(math.sin(t*4)>0);mv(t/T,t)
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
    starworld();E,o,c=earth(10,(-7,6,-4),(1,-.5,.2),rot=.8);m=sphere(1.4,planetm('moon',['#4a4a4c','#7a7a7c','#9a9896','#5a5a5c'],sc=2.4,turb=.2,stretch=1),(5.2,-3,2.6));m.visible_shadow=False;s=glb('666833e1',.10,loc=(-.6,-11,.55));s.rotation_euler=(.1,.1,-1.2);l=point((0,0,0),0);mv=dolly((-.2,-13.6,.9),(.1,-13.3,.95),(1.2,-3,1.2),lens=32)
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
def SHIP(h=3):
    "the Skarn ship, turned so the open claw is the nose, centred on itself"
    p=FIST(h);X=np.array([v.co for v in p.data.vertices]);c=(X.min(0)+X.max(0))/2;p.data.transform(Matrix.Rotation(PI/2,4,'Z')@Matrix.Translation(-V(c)));windows(p);return p
def windows(p,col='#ffc890',sc=46,es=7,dens=.80):
    "thousands of tiny lit windows. Nothing says size like small lights"
    for m in p.data.materials:
        t=m and m.node_tree;b=[n for n in t.nodes if n.type=='BSDF_PRINCIPLED'] if m else []
        if not b or b[0].inputs['Emission Strength'].default_value>.5:continue
        L=t.links.new;tc=nd(t,'ShaderNodeTexCoord');v=nd(t,'ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=sc;L(tc.outputs['Object'],v.inputs['Vector']);a=nd(t,'ShaderNodeMath',operation='LESS_THAN');a.inputs[1].default_value=.16;L(v.outputs['Distance'],a.inputs[0]);q=nd(t,'ShaderNodeSeparateColor');L(v.outputs['Color'],q.inputs[0]);g=nd(t,'ShaderNodeMath',operation='GREATER_THAN');g.inputs[1].default_value=dens;L(q.outputs[0],g.inputs[0]);x=nd(t,'ShaderNodeMath',operation='MULTIPLY');L(a.outputs[0],x.inputs[0]);L(g.outputs[0],x.inputs[1]);y=nd(t,'ShaderNodeMath',operation='MULTIPLY');L(x.outputs[0],y.inputs[0]);y.inputs[1].default_value=es;b[0].inputs['Emission Color'].default_value=(*hx(col),1);L(y.outputs[0],b[0].inputs['Emission Strength'])
def eye(o,s=None):
    "where its laser comes out: the middle of the claw"
    k=o.scale.x;return V(o.location)+o.rotation_quaternion@V((0,-.30*k,0))
def skarn(p,n,c,spread,at,jit=2.5,s=(.8,1.2),seed=1):
    "a fleet with every nose on the target"
    O=fleet(p,n,c,spread,s,seed);g=np.random.default_rng(seed+99);[face(o,V(at)+V(g.normal(0,jit,3)),float(g.uniform(0,6))) for o,_ in O];return O
RED='#ff4a22'
class Lasers:
    "red fire from the claws: each ship on its own beat, always from its eye to what it faces"
    def __init__(s,ships,hit,n=6,r=.05,seed=3,beat=1.5):
        g=np.random.default_rng(seed);s.r=r;s.b=beat;m=live('chg','#ff7a4a',30);s.L=[(ray(f'rl{i}',RED,34),sphere(1,m,(0,0,-900),16),ships[i%len(ships)],hit(i,g),i*beat/n) for i in range(n)]
    def __call__(s,t,off=()):
        for i,(r,c,o,h,q) in enumerate(s.L):
            u=((t+q)%s.b)/s.b;a=eye(o);dead=o.hide_render;k=0 if dead else ss(.42,.46,u)*(1-ss(.62,.95,u));ch=0 if dead else ss(0,.42,u)*(1-ss(.46,.8,u));face(o,h);r(a,h,s.r*(.6+.8*k),k*1.1);c.location=a;c.scale=(max(.001,s.r*5*ch),)*3;alpha(c,ch)
def ground(x,y,c=(0,0,-32.5),R=30.0):return V((x,y,c[2]+math.sqrt(R*R-(x-c[0])**2-(y-c[1])**2)))
def battery(a,at,w=.16):
    "four barrel mouths of a far-off cannon, seen from space"
    d=(V(at)-V(a)).normalized();x=d.orthogonal().normalized();y=d.cross(x);return [V(a)+(x*i+y*j)*w for i in(-1,1) for j in(-1,1)]
def fleet(p,n,c,spread,s=(.8,1.2),seed=1,rot=(0,0,0)):
    g=np.random.default_rng(seed);O=[]
    for i in range(n):O.append((inst(p,tuple(V(c)+V(g.uniform(-1,1,3)*spread)),tuple(V(rot)+V(g.normal(0,.05,3))),float(g.uniform(*s))),g.random()))
    return O
@shot('f01','f1-.3')
def f01(T):
    starworld(1.2,'#2a1420',.8);p=SHIP(3);O=fleet(p,26,(3,14,0),(18,22,7),seed=4,rot=(0,0,.4));o=sphere(9,planetm('gg',['#2a0e0a','#6a2414','#a8502a','#3a1410','#c87a48'],sc=1.1,turb=1.2,stretch=7),(-16,34,-6));atmo(9.15,'#ff7a40',(-16,34,-6),es=.8,sd=(1,-.6,.4));sun((-1,.6,-.4),4,'#ffd0a8');mv=dolly((0,-14,1.2),(1.4,-9,1.6),(0,10,.2),lens=30)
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
    starworld(1,'#2a1420',.6);c=V((4,8,-7));o=sphere(10,planetm('w2',['#1c2a1c','#3a5a3a','#8a8a5a','#24403a','#c8b88a'],sc=2.2,turb=.8,stretch=1.6),c);atmo(10.2,'#a8e0b0',c,es=1.4,sd=(-1,-.5,.6));sun((1,.5,-.6),4.5);p=SHIP(2.2);O=skarn(p,16,(-1,-2,4.6),(9,4,1.5),(2.5,-.5,-1),2,seed=9);B=Booms(4)
    hit=lambda i,g:c+V((-5.5+1.5*i,-6.5+.5*(i%3),4.6+.7*((i*2)%3))).normalized()*10.05
    Z=Lasers([O[i][0] for i in(0,2,4,6,8,10,12)],hit,7,.045,beat=1.7);[B.fire(1.7*(j+.44)-q,h,.55,1.5) for r,k,s_,h,q in Z.L for j in range(-1,4)];mv=dolly((-3,-15,4.4),(-1.6,-14,4.8),(1.2,2,1.4),lens=30)
    def up(t,T):Z(t);B(t);mv(t/T,t)
    return up
@shot('f06','f3a',fps=8)
def f06(T):
    M,p=warband(sun=(2.2,.16),low='#b85a38',top='#3a2a34');B=Booms(8);[B.fire(.3+.7*i,((-9+5*i)%17-8,22+3*(i%3),1.5),3.2,2.2) for i in range(7)];O=[(inst(p,(0,0,0)),V((c*2.6+.4*r,r*3.2,0))) for r in range(4) for c in range(-3-r,4+r)];w=Walk(O[0][0],hip=.40,knee=.18,legs=4,ymid=.1,stride=.42);[setattr(o,'data',w.o.data) for o,_ in O];P=dust('#8a5038',14,lum=.16);l=area((0,24,8),(0,0,1.5),10,9000,'#ff7a3a');area((-6,-9,5),(0,2,1.5),3,700,'#ffc0a0');mv=dolly((1.2,-6.6,.8),(.8,-7.6,1.0),(0,4,1.8),lens=30)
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
def city():
    "town blocks, already joined into one mesh"
    with bpy.data.libraries.load(AS+'/glb/a2d5c7bf/join.blend') as(a,b):b.objects=a.objects
    o=link(b.objects[0]);X=points([o]);c=(X.min(0)+X.max(0))/2;o.data.transform(Matrix.Translation((-c[0],-c[1],-X[:,2].min())));bpy.context.view_layer.update();return park(o)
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
def town(at=[(0,0)],col='#e8a878',w=520):
    "real blocks and streets round the base, so the cannon has something to tower over"
    C_=city();[haze(m,col=col,near=600,far=8000,amt=.8) for m in C_.data.materials if m];return [inst(C_,(x,y,0),r,w/C_.dimensions.x) for x,y,r in at]
def field(n=12,hz=.8,sun=(-1.1,.16),top='#4a5a80',low='#e8a878',st=.9,scale=1,**k):
    "twelve of them on a salt desert, taller than cathedrals"
    marssky(sun,low=low,top=top,st=st,energy=4.2);b=box(9000,9000,1,'#555',(0,3000,-.5),m=haze(pm('salt','red_laterite_soil_stones',.02,'#b0a494',.8,.3),col=low,near=600,far=8000,amt=.8),bev=0);p=park(proto(CAN,165));[haze(m,col=low,near=600,far=8000,amt=.8) for m in p.data.materials if m];return p
@shot('g10','g6-.3')
def g10(T):
    p=field();c=inst(p,(0,0,0),.5);C_=city();a=inst(C_,(-60,-330,0),.1,520/C_.dimensions.x);[haze(m,col='#e8a878',near=600,far=8000,amt=.8) for m in C_.data.materials if m];mv=dolly((-75,-500,26),(-35,-455,44),(0,0,78),(0,0,96),lens=24)
    def up(t,T):mv(t/T,t)
    return up
@shot('g11','g6+2.4')
def g11(T):
    p=field();town([(-560,-330,.1),(-150,-420,1.7)]);[inst(p,(-420+(i%4)*300+(i//4)*60,(i//4)*420+(i%4)*90,0),1.25) for i in range(12)];mv=dolly((-760,-640,24),(-700,-600,70),(0,200,130),lens=24)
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
    starworld();E,o,c=earth(30,(0,0,-34),(-.8,-.5,.35),rot=2.0,lights=1);p=SHIP(3);O=skarn(p,54,(0,6,7),(22,16,3.2),(-3,-22,-8),3,seed=11);big=inst(p,(5.5,1.5,6.6),0,4.6);face(big,(-6,-24,-8));O.append((big,0));mv=dolly((-9,-19,4.4),(-6,-17,5.4),(1,4,2.4),lens=28)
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
    starworld();E,o,c=earth(30,(0,20,-36),(-.8,-.6,.35),rot=2.4);p=SHIP(3);a=inst(p,(0,.8,3.7),0,3.7);face(a,(-5,-14,2.2));O=skarn(p,9,(4,26,5),(24,12,6),(-5,-14,0),3,seed=12);f=fighter();d=V((-.32,-1,-.10)).normalized()
    def fn(t,k):
        t0=.4+k[0]*3.6;u=t-t0
        if u<0:return None
        r=.35+1.7*k[1]+u*(.6+1.6*k[2]);an=k[3]*6.3+u*.4;return V((-.3,-3.6,3.3))+d*(u*(3.2+u*2.2))+V((r*C(an),0,r*S(an)*.7))
    s=swarm(f,420,fn,3,.36);l=point((-.3,-3,3.4),0,'#ff6a30',.5);sun((.5,.6,-.6),1.5,'#ffd0b0');mv=dolly((-6.5,-13,4.6),(-5,-14.5,4.0),(0,-2,3.2),lens=30)
    def up(t,T):s(t);l.data.energy=5000*ss(.1,1,t);mv(t/T,t)
    return up
@shot('h06','h3+3.4',fps=8)
def h06(T):
    starworld();E,o,c=earth(30,(0,0,-32.5),(-.7,-.6,.3),rot=2.8);p=SHIP(3);O=skarn(p,34,(0,34,7),(34,18,4),(0,-14,-6),3,(1.1,2.6),13);Z=Lasers([O[i][0] for i in range(6)],lambda i,g:ground(-9+3.6*i,4+(i%3)*2),6,.05);f=fighter();fn=lambda t,k:V(((k[0]-.5)*34+1.2*S(t*1.4+k[3]*9),34-(t*9+k[1]*44)%46,2.4+k[2]*4.2-(.03*t)+.5*S(t*1.7+k[4]*8)));s=swarm(f,700,fn,5,.5);mv=dolly((-2,-13,3.8),(2,-12,3.4),(0,8,2.8),lens=26)
    def up(t,T):s(t);Z(t);mv(t/T,t,);look(mv.o,(0,8,2.8),.12*math.sin(t*.8))
    return up
@shot('h07','h4-1.6',fps=12)
def h07(T):
    p=field(sun=(2.6,.05),low='#b87860',top='#1c2440',st=.4);Gun.parts(CAN,165,lambda m:haze(m,col='#b87860',near=600,far=8000,amt=.8));at=V((560,-1500,1150));c=Gun((0,0,0),1.35,.55);W=[Gun((-520+i*420,900+i*420,0),1.35,.3) for i in range(6)];town([(-60,-330,.1),(480,-150,1.3)],'#b87860');l=point((60,-150,130),0,'#6fc8ff',20);m=live('cg','#8fdcff',26);G=[sphere(7,m,(0,0,-9000),24) for _ in range(4)];mv=dolly((-95,-560,22),(-70,-530,30),(10,0,150),(20,0,172),lens=24)
    def up(t,T):
        u=ease(t/1.35);c.aim(at,u,(-1.25,-.02));k=ss(1.0,T-.3,t)
        for i,w in enumerate(W):w.aim(at,ease((t-.10-.05*i)/1.35),(-1.25,-.02))
        for g,x in zip(G,c.tips()):g.location=x;g.scale=(.2+2.2*k*(.92+.08*math.sin(t*17)),)*3;alpha(g,k)
        l.location=sum(c.tips(),V())/4+V((0,-30,0));l.data.energy=1.5e7*k*k;mv(t/T,t)
    return up
@shot('h08','h4+.75',fps=12)
def h08(T):
    p=field(sun=(2.6,.05),low='#b87860',top='#1c2440',st=.4);Gun.parts(CAN,165,lambda m:haze(m,col='#b87860',near=600,far=8000,amt=.8));I=[(-200+i*330+(i%2)*60,i*430) for i in range(8)];at=V((2700,1650,1750));W=[Gun((x,y,0),1.05) for x,y in I];town([(-330,-330,.2),(280,-200,1.4)],'#b87860');[w.aim(at) for w in W];q=SHIP(1500);[haze(m,col='#4a3038',near=500,far=9000,amt=.72) for m in q.data.materials if m];a=inst(q,at);face(a,(-250,-100,60));Q=[inst(q,at+V(d),0,k) for d,k in(((-2300,1500,500),.9),((1500,2600,-300),1.1),((-600,3600,700),1.0))];[face(o,(300,0,0)) for o in Q]
    R=[[ray(f'b{i}{j}','#8fdcff',40) for j in range(4)] for i in range(8)];L=[point((x+90,y-60,290),0,'#8fdcff',40) for x,y in I[:4]];B=Booms(5);[B.fire(.16+.21*i,at+V((170*S(i*2),-260,170*C(i*3))),200+45*i,1.6) for i in range(8)];B.fire(1.75,at,1250,2.6);red=ray('rr',RED,40);mv=dolly((-560,-760,16),(-535,-725,26),(560,480,430),lens=22)
    def up(t,T):
        B(t)
        for i,w in enumerate(W):
            u=t-.12-.21*i;k=0 if u<0 else math.exp(-(u%1.55)*1.9);volley(R[i],w.tips(),at,2.2+4.2*k,k*1.2)
            if i<4:L[i].data.energy=1.5e8*k
        k=ss(.05,.15,t)*(1-ss(.35,.7,t));red(eye(a)+V((0,0,0)),(700,1300,0),14*k+.1,k);a.hide_render=t>2.0;s=max(0,.6-(t%1.55))*3.2;mv(t/T,t);mv.o.location+=V((noise.noise(V((t*19,0,0))),0,noise.noise(V((0,t*19,0)))))*s*2
    return up
def battle(seed,cam_,at,beams,booms,n=360,lens=28,speed=9,rot=2.8,look2=None):
    "cannons on the ground pick a ship, four beams meet on it, it burns. The ships face us and answer in red"
    starworld();E,o,c=earth(30,(0,0,-32.5),(-.7,-.6,.3),rot=rot);p=SHIP(3);g=np.random.default_rng(seed);O=[a for a,_ in skarn(p,24,(0,24,7.5),(27,14,3.2),(0,-6,-8),3,(1.0,2.3),seed)];O.sort(key=lambda a:a.location.y);O[-1].scale=O[-2].scale=(4.2,)*3;f=fighter();fn=lambda t,k:V(((k[0]-.5)*34+1.6*S(t*1.8+k[3]*9),30-(t*speed+k[1]*44)%46,1.6+k[2]*5+.8*S(t*2.1+k[4]*8)));s=swarm(f,n,fn,seed,.42);B=Booms(seed);[B.fire(g.uniform(0,5),(g.uniform(-13,13),g.uniform(-2,24),g.uniform(1.5,8)),g.uniform(.25,.6),g.uniform(.8,1.3)) for _ in range(booms)]
    hit=[(.15+.5*j,O[j]) for j in range(beams)];V_=[]
    for j,(t0,a) in enumerate(hit):site=ground((-7,6,-1,10,-11)[j%5],(5,7,8,6,8)[j%5]);V_.append((t0,a,battery(site,a.location),[ray(f'b{j}{i}','#9fe0ff',34) for i in range(4)]));B.fire(t0+.08,a.location,.9*a.scale.x,1.2);B.fire(t0+.42,a.location,2.7*a.scale.x,2.2)
    Z=Lasers(O[beams:beams+7],lambda i,g:ground(-10+3.3*i,3+(i%3)*2.2),7,.045,seed);l=[point((0,8,5),0,'#ffa060',2),point((-8,14,6),0,'#9fe0ff',2)];mv=dolly(*cam_,at,look2,lens=lens)
    def up(t,T):
        s(t);B(t);Z(t);K=0
        for t0,a,tp,R in V_:u=t-t0;k=0 if u<0 else math.exp(-max(0,u-.25)*4.5);volley(R,tp,a.location,.03+.05*k,k);K=max(K,k);a.hide_render=u>.75
        l[0].data.energy=9000*(.5+.5*noise.noise(V((t*7,0,0))));l[1].data.energy=9000*K;mv(t/T,t)
    return up
@shot('h09','h4+4.2',fps=12)
def h09(T):return battle(21,((-3,-14,3.0),(1,-11,4.4)),(0,10,3.6),7,22)
@shot('h10','h4+7.4',fps=12)
def h10(T):
    starworld();E,o,c=earth(30,(0,0,-32.5),(-.7,-.6,.3),rot=3.3);p=SHIP(3);a=inst(p,(0,5,5.4),0,3.4);face(a,(-9,-12,.5));H_=(-6,-9,-6);f=fighter();fn=lambda t,k:V(((k[0]-.5)*24,22-(t*8+k[1]*40)%40,1+k[2]*7));s=swarm(f,320,fn,8,.30);B=Booms(9);[B.fire(1.0+.28*i,(-1.6+.9*i,3.2-.5*(i%3),4.2+1.1*math.sin(i*2.1)),1.0+.5*i*.4,1.9) for i in range(8)];B.fire(2.9,(0,3,5),7.5,3.2);R=[ray(f'big{i}','#9fe0ff',44) for i in range(4)];red=ray('red',RED,44);cg=sphere(1,live('cg','#ff7a4a',30),(0,0,0),24);l=point((0,0,6),0,'#ffa860',2);mv=dolly((-9,-11,3.2),(-7.6,-12.6,3.6),(0,4,4.8),lens=30)
    def up(t,T):
        s(t);B(t);e_=eye(a);k=ss(.35,.40,t)*(1-ss(.62,.85,t));q=ss(0,.35,t)*(1-ss(.5,.85,t));red(e_,(-3,-16,-7),.16*k+.01,k);cg.location=e_;cg.scale=(.01+.55*q,)*3;alpha(cg,q);k=ss(.9,.98,t)*(1-ss(1.7,2.1,t));volley(R,battery(H_,e_,.75),e_,.10*k+.01,k);l.data.energy=3e4*math.exp(-abs(t-3.2)*1.3);a.hide_render=t>3.5;mv(t/T,t);q=max(0,1-abs(t-3.1))*.25;mv.o.location+=V((noise.noise(V((t*21,0,0))),0,noise.noise(V((0,t*21,0)))))*q
    return up
@shot('h11','h4+11.2',fps=12)
def h11(T):
    starworld();E,o,c=earth(30,(0,0,-32.5),(-.7,-.6,.3),rot=2.8);f=fighter();h=inst(f,(0,0,0),0,2.2);fn=lambda t,k:V(((k[0]-.5)*22,3+18*k[1]-t*.5,1+k[2]*6));s=swarm(f,220,fn,31,.6);B=Booms(12);g=np.random.default_rng(5);[B.fire(.2+.17*i,(g.uniform(-6,6),g.uniform(5,16),g.uniform(2,6)),g.uniform(.5,1.3),1.2) for i in range(22)];p=SHIP(3);D=[inst(p,q,0,2.2) for q in((-6.5,17,6.6),(5.6,19,7.0),(-1.2,24,8.4),(9,24,5.2))];[face(q,(0,-4,1)) for q in D];R=[[ray(f'b{i}{j}','#9fe0ff',36) for j in range(4)] for i in range(4)];Z=Lasers(D,lambda i,g:ground(-6+4*i,6),4,.05,beat=1.6);l=point((0,3,5),0,'#9fe0ff',1);mv=dolly((.3,-4.6,3.8),(-.2,-4.4,3.7),(0,6,3.4),lens=30)
    def up(t,T):
        s(t);B(t);Z(t);p=V((.9*math.sin(t*1.7),.0,3.2+.35*math.sin(t*2.3)));h.location=p;h.rotation_euler=(.1*C(t*2.3),.6*math.cos(t*1.7),PI)
        for i,r in enumerate(R):k=math.exp(-((t+.37*i)%1.5)*2.6);x=(-3,2.6,-1.4,4.2)[i];volley(r,battery((x,2+2*i,-6),D[i].location),D[i].location,.03+.05*k,k)
        l.data.energy=2500*max(math.exp(-((t+.37*i)%1.5)*2.6) for i in range(4));mv(t/T,t);mv.o.location+=V((.3*math.sin(t*1.7),0,.12*math.sin(t*2.3)));look(mv.o,(0,6,3.4),.16*math.sin(t*1.7))
    return up
@shot('h12','h4+14.6',fps=12)
def h12(T):return battle(44,((9,-16,9),(5,-13,8)),(-1,9,3.2),9,34,n=260,rot=3.6)
@shot('h13','h4+17.8',fps=8)
def h13(T):
    M=night(1.0);P=[]
    for i,(n,x,y,r) in enumerate((('worker2',-.7,0,PI-.1),('girl',.05,-.1,PI),('worker',.85,.1,PI+.15))):H=who(n);H.stand();H.rig.location=(x,y,0);H.rig.rotation_euler=(0,0,r);P.append(Act(H,i))
    B=Booms(6);g=np.random.default_rng(8);[B.fire(g.uniform(-.6,5),(g.uniform(-60,60),110,g.uniform(28,70)),g.uniform(3,11),g.uniform(1.4,2.6)) for _ in range(34)];p=SHIP(3);D=[inst(p,q,0,20) for q in((-52,150,58),(14,140,78),(74,160,62))];[face(q,(0,20,4)) for q in D];R=[[ray(f'b{i}{j}','#9fe0ff',22) for j in range(4)] for i in range(5)];Z=Lasers(D,lambda i,g:V((-30+32*i,112,0)),3,.4,beat=2.0);l=area((0,30,30),(0,0,1.4),16,0,'#ffb070');area((0,-4,3),(0,0,1.4),2,20,'#7f9fd0');mv=dolly((.2,-3.4,1.25),(.1,-3.0,1.2),(.1,8,3.4),lens=26)
    def up(t,T):
        [a(t,pitch=-.42) for a in P];B(t);Z(t);K=0
        for i,r in enumerate(R):k=math.exp(-((t+.31*i)%1.6)*1.8);K=max(K,k);q=D[(0,0,1,2,2)[i]].location;volley(r,battery((-50+25*i,118,1),q,1.6),q,.18+.25*k,k)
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
def dock(h=9,light=1,w=0):
    "the captured warship, indoors"
    shed(16,30,16,light) if not w else shed(19,w,34,light);p=proto('e4deac74',h);p.rotation_euler=(0,0,.45);K=pbr('gan','#a87420',.45,.6,.6);[beam((x,y,0),(x,y,h*.9),.22,.22,'#a80',K,.01) for x in(-h*.8,h*.8) for y in(-3,3)];[beam((-h*.8,y,h*.9),(h*.8,y,h*.9),.25,.3,'#a80',K,.01) for y in(-3,3)];area((-8,-9,9),(0,0,4),4,2600*light,'#ffe4c0');area((9,6,10),(0,0,4),4,3800*light,'#9fc4ff');return p
@shot('h18','h8-.3')
def h18(T):
    dock(22,2.4,60);W=who('wanjiru');W.stand();W.rig.location=(-.5,-24.6,0);W.rig.rotation_euler=(0,0,PI);R=who('reyes');R.stand();R.rig.location=(.45,-24.5,0);R.rig.rotation_euler=(0,0,PI+.1);A=[Act(W,1),Act(R,2)];mv=dolly((-.9,-29.4,1.2),(-.5,-28.4,1.3),(0,0,9.4),lens=20)
    def up(t,T):A[0](t,pitch=-.3,yaw=.2*ss(1,2.4,t));A[1](t,pitch=-.25);mv(t/T,t)
    return up
# ================= ACT THREE: WE LEAVE HOME
@shot('i01','i1-.3',fps=6)
def i01(T):
    dock(22,1.7,60);S=[sparks((-7.6,-8.4,13),60,1,dirn=(-.3,-1,.1),r=.05,sp=7),sparks((6,-8,7.0),60,2,dirn=(.4,-1,.2),r=.05,sp=7),sparks((.5,-9,17),50,3,dirn=(0,-1,.1),r=.05,sp=7)];P=[]
    for i,(n,x,y,r) in enumerate((('worker',-4.4,-20.2,2.8),('worker2',2.6,-19,-2.7),('worker3',-.6,-21.5,3.0))):H=who(n);H.stand();H.rig.location=(x,y,0);H.rig.rotation_euler=(0,0,r);P.append(Act(H,i))
    K=pbr('gan2','#a87420',.45,.6,.6);[beam((x*2.4,-12,0),(x*2.4,-12,17),.22,.22,'#a80',K,.01) for x in(-5,-2,1,4)];[box(22,2,.18,'#a80',(-1.2,-12,z),m=K,bev=0) for z in(5.5,11)];mv=dolly((-9,-31,3.4),(-5,-30,2.6),(0,0,9.2),lens=22)
    def up(t,T):[s(t,1 if noise.noise(V((t*1.3,i*7,0)))>-.2 else 0) for i,s in enumerate(S)];[a(t,pitch=-.25) for a in P];mv(t/T,t)
    return up
@shot('i02','i1+4.7',fps=6)
def i02(T):
    dock(12,.7);S=sparks((-.6,-4.4,2.1),110,5,dirn=(-.5,-1,.35),r=.012,sp=4);H=who('worker');H.stand();H.rig.location=(-.7,-5.35,.0);H.rig.rotation_euler=(0,0,PI-.2);[H.hand(q,(s*.10-.02,-.55,1.42),dirn=(0,-1,.2)) for q,s in(('l',1),('r',-1))];a=Act(H,2);tr=glb('9b2cecf1',.22,loc=(-.64,-4.75,1.5),rot=PI/2);W=who('wanjiru');W.stand();W.rig.location=(1.15,-6.3,0);W.rig.rotation_euler=(0,0,PI+.7);b=Act(W,3);mv=dolly((1.7,-9.2,1.5),(.9,-8.7,1.6),(-.1,-4.2,2.1),lens=32)
    def up(t,T):S(t,1 if t%1.9>.3 else 0);a(t);b(t,pitch=-.12);mv(t/T,t)
    return up
SH=dict(a='bbbcc8c6',b='781e531c',c='666833e1')
def hybrid(L=1.0):
    "what we built from theirs: the Skarn claw in white plate and blue light, closed round a human hull"
    p=proto('e4deac74',1);X=np.array([v.co for v in p.data.vertices]);c=(X.min(0)+X.max(0))/2;p.data.transform(Matrix.Translation((0,-.02,0))@Matrix.Diagonal((.66,.95,.66,1))@Matrix.Rotation(PI/2,4,'Z')@Matrix.Translation(-V(c)));bm=bmesh.new();bm.from_mesh(p.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.y>.10 or(v.co.y>-.02 and math.hypot(v.co.x,v.co.z)>.17)],context='VERTS');bm.to_mesh(p.data);bm.free()
    for m,(bc,mt,ro) in zip(p.data.materials,(('#0a1a2a',.2,.4),('#15181d',.8,.4),('#c8641c',.5,.4),('#d4d8dc',.45,.42))):
        b=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0].inputs;b['Base Color'].default_value=(*hx(bc),1);b['Metallic'].default_value=mt;b['Roughness'].default_value=ro;b['Emission Color'].default_value=(*hx('#4fb4ff'),1);b['Emission Strength'].default_value=2.2 if bc=='#0a1a2a' else 0
    windows(p,'#bfe4ff',130,5,.82);q=proto(SH['a'],1);P=points([q]);d=P.max(0)-P.min(0);c=(P.max(0)+P.min(0))/2;q.data.transform(Matrix.Translation((0,.10,0))@Matrix.Scale(1.0/max(d),4)@Matrix.Translation(-V(c)));o=join([p,q],'hybrid');o.data.transform(Matrix.Scale(L,4));return park(o)
def ship(k,L=1.0):
    "a human ship, nose to -Y, L long, engines lit"
    if k=='h':return hybrid(L)
    p=proto(SH[k],1);P=points([p]);d=P.max(0)-P.min(0);c=(P.max(0)+P.min(0))/2;q=Matrix.Scale(L/max(d[0],d[1]),4)@Matrix.Rotation(-PI/2 if d[0]>d[1]*1.15 else 0,4,'Z')@Matrix.Translation(-V(c));p.data.transform(q);[regrade_m(m,sat=.8,val=1.1) for m in p.data.materials if m];return park(p)
def flame(o,L,col='#8fd0ff',w=.05,es=30):
    "engine glow at the stern"
    m=bpy.data.materials.get('fl'+col) or soft('fl'+col,col,es);s=link(bpy.data.objects.new('fl',FM(m)));s.parent=o;s.location=(0,L*.47,0);s.scale=(L*w*.7,L*.13,L*w*.7);return s
def soft(n,col,es):
    "glow that fades along its length and at its edges"
    m=live(n,col,es);t=m.node_tree;e=[q for q in t.nodes if q.type=='EMISSION'][0];s0=e.inputs[1].links[0].from_socket;tc=nd(t,'ShaderNodeTexCoord');x=nd(t,'ShaderNodeSeparateXYZ');t.links.new(tc.outputs['Object'],x.inputs[0]);r=nd(t,'ShaderNodeMapRange');r.inputs[1].default_value=0;r.inputs[2].default_value=1.9;r.inputs[3].default_value=1;r.inputs[4].default_value=0;t.links.new(x.outputs[1],r.inputs[0]);p=nd(t,'ShaderNodeMath',operation='POWER');t.links.new(r.outputs[0],p.inputs[0]);p.inputs[1].default_value=3.0;w=nd(t,'ShaderNodeLayerWeight');i=nd(t,'ShaderNodeMath',operation='SUBTRACT');i.inputs[0].default_value=1;t.links.new(w.outputs['Facing'],i.inputs[1]);a=nd(t,'ShaderNodeMath',operation='MULTIPLY');t.links.new(p.outputs[0],a.inputs[0]);t.links.new(i.outputs[0],a.inputs[1]);b=nd(t,'ShaderNodeMath',operation='MULTIPLY');t.links.new(a.outputs[0],b.inputs[0]);t.links.new(s0,b.inputs[1]);t.links.new(b.outputs[0],e.inputs[1]);return m
def FM(m):
    me=bpy.data.meshes.get('flm')
    if not me:
        bm=bmesh.new();bmesh.ops.create_cone(bm,segments=16,radius1=1,radius2=.05,depth=2);bmesh.ops.rotate(bm,verts=bm.verts,matrix=Matrix.Rotation(-PI/2,3,'X'));bmesh.ops.translate(bm,verts=bm.verts,vec=(0,1,0));me=bpy.data.meshes.new('flm');bm.to_mesh(me);bm.free();me.shade_smooth();me.materials.append(m)
    return me
@shot('i03','i2-.3')
def i03(T):
    starworld();E,o,c=earth(30,(-14,34,-26),(1,-.7,.3),rot=.4,lights=1);p=ship('c',1.7);s=inst(p,(0,0,0),(0,0,-1.2));f=flame(s,1.7,'#ffb070',.04);mv=dolly((-2.6,-4.2,1.0),(-2.0,-4.3,.8),(.2,0,.1),lens=36)
    def up(t,T):s.location=(-.3+t*.10,-t*.03,0);alpha(f,.7+.2*noise.noise(V((t*8,0,0))));mv(t/T,t)
    return up
@shot('i04','i2+3.6')
def i04(T):
    starworld(1.4);p=ship('c',1.7);s=inst(p,(0,0,0),(0,0,PI));f=flame(s,1.7,'#ffb070',.04);k=sphere(.55,em('far','#fff4d8',60),(100,160,-20),24);sun((.5,1,-.7),5,'#dfe8ff');sun((-1,-.3,-.2),3,'#ffd9a8');mv=dolly((-1.3,-3.0,1.2),(-2.0,-4.8,1.7),(.25,1.2,-.12),lens=34)
    def up(t,T):s.location=(0,t*.06,0);alpha(f,.7);mv(t/T,t)
    return up
def enginehall(k=1):
    shed(8,14,7,.5);e=glb('a996292b',3.0);area((-2.6,-2.4,3.4),(0,0,1.4),1.2,170,'#ffe0b8');area((2.8,2.0,3.2),(0,0,1.4),1.2,240,'#8fb8ff');l=point((0,-.3,1.6),0,'#4fffc0',.2);return e,l
@shot('i05','i3-.3')
def i05(T):
    e,l=enginehall();d=dusty(90,(3,3,2.6),(0,-.4,1.5),r=.004,col='#8fffd8',es=8);mv=dolly((1.4,-3.8,.9),(.7,-3.3,1.1),(0,0,1.55),lens=30)
    def up(t,T):l.data.energy=260*ss(.1,1.0,t)*(.8+.2*math.sin(t*11));d(t);mv(t/T,t)
    return up
@shot('i06','i4-.4')
def i06(T):
    e,l=enginehall();P=[]
    for i,(n,x,y,r) in enumerate((('wanjiru',-1.05,-1.5,.5),('worker3',1.15,-1.25,-.7),('worker2',-1.95,-.6,1.0))):H=who(n);H.stand();H.rig.location=(x,y,0);H.rig.rotation_euler=(0,0,r);P.append(Act(H,i))
    h=em('holo','#6fe0ff',2.2);g=np.random.default_rng(4);R=[tube([(C(a)*r,0,S(a)*r) for a in np.linspace(0,2*PI,49)],.006,5,'#fff',h) for r in(.16,.27,.36)];[setattr(o,'location',(.05,-1.9,1.36)) for o in R];area((.05,-2.0,1.0),(-.3,-1.3,1.6),.3,14,'#7fd8ff');area((0,-4.5,2.6),(0,-1.4,1.4),1,120,'#fff0dc');mv=dolly((-1.3,-4.6,1.5),(.9,-4.4,1.5),(0,-1.3,1.38),lens=34)
    def up(t,T):
        [setattr(o,'rotation_euler',(t*(.6+.3*i),t*(.9-.5*i),i)) for i,o in enumerate(R)];P[0](t,talk=float(t<T*.55),yaw=.35,pitch=.12,mouthSmile=.3);P[1](t,yaw=-.2,pitch=.1,mouthSmile=.35*ss(2,3,t));P[2](t,yaw=.1,pitch=.1);l.data.energy=130*(.8+.2*math.sin(t*7));mv(t/T,t)
    return up
def armada(n,seed,c,spread,L=(1.0,2.2),keys='h'):
    P={k:ship(k,1) for k in keys};g=np.random.default_rng(seed);O=[]
    for i in range(n):k=keys[i%len(keys)];s=float(g.uniform(*L));o=inst(P[k],tuple(V(c)+V(g.uniform(-1,1,3)*spread)),0,s);O.append((o,flame(o,1),g.random(4)))
    return O
@shot('i07','i5-1.9')
def i07(T):
    starworld();E,o,c=earth(30,(-5,22,-33.5),(-.8,-.6,.4),rot=2.4,lights=1);O=armada(15,3,(0,8,2.2),(9,8,2.6));mv=dolly((4.2,-5.4,1.6),(2.8,-6.2,2.0),(-.4,6,2.2),lens=28)
    for a,f,q in O:a.rotation_euler=(0,0,PI)
    def up(t,T):
        for a,f,q in O:a.delta_location=(0,t*.25,0);alpha(f,.15+.85*ss(.6+q[0],1.8+q[0],t))
        mv(t/T,t)
    return up
@shot('i08','i5+1.3',fps=8)
def i08(T):
    starworld();E,o,c=earth(30,(-5,22,-33.5),(-.8,-.6,.4),rot=2.4,lights=1);O=armada(15,3,(0,8,2.2),(9,8,2.6));mv=dolly((2.8,-6.2,2.0),(2.6,-6.5,2.0),(-.4,6,2.2),lens=28);R=[ray(f'j{i}','#a8dcff',30) for i in range(1)];M_=live('jump','#a8dcff',34);J=[]
    for i,(a,f,q) in enumerate(O):a.rotation_euler=(0,0,PI);k=link(bpy.data.objects.new('jr',FM(M_).copy()));k.data.materials[0]=M_;J.append((k,a.location.copy(),.35+i*.085+q[0]*.08))
    l=area((0,2,3),(0,-2,2),6,0,'#a8dcff')
    def up(t,T):
        K=0
        for (a,f,q),(k,p,t0) in zip(O,J):
            u=t-t0;s=a.get('L0') or a.scale[0];a['L0']=s;z=max(0,u);a.scale=(s,s*(1+30*z*z) if u<.22 else s,s);a.location=p+V((0,.8+400*z**3 if u>0 else t*.25+.8,0));a.hide_render=bool(u>.35);alpha(f,1);g_=max(0,1-abs(u-.18)/.4);K+=g_;k.location=p+V((0,1,0));k.scale=(.05+.05*g_,60,.05+.05*g_);k.hide_render=bool(u<0 or g_<=0);alpha(k,g_)
        l.data.energy=900*min(3,K);R[0]((0,0,-900),(0,1,-900),.1,0);mv(t/T,t)
    return up
def tunnel(n=220,seed=2):
    m=live('strk','#a8d4ff',22);m2=live('strk2','#ffd0a0',22);g=np.random.default_rng(seed);bm=bmesh.new();bmesh.ops.create_cone(bm,segments=5,radius1=1,radius2=1,depth=1);bmesh.ops.rotate(bm,verts=bm.verts,matrix=Matrix.Rotation(PI/2,3,'X'));O=[]
    for q in(m,m2):me=bpy.data.meshes.new('st');bm.to_mesh(me);me.materials.append(q);O.append(me)
    L=[(link(bpy.data.objects.new('st',O[int(g.random()<.15)])),g.random(4)) for _ in range(n)]
    def up(t,sp=60):
        for o,q in L:r=2.2+11*q[0]**.7;a=q[1]*2*PI;y=120-((q[2]*140+t*sp*(1+q[3]))%140);o.location=(r*C(a),y,r*S(a));o.scale=(.012+.03*q[3],4+9*q[3],.012+.03*q[3]);alpha(o,min(1,(120-y)/30))
    return up
@shot('i09','i5+3.6',fps=12)
def i09(T):
    starworld(.1);W=tunnel();p=ship('h',1.6);O=[inst(p,(x,y,z),(0,0,PI)) for x,y,z in((0,0,0),(-2.4,3.2,.6),(2.8,4.4,-.4),(-.6,7,1.3))];F=[flame(o,1) for o in O];area((0,14,2),(0,0,0),5,900,'#a8d4ff');area((-4,-6,4),(0,0,0),3,220,'#ffe0c0');mv=dolly((-1.6,-4.4,1.3),(1.4,-4.6,1.0),(0,6,.2),lens=28)
    def up(t,T):
        W(t)
        for i,o in enumerate(O):o.delta_location=(.10*math.sin(t*1.3+i),0,.07*math.sin(t*1.7+i*2));o.rotation_euler=(0,.10*math.sin(t*1.1+i*2),PI)
        mv(t/T,t)
    return up
@shot('i09b','i5+7.4',fps=12)
def i09b(T):
    "what we built from their ship, used on them"
    starworld(1.2,'#2a1420',.8);sun((.8,.9,-.5),4.5,'#ffe8d0');area((-6,-9,5),(0,0,1),5,900,'#a8d4ff');q=ship('h',1);H=[inst(q,l,0,k) for l,k in(((-2.5,-1.8,1.3),4.2),((4.4,1.2,2.9),3.8),((-7.6,3.4,4.4),3.8),((1.6,4.2,-.9),3.6))];p=SHIP(3);D=[inst(p,l,0,k) for l,k in(((1.2,26,5.0),2.8),((10.5,33,8.5),2.8),((-10,33,9.0),2.8),((14,38,.4),2.6))];[face(o,H[0].location) for o in D];[face(o,D[i].location) for i,o in enumerate(H)];F=[flame(o,1,w=.05) for o in H];B=Booms(14);R=[[ray(f'h{i}{j}','#8fd0ff',40) for j in range(4)] for i in range(4)];X=[V(o.location) for o in H];Z=Lasers(D[1:],lambda i,g:X[i+1]+V((.9,0,1.6)),3,.05,beat=1.3);t0=(.7,1.25,1.7,2.1)
    for d,u in zip(D,t0):B.fire(u+.06,d.location,2.0,1.2);B.fire(u+.45,V(d.location)+V((.6,-.8,.4)),3.4,1.6);B.fire(u+.7,d.location,6.4,2.4)
    mv=dolly((-3.2,-11.5,3.3),(-1.4,-10.4,2.7),(.6,10,2.4),lens=28)
    def up(t,T):
        B(t);Z(t);w=1-ss(0,.45,t)
        for i,(o,d,x) in enumerate(zip(H,D,X)):
            o.location=x+V((0,-26*w**2+.35*t,0));u=t-t0[i];k=0 if u<0 else (1-ss(.35,.8,u));M_=Matrix.LocRotScale(o.location,o.rotation_quaternion,o.scale);volley(R[i],[M_@V((.24*a,-.30,.24*b)) for a in(-1,1) for b in(-1,1)],d.location,.05*k+.005,k);d.hide_render=u>1.05
        mv(t/T,t)
    return up
@shot('i10','i5+10.9')
def i10(T):
    starworld(1.2,'#3a2a5a',1.0);P=(5,46,-3);sphere(15,planetm('gg2',['#3a2a4a','#a86a5a','#e8c090','#8a5a6a','#f0dcc0'],sc=1.0,turb=1.0,stretch=8),P);atmo(15.3,'#ffc090',P,es=1.1,sd=(-1,-.7,.3));v=[];f=[];m,t_,b=shader('ring');tc=nd(t_,'ShaderNodeTexCoord');ln=nd(t_,'ShaderNodeVectorMath',operation='LENGTH');t_.links.new(tc.outputs['Object'],ln.inputs[0]);n=nd(t_,'ShaderNodeTexNoise');n.noise_dimensions='1D';n.inputs['Scale'].default_value=1.6;n.inputs['Detail'].default_value=8;t_.links.new(ln.outputs['Value'],n.inputs['W']);r=nd(t_,'ShaderNodeMapRange');r.inputs[1].default_value=.42;r.inputs[2].default_value=.62;t_.links.new(n.outputs[0],r.inputs[0]);t_.links.new(r.outputs[0],b.inputs['Alpha']);b.inputs['Base Color'].default_value=(*hx('#d8b898'),1)
    for i in range(160):a=i/160*2*PI;v+=[(19*C(a),19*S(a),0),(33*C(a),33*S(a),0)];j=(i+1)%160;f.append((2*i,2*i+1,2*j+1,2*j))
    R=obj('rings',v,f,m,None,0);R.location=P;R.rotation_euler=(.34,.24,0);sun((1,.7,-.3),4.4,'#fff0dc');O=armada(9,6,(0,4,.6),(7,5,2.0),(1.2,2.4))
    for a,g,q in O:a.rotation_euler=(0,0,PI);alpha(g,.8)
    mv=dolly((-3.4,-7.6,1.4),(-2.0,-7.0,1.1),(1.0,10,.4),lens=30)
    def up(t,T):
        for a,g,q in O:a.delta_location=(0,t*(.5+.3*q[1])-3.0*(1-ss(0,.7,t))*0,0)
        R.rotation_euler.z=t*.01;mv(t/T,t)
    return up
@shot('i11','i6-.3')
def i11(T):
    starworld(1.4,'#6a2a4a',1.6);O=armada(5,8,(0,3,.2),(4,3,1.2),(1.4,2.4));R=rocks(130,V((16,14,5)),(.1,1.2),4,tint='#6a5a58');[setattr(r[0],'location',r[0].location+V((0,22,-2))) for r in R];sun((.8,.8,-.5),5,'#ffd0b0');sphere(3,em('st','#ffe8c0',26),(-52,130,22),32)
    for a,g,q in O:a.rotation_euler=(0,0,PI+.3);alpha(g,.8)
    mv=dolly((2.6,-5.6,.9),(1.4,-5.8,1.2),(-.8,8,.8),lens=30)
    def up(t,T):
        for a,g,q in O:a.delta_location=(-t*.12,t*.4,0)
        for r,v in R:r.rotation_euler.x+=0
        mv(t/T,t)
    return up
@shot('i12','i6+2.4',fps=6)
def i12(T):
    "an ocean standing on its side"
    marssky((-.6,.45),low='#f0d8c0',top='#6a90b8',st=.9,energy=4);bpy.ops.mesh.primitive_plane_add(size=1);o=bpy.context.object;d=o.modifiers.new('o','OCEAN');d.geometry_mode='GENERATE';d.resolution=13;d.spatial_size=60;d.repeat_x=4;d.repeat_y=4;d.wave_scale=1.5;d.choppiness=1.25;d.wind_velocity=17;d.use_foam=False;d.random_seed=4;m,t_,b=shader('sea');b.inputs['Base Color'].default_value=(*hx('#0a3a48'),1);b.inputs['Roughness'].default_value=.12;b.inputs['IOR'].default_value=1.33;b.inputs['Emission Color'].default_value=(*hx('#0a5a64'),1);b.inputs['Emission Strength'].default_value=.10;o.data.materials.append(m);R=link(bpy.data.objects.new('w',None));o.parent=R;o.location=(-120,-120,0);R.location=(22,60,0);R.rotation_euler=(0,-PI/2*.97,0);G=np.random.default_rng(3);Wt=mat('foam','#f4f8fa',rough=.9);p=ship('h',5);A=[(inst(p,(x,y,z),(0,0,PI-.05),s),y) for x,y,z,s in((6,14,2,1),(1,30,11,1.1),(8,46,-6,1.1))];[alpha(flame(a,5),.8) for a,_ in A];mv=dolly((-9,-8,-3),(-6.5,-6.5,1),(12,34,5),lens=22)
    def up(t,T):
        d.time=t*.7+3
        for a,y in A:a.location.y=y+t*2.2
        mv(t/T,t)
    return up
def towers(n,R0,seed=1,inward=True):
    "a city grown on the inside of a shell"
    W=pbr('twr','#3a3436',.5,.6,.6);g=np.random.default_rng(seed);t=W.node_tree;b=[q for q in t.nodes if q.type=='BSDF_PRINCIPLED'][0];tc=nd(t,'ShaderNodeTexCoord');br=nd(t,'ShaderNodeTexBrick');br.inputs['Scale'].default_value=1;br.inputs['Mortar Size'].default_value=.12;br.inputs['Color1'].default_value=(1,.62,.28,1);br.inputs['Color2'].default_value=(.02,.02,.03,1);br.inputs['Mortar'].default_value=(0,0,0,1);br.inputs['Brick Width'].default_value=.10;br.inputs['Row Height'].default_value=.07;mp=nd(t,'ShaderNodeMapping');mp.inputs['Rotation'].default_value=(PI/2,0,.4);t.links.new(tc.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],br.inputs['Vector']);t.links.new(br.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=5;K=[]
    for i in range(6):
        P=[];z=0;w=.5
        for k in range(int(g.integers(3,6))):h=float(g.uniform(.3,1.1));P.append(box(w,w*float(g.uniform(.7,1.2)),h,'#333',(0,0,z+h/2),m=W,bev=0));z+=h;w*=float(g.uniform(.6,.88))
        P.append(cyl((0,0,z),(0,0,z+.8),.02,.005,6,'#333',W));o=join(P,'tw');K.append(park(o))
    O=[]
    for i in range(n):
        d=V(g.normal(0,1,3)).normalized();d.y=abs(d.y)*.9 if inward else d.y;d.normalize();o=inst(K[i%6],tuple(d*R0),tuple((-d).to_track_quat('Z','Y').to_euler()),float(g.uniform(.5,1.5)));O.append(o)
    return O
@shot('i13','i6+5.0')
def i13(T):
    "a city inside a dead star"
    starworld(1,'#2a1c30',.6);m=pm('crust','rock_face',.14,'#5a4a48',.55,.3) if os.path.exists(PH+'rock_face') else pm('crust','red_laterite_soil_stones',.12,'#4a3c3a',.5,.2,bump=.4);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=7,radius=10);o=bpy.context.object;bm=bmesh.new();bm.from_mesh(o.data)
    for v in bm.verts:v.co*=1+.10*(noise.ridged_multi_fractal(v.co*.22,1,2.1,6,1,2)-1)
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.normalized().dot(V((-.25,-1,.18)).normalized())>.60+.16*noise.noise(v.co*.35)+.07*noise.noise(v.co*1.3)],context='VERTS');bm.to_mesh(o.data);bm.free();s=o.modifiers.new('s','SOLIDIFY');s.thickness=.9;s.offset=-1;o.data.materials.append(m);towers(420,9.0);c=sphere(.9,em('core','#ffb860',30),(0,2.0,0),32);point((0,2,0),9000,'#ffa850',.9);sun((.7,.9,-.35),5,'#9fb8e8');p=ship('h',.9);A=[inst(p,(-4+i*1.5,-13-i*1.2,1.4+.5*i),(0,0,PI-.35)) for i in range(4)];[alpha(flame(a,.9),.9) for a in A];mv=dolly((-6,-25,3.6),(-3.6,-19.5,2.6),(.3,0,.2),lens=30)
    def up(t,T):
        for i,a in enumerate(A):a.delta_location=(.30*t,.85*t,-.10*t)
        mv(t/T,t)
    return up
@shot('i14','i6+9.4')
def i14(T):
    starworld(.4);towers(520,9.0,2,False);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6,radius=9.2);o=bpy.context.object;o.data.materials.append(pm('crust','red_laterite_soil_stones',.12,'#4a3c3a',.5,.2,bump=.4));sphere(.9,em('core','#ffb860',30),(0,2,0),32);point((0,2,0),7000,'#ffa850',.9);p=ship('h',.42);A=[inst(p,(-1.2+.8*i,-4.6+.5*i,-1.4+.25*i),(0,0,PI-.2)) for i in range(3)];[alpha(flame(a,.42),.9) for a in A];mv=dolly((-2.4,-7.0,-1.6),(-1.2,-6.2,-.9),(.8,2.4,.3),lens=22)
    def up(t,T):
        for i,a in enumerate(A):a.delta_location=(.12*t,.42*t,.10*t)
        mv(t/T,t)
    return up
def being(k,h=None,loc=(0,0,0),rot=0,seed=0,amp=1.3,tw=.35,wide=3.6):
    o=proto(k,h or SZ.get(k,2.1),frame=12);o=capw(o,wide);o.location=loc;o.rotation_euler=(0,0,rot);return Alive(o,seed,amp,twist=tw)
def bazaar():
    starworld(.3);e=glb('26ea6b3b',3.4);regrade(e,val=.8);d=dusty(80,(5,5,2.4),(0,0,1.4),r=.004);area((-2.2,-2.6,2.6),(0,0,1.3),.8,110,'#ffd0a0');area((2.2,1.6,2.6),(0,0,1.3),.8,150,'#8fd0ff');return d
@shot('i15','i7-.4')
def i15(T):
    d=bazaar();a=being('573d195d',2.0,(.62,.35,0),-.75,2);b=being('464baec8',1.4,(1.35,1.3,0),-.4,5);H=who('worker2');H.stand();H.rig.location=(-.62,0,0);H.rig.rotation_euler=(0,0,1.15);A=Act(H,2,dict(mouthSmile=.35));g=glb('b3fe00d6',.22,loc=(-.12,-.02,1.08));[H.hand(q,(s*.09,-.40,1.14),dirn=(0,-1,.2)) for q,s in(('l',1),('r',-1))];area((-.3,-1.6,2.2),(-.5,0,1.5),.5,34,'#fff0dc');mv=dolly((-.35,-2.9,1.45),(.15,-2.6,1.45),(.05,.2,1.36),lens=32)
    def up(t,T):d(t);a(t,nod=.35*ss(.6,1.6,t));b(t);A(t,talk=float(t>1.6),yaw=.15,pitch=-.05);mv(t/T,t)
    return up
@shot('i16','i7+2.6')
def i16(T):
    d=bazaar();a=being('d68b2ed1',2.1,(.42,.75,0),-.5,4);H=who('worker3');H.stand();H.rig.location=(-.5,-.1,0);H.rig.rotation_euler=(0,0,1.0);A=Act(H,2);[H.hand(q,(s*.13,-.34,1.16),dirn=(-s*.3,-1,.2)) for q,s in(('l',1),('r',-1))];h=em('holo','#8fe0ff',3);s=box(.34,.22,.012,'#111',(-.21,-.28,1.20),m=mat('slab','#0a1018',rough=.1,coat=1),bev=.004);s.rotation_euler=(.35,0,1.0);W=[]
    for i in range(6):o=box(.26,.012,.004,'#fff',(0,0,0),m=h,bev=0);o.parent=s;o.location=(0,.075-.028*i,.010);W.append(o)
    area((-.2,-1.4,2.1),(-.4,0,1.5),.5,34,'#fff0dc');mv=dolly((.55,-2.7,1.6),(.2,-2.4,1.6),(-.05,.05,1.42),lens=32)
    def up(t,T):
        d(t);a(t);A(t,pitch=.32-.35*ss(2.2,3,t)+.0,yaw=-.05)
        for i,o in enumerate(W):k=max(.02,min(1,(t-.35*i)/.4));o.scale=(k,1,1);o.location.x=-.13*(1-k)
        mv(t/T,t)
    return up
GUN=['9b2cecf1','8bf111f3','9166a5e2','b00986dc']
def gun(i,L=1.0):
    "a rifle lying along Y, muzzle to -Y"
    p=proto(GUN[i],1);P=points([p]);d=P.max(0)-P.min(0);c=(P.max(0)+P.min(0))/2;p.data.transform(Matrix.Scale(L/max(d),4)@Matrix.Rotation(-PI/2 if d[0]>d[1] else 0,4,'Z')@Matrix.Translation(-V(c)));return park(p)
@shot('i17','i7a-.3')
def i17(T):
    shed(9,14,7,.18);K=pbr('rack','#1c1f24',.4,.8,.6);G=[gun(i,1.15) for i in range(4)]
    for r in range(3):
        y=r*2.6;[box(9,.06,.05,'#222',(0,y,z),m=K,bev=0) for z in(.55,1.15,1.75)]
        for i in range(9):
            for j,z in enumerate((.72,1.32,1.92)):o=inst(G[(i+j)%4],(-4+i*1.0,y-.10,z),(0,0,PI/2),.78)
    S=box(.05,.05,.05,'#fff',(0,0,-90));l=area((-7,.4,2.6),(0,.8,1.2),.8,420,'#8fc8ff');area((4,-3,3),(0,1,1.2),1,60,'#ff8a50');mv=dolly((-2.6,-1.9,1.3),(-.2,-2.1,1.4),(-.4,2,1.25),(1.2,2,1.25),lens=30)
    def up(t,T):l.location.x=-7+9*ease(t/T);look(l,(l.location.x*.6,1.6,1.1));mv(t/T,t)
    return up
@shot('i18','i7a+3.5')
def i18(T):
    shed(10,14,8,.12);X=[exo() for _ in range(1)];p=park(X[0]);O=[inst(p,(-4.4+1.1*i,2.2+1.5*j,0)) for j in range(4) for i in range(9)];V_=em('eye','#8fe0ff',14);E=[box(.13,.02,.018,'#fff',(-4.4+1.1*i,2.2-.17,1.80),m=live(f'ey{i}','#8fe0ff',16),bev=0) for i in range(9)];R=who('reyes');R.stand();R.rig.location=(-.55,-.6,0);R.rig.rotation_euler=(0,0,PI);A=Act(R,1);area((0,9,6),(0,2,1),4,900,'#6f9cff');area((-5,-2,4),(0,2,1),1.2,70,'#ffb880');mv=dolly((.4,-4.0,1.5),(.2,-3.3,1.5),(0,2.4,1.35),lens=30)
    def up(t,T):[alpha(e,ss(1.0+.16*abs(i-4),1.2+.16*abs(i-4),t)) for i,e in enumerate(E)];A(t);mv(t/T,t)
    return up
@shot('i19','i8-.3')
def i19(T):
    starworld(1.2,'#3a2a5a',1);O=armada(22,12,(0,10,1.5),(11,9,3.4),(1.1,2.2));sun((.8,.6,-.4),4.4,'#ffe8d0');mv=dolly((-2,-8,2.4),(-.8,-8.4,2.2),(0,8,1.6),lens=28)
    def up(t,T):
        for a,f,q in O:k=ease((t-.5-.5*q[0])/1.8);a.rotation_euler=(0,.55*math.sin(PI*k),PI*(1-k)*1.0+.25);d=(-S(a.rotation_euler.z)*0,1-2*k,0);a.delta_location=(0,t*.5*(1-k)-max(0,t-1.6)*1.4*k,0);alpha(f,.5+.5*k)
        mv(t/T,t)
    return up
@shot('i20','i8+3.5')
def i20(T):
    starworld(1.2);E,o,c=earth(10,(0,0,0),(.55,.95,.1),rot=.9,lights=2.0);mv=dolly((-3,-23,2.0),(-3.6,-27,2.4),(.6,0,.2),lens=40)
    def up(t,T):o.rotation_euler.z=.9+t*.01;c.rotation_euler.z=.9+t*.014;mv(t/T,t)
    return up
# ---- the Galactic Federation
def crowdrow(ids,back=True,hue=('#cfe0ff','#ffc890'),seed=1,sp=1.55,h=1):
    "a close row of people from different worlds, the hall behind them"
    starworld(.5);H=hall(5);A=[]
    n=len(ids);r=H['R0']+1.3;z=H['dz']
    for i,k in enumerate(ids):a=PI/2+(i-(n-1)/2)*-sp/r;A.append(being(k,SZ.get(k,2.1)*h,(r*C(a),r*S(a),z),a-PI/2,seed+i,wide=2.1))
    B=audience(H,[k for k in FL if k not in ids][:7],34,seed+4,(1,5)) if back else None;area((-3.2,r-5,z+3.4),(0,r,z+1.2),1.2,300,hue[0]);area((3.8,r-3.4,z+2.2),(0,r,z+1.2),1,190,hue[1]);area((0,r+2.6,z+4.2),(0,r,z+1.4),1.4,260,'#9fc4ff');return A,B,r,z
def rowshot(ids,a=(-1.0,-4.1,1.5),b=(-.3,-3.5,1.5),at=(0,0,1.25),lens=34,laugh=0,seed=1,looks=None,still=0,h=1,sp=1.75):
    A,B,r,z=crowdrow(ids,seed=seed,h=h,sp=sp);o=V((0,r,z));mv=dolly(tuple(o+V(a)),tuple(o+V(b)),tuple(o+V(at)),lens=lens,focus=tuple(o+V((at[0],-.2,at[2]))),f=4);L0=[q.o.location.z for q in A]
    def up(t,T):
        for i,q in enumerate(A):
            if laugh:w=max(0,math.sin(t*9.5+i*1.7));q(t,look=.25*math.sin(t*1.9+i),nod=-.35+.30*w);q.o.location.z=L0[i]+.05*w;q.o.rotation_euler.x=.07*math.sin(t*4.7+i*2)
            else:q(t*(.25 if still else 1),look=(looks[i] if looks else 0)*ss(.4,1.3,t) if looks or still else None)
        B(t,cheer=2.2*laugh);mv(t/T,t)
    return up
@shot('j01','j1-.3')
def j01(T):return rowshot(['573d195d','a812fc8b','1154b39b'],looks=(.5,0,-.5))
def station():
    "the Federation's house: rings around a spindle, lights in every window"
    S_=pm('sts','metal_plate_02',.22,'#b8bcc8',1.2,.25,rough=.45,metal=.1);G=pbr('stg','#8a6430',.3,1,.4,'#ffd890',scale=2);L=em('stl','#ffd8a0',7);B_=em('stb','#8fd0ff',7);R=link(bpy.data.objects.new('st',None));N=[]
    for r,z,w in((9,0,1.1),(6.2,3.2,.7),(6.2,-3.2,.7),(3.6,5.8,.45)):
        P=[(r+w*x,z+w*y*.55) for x,y in((-1,-.6),(-.5,-1),(.6,-1),(1,-.35),(1,.35),(.6,1),(-.5,1),(-1,.6))];seg=160;v=[(p*C(a),p*S(a),h) for a in np.linspace(0,2*PI,seg,endpoint=False) for p,h in P];k=len(P);N.append(obj('ring',v,[(i*k+j,((i+1)%seg)*k+j,((i+1)%seg)*k+(j+1)%k,i*k+(j+1)%k) for i in range(seg) for j in range(k)],S_,None,0));g=np.random.default_rng(int(r*9));V_=[];F=[]
        for i in range(int(r*70)):
            a=g.random()*2*PI;h=z+g.choice([-.22,-.08,.08,.22])*w;q=(r+w*1.004);d=.02+.05*g.random();n0=len(V_);V_+=[(q*C(a+s*d/r),q*S(a+s*d/r),h+u*.022*w) for s,u in((-1,-1),(1,-1),(1,1),(-1,1))];F.append((n0,n0+1,n0+2,n0+3))
        N.append(obj('win',V_,F,L if r!=6.2 else B_,None,0));N+=[beam((1.0*C(a),1.0*S(a),z*.7),((r-w)*C(a),(r-w)*S(a),z),.22,.34,'#889',S_,.02) for a in np.linspace(0,2*PI,8,endpoint=False)]
    N.append(cyl((0,0,-8.5),(0,0,9.5),1.1,.35,24,'#889',S_));N.append(cyl((0,0,9.5),(0,0,14),.10,.02,8,'#889',G));N.append(sphere(1.7,G,(0,0,0),48));N+=[tube([(q*C(a),q*S(a),h) for a in np.linspace(0,2*PI,97)],.07,6,'#a80',G) for q,h in((1.35,4.4),(1.35,-4.4),(10.12,0))]
    for o in N:o.parent=R
    return R
@shot('j02','j2-.4')
def j02(T):
    starworld(1.3,'#4a2a5a',1.6);R=station();R.rotation_euler=(.10,.12,0);P=(-34,70,-22);sphere(26,planetm('fw',['#1a3a4a','#2a6a7a','#c8d8d0','#1c4a5a','#e8e0d0'],sc=1.6,turb=.9,stretch=1.6),P);atmo(26.5,'#7fd0e8',P,es=1.6,sd=(1,-.5,.5));sun((-1,.6,-.45),4.6,'#fff0dc');sun((.5,1,-.5),1.3,'#8fb0ff');g=np.random.default_rng(3);K=['e4deac74']*0+['a'];p=ship('h',.5);q=ship('b',.7);O=[(inst(p if i%2 else q,(0,0,0),0,float(g.uniform(.6,1.4))),g.random(5)) for i in range(34)];mv=dolly((-7,-25,4.6),(-3.6,-21,3.4),(0,0,.6),lens=30)
    def up(t,T):
        R.rotation_euler.z=t*.035
        for o,k in O:a=k[0]*2*PI+t*(.05+.05*k[1])*(1 if k[2]>.5 else -1);r=11.5+7*k[1];o.location=(r*C(a),r*S(a),-4+9*k[3]);o.rotation_euler=(0,0,a+(PI if k[2]>.5 else 0))
        mv(t/T,t)
    return up
@shot('j03','j2+3.0')
def j03(T):
    starworld(.6);H=hall(5);A=audience(H,FL,120,3);d=dusty(120,(22,22,9),(0,0,6),r=.014);mv=dolly((-3.5,-21,9.4),(-1.5,-17.5,8.2),(0,5,3.2),lens=22)
    def up(t,T):A(t,.5);d(t);mv(t/T,t)
    return up
@shot('j04','j2+6.0')
def j04(T):return rowshot(['2d3f1308','464baec8','550ad9f5'],(1.0,-4.0,1.4),(.3,-3.4,1.5),seed=7)
@shot('j05','j2+8.4')
def j05(T):return rowshot(['7076e13f','35731363','bf6525e0'],(-1.2,-4.2,1.6),(-.7,-3.6,1.6),(0,0,1.4),seed=11)
@shot('j06','j2+10.8')
def j06(T):return rowshot(['9e04c192','40280435','e951d392'],(.9,-4.0,1.5),(.2,-3.4,1.5),(0,0,1.3),seed=14,looks=(.7,-.4,-.7))
@shot('j07','j3-.4')
def j07(T):
    starworld();E,o,c=earth(30,(3,30,-26),(-.9,-.6,.35),rot=4.2,lights=1);s=proto('f45af655',1) if os.path.exists(AS+'/glb/f45af655') else ship('b',1);P=points([s]);D_=max(P.max(0)-P.min(0));s.data.transform(Matrix.Scale(3.2/D_,4));s.location=(0,0,0);s.rotation_euler=(0,0,PI+.3);s.hide_render=False;sp=point((0,0,2),30,'#ffd8a0',.3);mv=dolly((-2.6,-7.0,2.0),(-1.6,-6.4,1.5),(.4,2,.2),lens=32)
    def up(t,T):s.location=(-.8+t*.16,-1.5+t*.55,.7-t*.10);mv(t/T,t)
    return up
def tearoom():
    P=meeting([],0,1.1);return P
@shot('j08','j3+3.0')
def j08(T):
    council(1.25);m=being('3edb23ec',2.0,(0,3.0,0),0,3,.8);D=who('dolores');D.stand();D.rig.location=(-.35,-4.0,0);D.rig.rotation_euler=(0,0,PI-.2);A=Act(D,4);s=box(.30,.21,.010,'#e8d8a8',(0,2.2,.80),m=pbr('inv','#c8a050',.3,.9,.3,scale=6),bev=.003);area((0,1.4,2.4),(0,3,1.2),.7,60,'#fff0dc');mv=dolly((.6,-6.1,1.75),(.35,-5.6,1.66),(0,1,1.15),lens=30,focus=(0,2.6,1.2),f=4)
    def up(t,T):m(t,nod=.3*ss(.8,2,t));A(t);u=ease((t-.8)/1.6);s.location.y=2.2-1.5*u;mv(t/T,t)
    return up
@shot('j09','j3a+2.4')
def j09(T):
    council(1.25);m=being('3edb23ec',1.9,(0,3.55,-.05),0,3,.7);c=glb('bfa9fecd',.085,loc=(-.02,2.35,.782));st=[link(bpy.data.objects.new('s',sphere(1,mat('steam','#ffffff',alpha=.05,rough=1),(0,0,-9000),16).data)) for _ in range(7)];D=who('dolores');D.stand();D.rig.location=(-1.25,2.05,0);D.rig.rotation_euler=(0,0,1.45);A=Act(D,4,dict(mouthSmile=.55,eyeSquint=.2));area((.6,.9,2.2),(-.5,3,1.1),.6,60,'#fff0dc');mv=dolly((.85,.75,1.30),(.55,1.0,1.18),(-.18,2.9,1.12),lens=30,focus=(-.02,2.35,.9),f=5)
    def up(t,T):
        m(t,nod=.55*ss(1.0,2.4,t));A(t,yaw=-.1,pitch=.15)
        for i,o in enumerate(st):u=(t*.45+i/7)%1;o.location=(-.02+.02*math.sin(u*7+i),2.35,.87+.22*u);o.scale=(.014+.03*u,)*3
        mv(t/T,t)
    return up
R_=lambda H:H['R0']+H['n']*H['dr']
def gates(H):
    "two great doors at the mouth of the hall. set(0 shut .. 1 open)"
    S_=pm('gst','metal_plate_02',.14,'#7a8294',.6,.25,rough=.3,metal=.75);G=pbr('ggd','#8a6430',.3,1,.4,'#ffd890',scale=2);y=-(H['R0']+3*H['dr']);w=(H['R0']+3*H['dr'])*S(.36);h=10.5;D=[]
    for s in(-1,1):
        r=link(bpy.data.objects.new('g',None));P=[box(w,.8,h,'#667',(s*w/2,0,h/2),m=S_,bev=.05)]+[box(w-.5,.10,.16,'#a80',(s*w/2,.44,z),m=G,bev=.01) for z in(1.2,3.6,6.0,8.4)]+[box(.22,.14,h,'#a80',(s*.14,.44,h/2),m=G,bev=.01)]+[box(.7,.10,h-1,'#889',(s*w*k,.42,h/2),m=S_,bev=.02) for k in(.36,.72)]
        for o in P:o.parent=r
        r.location=(0,y,0);D.append((r,s))
    box(2*w+3,1.4,1.6,'#667',(0,y,h+.7),m=S_,bev=.05);L=area((0,y-9,5),(0,y+8,1),7,0,'#dfeaff');bk=box(40,.2,24,'#fff',(0,y-26,10),m=live('dawn','#cfe0ff',3.2),bev=0);alpha(bk,1);box(44,60,.3,'#556',(0,-8.6-30,-.152),m=bpy.data.materials['hfloor'],bev=0);area((0,y+7,8.5),(0,y-1,1),4,2600,'#ffe8d0')
    def set(k,t=0):
        for r,s in D:r.location.x=s*w*.93*k
        L.data.energy=26000*k*(1-.55*k);alpha(bk,(1-k)**2)
    set.y=y;return set
@shot('j10','j4-.4')
def j10(T):
    starworld(.4);H=hall(4);g=gates(H);B=[being(k,None,(x,-6.4+yy,0),PI,i,.9) for i,(k,x,yy) in enumerate((('b458af2e',-1.9,0),('3edb23ec',.2,.6),('01323e4b',2.2,.1)))];area((0,-4,6),(0,-14,3),3,1500,'#dfe8ff');mv=dolly((.5,-1.2,2.0),(.2,-2.4,2.1),(0,-18,3.6),lens=26)
    def up(t,T):[b(t) for b in B];g(0);mv(t/T,t)
    return up
@shot('j11','j4+3.4',fps=6)
def j11(T):
    starworld(.4);H=hall(4);g=gates(H);d=dusty(160,(8,10,7),(0,-13,3.5),r=.012,es=5);mv=dolly((1.4,-6.6,1.0),(.6,-7.6,1.1),(0,-18,3.2),lens=26,shake=.004);X=park(exo());O=[inst(X,((i-4)*1.3+.6*(j%2),-24-j*2.0,0),PI) for j in range(5) for i in range(9)]
    def up(t,T):g(ease((t-.5)/2.4)*.55);d(t);mv(t/T,t)
    return up
class Horde:
    "ranks of soldiers in step. Three walk phases shared by everyone, rifles at the hip"
    def __init__(s,rows,cols,y0,dx=1.55,dy=1.9,seed=2,guns=True):
        s.K=[];s.G=[gun(i,1.0) for i in range(4)] if guns else [];g=np.random.default_rng(seed);P=[exo(),proto('0d0e50a1',1.9),proto('a1e6be12',1.86)]
        for k,p in enumerate(P):
            v=points([p]);q=v[(v[:,2]>.40*1.9)&(v[:,2]<.52*1.9)&(v[:,0]<-.16*1.9)];hd=q.mean(0) if len(q) else np.array([-.4,-.1,.9]);W=[]
            for f in range(3):o=inst(p);o.data=p.data.copy();o.hide_render=True;o.location=(0,0,-9000);W.append((Walk(o,stride=.42),f*2.1))
            park(p);s.K.append((W,hd))
        s.O=[]
        for r in range(rows):
            for c in range(cols):
                k=int(g.choice(3,p=(.5,.25,.25)));f=int(g.integers(3));o=inst(s.K[k][0][f][0].o,(0,0,0),PI);x=(c-(cols-1)/2)*dx+.5*dx*(r%2);h=s.K[k][1];z=None
                if s.G:z=inst(s.G[int(g.integers(4))],tuple(V(h)+V((0,-.16,.03))),(.30,0,.10));z.parent=o
                s.O.append((o,z,V((x,y0-r*dy,0)),g.random()))
    def __call__(s,t,v=1.05,w=4.6,stop=None):
        a=1 if stop is None else 1-ss(stop-.5,stop,t);d=v*(t if stop is None else min(t,stop))
        for W,_ in s.K:
            for q,f in W:q((t if stop is None else min(t,stop))*w+f,a)
        for o,z,p,r in s.O:o.location=p+V((0,d,0))
def entry(n=4,light=1):
    starworld(.5);H=hall(n);g=gates(H);area((-9,-9,9),(0,-13,1),3,3200*light,'#ffd8b0');area((9,-9,9),(0,-13,1),3,3200*light,'#a8c8ff');return H,g
@shot('j12','j5-.3',fps=8)
def j12(T):
    H,g=entry();h=Horde(8,9,g.y-1.5);d=dusty(120,(12,14,7),(0,-12,3.5),r=.012,es=4);mv=dolly((.8,-5.4,1.0),(.3,-4.4,1.5),(0,-18,2.2),lens=26,shake=.006)
    def up(t,T):g(.55+.45*ease(t/1.6));h(t,1.5,6);d(t);mv(t/T,t)
    return up
@shot('j13','j5+3.3',fps=12)
def j13(T):
    H,g=entry();g(1);h=Horde(4,6,-13);mv=dolly((-1.9,-9.0,.28),(-1.4,-8.4,.34),(.3,-13,.55),lens=30,shake=.02,focus=(0,-12.4,.5),f=5);P=dust('#8a90a0',8,lum=.16)
    def up(t,T):h(t,1.35,6);P([(V((-3+i*.85,-12.6+(t*1.35)+.5*(i%3),.02)),(t*1.1+i*.31)%1,.5) for i in range(8)]);mv(t/T,t)
    return up
@shot('j14','j5+6.3',fps=8)
def j14(T):
    H,g=entry();g(1);h=Horde(10,3,-9,dx=1.5,dy=1.5);m=dolly((3.5,-10.6,1.6),(3.3,-7.6,1.55),(-.2,-13.6,1.4),(-.2,-10.6,1.4),lens=32,focus=(1.2,-12,1.5),f=4)
    def up(t,T):h(t,1.05);m(t/T,t)
    return up
@shot('j15','j5+9.4',fps=8)
def j15(T):
    H,g=entry();g(1);h=Horde(3,9,-20,seed=6);m=glb('e45e96a4',3.6,rot=PI);q=glb('662b8d12',2.9,rot=PI);D=proto('60407db1',.7);park(D);F=[inst(D,(0,0,0),PI) for _ in range(9)];mv=dolly((-2.6,-7.6,.9),(-1.8,-6.8,1.0),(.2,-15,2.6),lens=26,shake=.008)
    def up(t,T):
        bpy.context.scene.frame_set(int(t*24)+10);y=-16+t*1.05;m.location=(-1.6,y,0);q.location=(2.4,y-1.2,0);h(t)
        for i,f in enumerate(F):f.location=((i-4)*1.5+.3*math.sin(t*1.3+i),-19+t*1.5+1.2*math.sin(i*2.2),5.2+.8*math.sin(i*1.7)+.12*math.sin(t*2.2+i))
        mv(t/T,t)
    return up
@shot('j16','j5+12.6',fps=6)
def j16(T):
    H,g=entry();g(1);h=Horde(12,8,0,dx=1.45,dy=1.7,seed=8,guns=False);A=audience(H,FL,60,5);mv=dolly((-9,4,12.5),(-6,6,11),(0,-9,.5),lens=24)
    def up(t,T):h(t,1.0);A(t,.6);mv(t/T,t)
    return up
def hero(k='exo',rot=0,loc=(0,0,0),gi=0,seed=1):
    o=exo() if k=='exo' else proto(k,1.9);o.location=loc;o.rotation_euler=(0,0,rot);v=points([o]) if 0 else None;return o
@shot('j17','j6-.3',fps=8)
def j17(T):
    H,g=entry(light=.6);g(1);h=Horde(3,5,-12.4,dx=1.5,seed=11);area((-1.8,-8.6,2.6),(0,-11.4,1.4),.6,150,'#cfe4ff');area((2.2,-13,2.8),(0,-11.4,1.5),.6,220,'#ffa860');mv=dolly((.65,-9.4,1.0),(.45,-7.6,1.55),(0,-12.4,1.0),(0,-10.6,1.5),lens=38,focus=(0,-10.9,1.4),f=4)
    def up(t,T):h(t,.75,4.0);mv(t/T,t);mv.o.data.dof.focus_distance=abs(-12.4+.75*t-mv.o.location.y)
    return up
@shot('j18','j6+2.0')
def j18(T):
    H,g=entry(light=.4);g(1);h=Horde(4,5,-11,dx=1.3,dy=1.3,seed=22);o,z,p,q=[x for x in h.O if x[2].y>-11.1 and abs(x[2].x)<.1][0];h(9,0,0,stop=1);bpy.context.view_layer.update();G=points([z]).mean(0) if z.type=='MESH' else V((.4,-10.7,.95));G=V(G);l=point(tuple(G+V((.05,.25,.12))),0,'#6fd0ff',.05);area(tuple(G+V((1.4,1.0,1.1))),tuple(G),.5,60,'#cfe4ff');area(tuple(G+V((-.6,1.6,.9))),tuple(G),.5,45,'#ffb070');mv=dolly(tuple(G+V((1.5,.35,.30))),tuple(G+V((1.05,1.15,.22))),tuple(G+V((0,0,.05))),tuple(G+V((0,.05,.10))),lens=42,focus=tuple(G),f=5)
    def up(t,T):l.data.energy=9*(.6+.4*math.sin(t*22))*ss(0,.8,t);mv(t/T,t)
    return up
@shot('j19','j6+4.9')
def j19(T):
    starworld(.4);H=hall(4);g=gates(H);g(1);A=[being('9a49e336',2.3,(-1.1,-14.4,0),.3,2,.7),being('40280435',2.3,(1.2,-14.1,0),-.3,5,.7)];Q=[gun(2,1.5),gun(3,1.5)];Z=[inst(q,(x,-15.1,1.25),(0,0,0)) for q,x in zip(Q,(-1.0,1.05))];area((0,-20,4),(0,-14,1.4),3,900,'#cfe0ff');area((-3,-17,3),(0,-14,1.4),1,140,'#ffc890');mv=dolly((.5,-19.0,1.5),(.25,-18.3,1.35),(0,-14.4,1.25),lens=34)
    def up(t,T):
        k=ease((t-.5)/2.2)
        for i,(a,z) in enumerate(zip(A,Z)):a(t,nod=.55*k,look=0);z.location.z=1.25-1.16*ease((t-.5-.35*i)/2.0);z.rotation_euler=(-.35*math.sin(PI*k),PI/2*k,.5*k*(1-2*i))
        mv(t/T,t)
    return up
@shot('j20','j6+8.6',fps=8)
def j20(T):
    H,g=entry();g(1);h=Horde(9,9,-3.5,dx=1.5,dy=1.6,seed=13);D=proto('60407db1',.7);park(D);F=[inst(D,(0,0,0),PI) for _ in range(12)];A=audience(H,FL,44,5);mv=dolly((4.8,1.6,3.2),(3.2,3.0,2.6),(0,-9,1.6),lens=26)
    def up(t,T):
        h(t,1.05,4.6,stop=T-2.2);A(t)
        for i,f in enumerate(F):f.location=((i-5.5)*1.4+.2*math.sin(t+i),-8+t*.9+1.6*math.sin(i*2.2),4.6+.8*math.sin(i*1.7)+.1*math.sin(t*2+i))
        mv(t/T,t)
    return up
@shot('j21','j6a-.3')
def j21(T):return rowshot(['b458af2e','573d195d','29d68824'],(0,-3.9,1.4),(0,-3.0,1.45),seed=21,still=1)
@shot('j22','j6a+2.9')
def j22(T):return rowshot(['2d3f1308','3edb23ec','e951d392'],(-1.0,-3.8,1.7),(-.5,-3.2,1.6),(0,0,1.4),seed=25,still=1)
@shot('j23','j6a+5.4')
def j23(T):
    starworld(.6);H=hall(5);A=audience(H,FL,110,3);h=Horde(8,8,-1.5,dx=1.35,dy=1.35,seed=8,guns=False);mv=dolly((0,17,8.4),(0,14,7.0),(0,-4,.6),lens=22);h(9,0,0,stop=1)
    def up(t,T):A(t*.2,0);mv(t/T,t)
    return up
def stage(crowd=36,seed=5,tiers=(0,5),host=True,sold=True,light=1):
    "the middle of the hall: Dolores, the soldiers at her back, the Speaker facing her"
    starworld(.6);H=hall(5);A=audience(H,FL,crowd,seed,tiers) if crowd else None;S_=being('28dea1b1',3.6,(0,2.6,0),0,3,.8,.2) if host else None;D=who('dolores');D.stand();D.rig.location=(0,-2.6,0);D.rig.rotation_euler=(0,0,PI);a=Act(D,4);h=Horde(4,7,-4.4,dx=1.4,dy=1.5,seed=9) if sold else None
    if h:h(9,0,0,stop=1)
    b=glb('0732e0df',.34);return dict(H=H,A=A,S=S_,D=D,a=a,h=h,b=b)
def carry(D,b,side='l'):
    "handbag hanging from one hand"
    x=.24 if side=='l' else -.24;D.hand(side,(x,-.10,.72),dirn=(0,-.1,-1));D.curl(side,.9,.6);R=Matrix.Rotation(D.rig.rotation_euler.z,3,'Z');b.location=V(D.rig.location)+R@V((x*1.02,-.10,.30));b.rotation_euler=(0,0,D.rig.rotation_euler.z+PI/2)
@shot('j24','j7-.4')
def j24(T):
    Q=stage(0,host=False);D=Q['D'];carry(D,Q['b']);D.rig.rotation_euler=(0,0,PI);area((-2.4,1.4,3.0),(0,-2.6,1.3),1,170,'#fff0dc');area((2.6,-1,2.8),(0,-2.6,1.3),1,120,'#8fb8ff');mv=dolly((.9,2.4,2.3),(.35,.6,1.45),(0,-3.6,1.6),(0,-2.7,1.2),lens=30)
    def up(t,T):Q['a'](t);mv(t/T,t)
    return up
@shot('j25','j7+3.5')
def j25(T):
    Q=stage(0,host=False);D=Q['D'];carry(D,Q['b']);z=D.h;area((-1.2,-1.0,z+.5),(0,-2.6,z-.1),.6,40,'#fff0dc');area((1.3,-2.9,z+.3),(0,-2.6,z-.1),.5,36,'#8fb8ff');mv=dolly((.35,-1.62,z-.12),(.24,-1.80,z-.13),(0,-2.6,z-.14),lens=50,focus=(0,-2.52,z-.12),f=4)
    def up(t,T):Q['a'](t,mouthSmile=.15+.5*ss(1.0,2.0,t),eyeSquint=.3*ss(1,2,t));mv(t/T,t)
    return up
@shot('j26','j8-.3')
def j26(T):
    Q=stage(60);carry(Q['D'],Q['b']);area((0,-1.6,4.6),(0,2.6,2.2),1.2,420,'#ffe8cc');mv=dolly((.95,-4.3,1.75),(.75,-3.9,1.68),(.1,2.6,1.85),lens=24,focus=(0,2.2,2.2),f=5)
    def up(t,T):Q['A'](t);Q['S'](t,look=0,nod=.4*ss(0,.8,t)-.4*ss(1.0,2.2,t));Q['a'](t,pitch=-.12);mv(t/T,t)
    return up
@shot('j27','j8+3.3')
def j27(T):
    Q=stage(60,sold=False);Q['D'].rig.location=(0,-60,0);area((-1.6,-1.2,2.6),(0,2.2,2.8),1,260,'#ffe8cc');area((2.4,3.8,3.8),(0,2.6,3.0),1,300,'#8fc0ff');mv=dolly((-.9,-1.8,1.6),(-.4,-1.1,1.7),(0,2.5,2.75),lens=32)
    def up(t,T):Q['A'](t);Q['S'](t,look=.12*math.sin(t*1.4),nod=.16*math.sin(t*2.6)+.1);mv(t/T,t)
    return up
@shot('j28','j9-.3')
def j28(T):
    Q=stage(0,host=False);D=Q['D'];carry(D,Q['b']);z=D.h;area((-1.2,-1.0,z+.5),(0,-2.6,z-.1),.6,40,'#fff0dc');area((1.3,-2.9,z+.3),(0,-2.6,z-.1),.5,36,'#8fb8ff');mv=dolly((-.45,-1.2,z-.10),(-.35,-1.40,z-.12),(0,-2.6,z-.16),lens=44,focus=(0,-2.52,z-.12),f=4)
    def up(t,T):Q['a'](t,talk=1,mouthSmile=.25,pitch=-.10);mv(t/T,t)
    return up
def paper(n=1,th=.09):
    m=pm('paper','concrete_wall_008',2,'#efe9da',1.7,.15,rough=.9,bump=.0004);o=box(.21,.297,th,'#eee',(0,0,0),m=m,bev=.001);k=mat('type','#20222a',rough=.9);g=np.random.default_rng(3);V_=[];F=[]
    for i in range(24):
        x=-.085
        while x<.075:w=float(g.uniform(.006,.022));n0=len(V_);y=.125-.0105*i;V_+=[(x,y,th/2+.0006),(x+w,y,th/2+.0006),(x+w,y+.0045,th/2+.0006),(x,y+.0045,th/2+.0006)];F.append((n0,n0+1,n0+2,n0+3));x+=w+.004
        if i in(5,11,17):pass
    q=obj('txt',V_,F,k,None,0);q.parent=o;return o
def desk(Q,y=-1.95):
    "a small stand in front of her"
    G=pbr('ggd','#8a6430',.3,1,.4,'#ffd890',scale=2);S_=pm('pst','dark_wood',.8,'#7a5a48',.6,.7,rough=.3,coat=.4);cyl((0,y,0),(0,y,.96),.30,.24,40,'#543',S_);cyl((0,y,.96),(0,y,1.0),.42,None,48,'#a80',G);return V((0,y,1.0))
@shot('j29','j9+2.9')
def j29(T):
    Q=stage(60);D=Q['D'];carry(D,Q['b']);p=paper(1,.03);P=V((-.06,-2.05,1.18));p.location=P;p.rotation_euler=(-.7,0,PI);D.hand('r',(-.08+.0,-.50,1.12),dirn=(.2,-1,.2));mv=dolly((-.95,-3.75,1.62),(-.80,-3.6,1.60),(.35,2.0,1.65),lens=26,focus=(0,-2.1,1.3),f=4)
    def up(t,T):Q['A'](t);Q['S'](t,look=0,nod=.35*ss(.8,2,t));Q['a'](t,talk=1,pitch=-.05);mv(t/T,t)
    return up
@shot('j30','j9+5.3')
def j30(T):return rowshot(['2d3f1308','464baec8','d68b2ed1'],(.6,-3.8,1.4),(.2,-3.3,1.45),seed=31,looks=(-.6,.5,.6))
@shot('j31','j10-.3')
def j31(T):
    Q=stage(40,sold=False);Q['D'].rig.location=(0,-60,0);area((-1.6,-1.2,2.6),(0,2.2,2.8),1,260,'#ffe8cc');area((2.4,3.8,3.8),(0,2.6,3.0),1,300,'#8fc0ff');mv=dolly((.55,-.5,2.1),(.35,.1,2.25),(0,2.5,2.9),lens=40)
    def up(t,T):Q['A'](t);Q['S'](t,look=.25*ss(.2,1.2,t),nod=.25);mv(t/T,t)
    return up
@shot('j32','j10+1.9',fps=8)
def j32(T):
    Q=stage(30);d=desk(Q);p=paper(1,.10);D=Q['D'];b=Q['b'];b.location=(.62,-2.5,0);area((-1.0,-.6,2.2),(0,-2.0,1.1),.6,50,'#fff0dc');mv=dolly((.9,-.75,1.55),(.75,-.9,1.42),(0,-2.1,1.12),lens=36,focus=(0,-1.95,1.1),f=4);X=dust('#d8d0c0',5,lum=.22)
    def up(t,T):
        u=ss(.25,.62,t);z=1.40-.35*u;p.location=(0,-1.95,z);p.rotation_euler=(0,0,PI);R=1-ss(1.0,1.6,t)
        for q,s in(('l',1),('r',-1)):D.hand(q,tuple(V((s*(.15+.05*(1-R)),-.62+.12*(1-R),z-.02-.02*(1-R)))),dirn=(-s*.5,-1,.0))
        X([(V((.25*C(i*1.3),-1.95+.25*S(i*1.3),1.02)),(t-.6)/1.1,.22) for i in range(5)]);Q['A'](t);Q['S'](t,look=0,nod=.5*ss(.6,1.4,t));Q['a'](t,talk=float(1.2<t<2.6),pitch=.25-.35*ss(.7,1.2,t));mv(t/T,t)
    return up
# ---- the list
@shot('k01','k1-.4')
def k01(T):
    Q=stage(0,host=False);D=Q['D'];d=desk(Q);z=D.h;p=paper(1,.004);Q['b'].location=(.62,-2.5,0);area((-1.2,-1.0,z+.5),(0,-2.6,z-.1),.6,40,'#fff0dc');area((1.3,-2.9,z+.3),(0,-2.6,z-.1),.5,36,'#8fb8ff');mv=dolly((.42,-1.25,z-.06),(.26,-1.5,z-.08),(0,-2.55,z-.2),lens=42,focus=(0,-2.5,z-.12),f=5);p.location=(0,-2.98+.0,1.0)
    def up(t,T):
        [D.hand(q,(s*.115,-.40,.99),dirn=(-s*.2,-1,.35)) for q,s in(('l',1),('r',-1))];p.location=(0,-2.14,1.05);p.rotation_euler=(-.62,0,PI);Q['a'](t,talk=float(t>1.0),pitch=.22);mv(t/T,t)
    return up
def dunecity(sunh=.10,ships=False,dead=False):
    "one town, one low sun that has stopped"
    HAZE.update(c='#ffb070',e=.9);marssky((-.02,sunh),low='#ffb878',top='#a8664a',st=1.0,energy=5.5);box(6000,6000,1,'#555',(0,2000,-.5),m=haze(pm('salt','red_laterite_soil_stones',.03,'#c0906a',.8,.4),near=150,far=2600,amt=.85),bev=0);HAZE.update(c='#cfa27c',e=.75);c=city();[haze(m,col='#ffb070',near=150,far=2600,amt=.8) for m in c.data.materials if m];a=inst(c,(-20,150,0),.2,520/c.dimensions.x);s=sphere(48,em('sunk','#ffe0b0',34),(-24,1500,1500*math.tan(sunh)),48);s.visible_diffuse=False;return a
@shot('k02','k2-.3')
def k02(T):
    dunecity(.10);mv=dolly((-60,-70,16),(-48,-60,19),(-18,300,34),lens=30)
    def up(t,T):mv(t/T,t)
    return up
@shot('k03','k2+3.6')
def k03(T):
    dunecity(.15);O=[]
    for i,(n,x,y,r) in enumerate((('worker3',-1.1,3.4,PI),('worker2',.1,2.7,PI+.1),('girl',.75,2.9,PI-.1),('worker',2.0,4.4,PI))):H=who(n);H.stand();H.rig.location=(x,y,0);H.rig.rotation_euler=(0,0,r);O.append(Act(H,i))
    mv=dolly((.4,-2.6,.7),(.3,-2.0,.75),(.1,40,5.0),lens=28)
    def up(t,T):[a(0) for a in O];mv(t/T,t)
    return up
@shot('k04','k3-.3')
def k04(T):
    marssky((-.9,.35),low='#d8c8b8',top='#5a6a88',st=.85,energy=4);HAZE.update(c='#b8b0a8',e=.7);M=Mars(seed=21,rocks=60,clear=0);HAZE.update(c='#cfa27c',e=.75);c=city();g=np.random.default_rng(3);k=26/c.dimensions.x;R=rocks(130,V((9,9,.2)),(.10,1.0),6,tint='#8a8078');bm=bmesh.new();bm.from_mesh(c.data);P=[]
    cx=[v.co.x for v in bm.verts];lo,hi=min(cx),max(cx);cy=[v.co.y for v in bm.verts];l2,h2=min(cy),max(cy);bm.free()
    for i in range(7):
        x0=lo+(hi-lo)*(.08+.13*i);y0=l2+(h2-l2)*(.2+.6*g.random());o=link(c.copy());o.data=c.data.copy();o.hide_render=False;r=(hi-lo)*.055;trim(o,lambda p,x0=x0,y0=y0,r=r:abs(p.x-x0)<r and abs(p.y-y0)<r)
        if len(o.data.vertices)<40:bpy.data.objects.remove(o);continue
        o.data.transform(Matrix.Scale(6.5/(2*r),4)@Matrix.Translation((-x0,-y0,0)));P.append((o,V((-9+3.0*i,11+7*g.random(),0)),g.random(3)))
    D=dust('#b8a898',12);mv=dolly((-1.5,-7,1.0),(-.8,-7.6,1.3),(0,8,4.2),lens=24)
    def up(t,T):
        for (o,v),q in zip(R,range(999)):h=max(0,(t+.6-.012*q))**1.7*(.35+.5*((q*37)%10)/10);b=o.get('b') or list(o.location);o['b']=b;o.location=(b[0],b[1]+15,M.h(b[0],b[1]+15)+h);o.rotation_euler=(v.x*t*2+q,v.y*t*2,q)
        for o,p,q in P:h=1.6*max(0,t+.5-q[0]*.5)**1.35;o.location=p+V((0,0,M.h(p.x,p.y)-.2+h));o.rotation_euler=(.10*t*(q[1]-.5),.12*t*(q[2]-.5),q[0]*6)
        D([(V((-8+1.4*i,8+3*(i%3),.4+t*.5)),(t*.25+i*.13)%1,1.8) for i in range(12)]);mv(t/T,t)
    return up
@shot('k05','k4-.3')
def k05(T):
    "the second moon opens its eye"
    P=(-7,60,9);night(.9,seed=12);ms=sphere(5.6,planetm('moonk',['#4a4a4c','#8a8a8c','#b0aeaa','#5a5a5c'],sc=2.4,turb=.2,stretch=1),(-24,90,27));S_=pm('m2','metal_plate_02',.10,'#a8aebc',1.1,.2,rough=.5,metal=.1);Q=V((14,80,26));r=8.5;m2=sphere(r,S_,tuple(Q),96);d=(V((0,0,2))-Q).normalized();E=em('iris','#ff3a20',1);e=live('eye2','#ff5030',26);I=[]
    for i in range(3):o=tube([(C(a)*(2.2+1.3*i),S(a)*(2.2+1.3*i),0) for a in np.linspace(0,2*PI,65)],.10,6,'#fff',e);o.location=Q+d*(math.sqrt(r*r-(2.2+1.3*i)**2)+.05);o.rotation_euler=d.to_track_quat('Z','Y').to_euler();I.append(o)
    c=sphere(1.5,e,tuple(Q+d*(r-.7)),32);l=point(tuple(Q+d*(r+4)),0,'#ff5030',1);lk=bpy.data.lights.new('mk','SUN');lk.energy=5;lo=link(bpy.data.objects.new('mk',lk));lo.rotation_euler=V((-.8,-.75,.4)).to_track_quat('Z','Y').to_euler();gl=area((10,20,16),(0,0,0),8,0,'#ff5030');mv=dolly((0,-4,1.5),(.4,-3.4,1.6),(-2,60,19),(1.5,60,20),lens=26)
    def up(t,T):
        for i,o in enumerate(I):alpha(o,ss(1.0+.35*i,1.35+.35*i,t))
        k=ss(2.2,2.8,t);alpha(c,k);l.data.energy=60000*k;gl.data.energy=12000*k;mv(t/T,t)
    return up
@shot('k06','k5-.3',fps=6)
def k06(T):
    M=night(1.3,seed=17);W=pm('mono','concrete_wall_008',.22,'#5a5c66',.45,.2,rough=.45,coat=.2);g=np.random.default_rng(6);O=[];m=[]
    for i in range(15):
        a=-.95+1.9*i/14;r=15+3*(i%3);x,y=r*S(a)*1.25,r*C(a)+4;h=float(g.uniform(6,11));o=box(1.0,.7,h,'#333',(0,0,h/2),m=W,bev=.06);l=live(f'cq{i}','#9fd8ff',16);s=box(.09,.02,h*.7,'#fff',(0,-.36,h*.5),m=l,bev=0);s.parent=o;s.location=(0,-.36,0);o.location=(x,y,M.h(x,y)+h/2-.3);O.append((o,s,o.location.copy(),g.random()))
    L=area((0,10,7),(0,4,0),7,0,'#8fc8ff');P=dust('#7a88a8',14,lum=.05);mv=dolly((-1.6,-5,1.2),(-.6,-3.4,1.5),(0,16,5.0),lens=22)
    def up(t,T):
        for i,(o,s,p,q) in enumerate(O):k=ss(.3+.16*i,.8+.16*i,t);alpha(s,k*(.75+.25*math.sin(t*14+i)));o.location=p+V((.02*k*math.sin(t*60+i*3),0,.55*k))
        L.data.energy=6500*ss(.5,3,t);P([(V((12*S(i*2.4),10+5*C(i*1.7),.1)),(t*.6+i*.17)%1,1.1*ss(1,2.5,t)+.01) for i in range(14)]);mv(t/T,t)
    return up
@shot('k07','k6-.3')
def k07(T):
    "a whole world, switched off"
    starworld(1.1,'#1a2a4a',.6);m=planetm('hw',['#0c1a24','#1a3a40','#2a4a3a','#0e2430','#5a6a60'],sc=2.0,turb=.7,stretch=1.2);t_=m.node_tree;b=[n for n in t_.nodes if n.type=='BSDF_PRINCIPLED'][0];L=t_.links.new;tc=nd(t_,'ShaderNodeTexCoord');v=nd(t_,'ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=62;L(tc.outputs['Normal'],v.inputs['Vector']);r=nd(t_,'ShaderNodeMapRange');r.inputs[1].default_value=.30;r.inputs[2].default_value=.05;L(v.outputs['Distance'],r.inputs[0]);n=nd(t_,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=3.2;n.inputs['Detail'].default_value=8;L(tc.outputs['Normal'],n.inputs['Vector']);w=nd(t_,'ShaderNodeMapRange');w.inputs[1].default_value=.50;w.inputs[2].default_value=.62;L(n.outputs[0],w.inputs[0]);a=nd(t_,'ShaderNodeMath',operation='MULTIPLY');L(r.outputs[0],a.inputs[0]);L(w.outputs[0],a.inputs[1]);g=nd(t_,'ShaderNodeSeparateXYZ');L(tc.outputs['Object'],g.inputs[0]);cut=nd(t_,'ShaderNodeMapRange');L(g.outputs[0],cut.inputs[0]);q=nd(t_,'ShaderNodeMath',operation='MULTIPLY');L(a.outputs[0],q.inputs[0]);L(cut.outputs[0],q.inputs[1]);q2=nd(t_,'ShaderNodeMath',operation='MULTIPLY');L(q.outputs[0],q2.inputs[0]);q2.inputs[1].default_value=16;b.inputs['Emission Color'].default_value=(1,.66,.32,1);L(q2.outputs[0],b.inputs['Emission Strength']);sphere(10,m,(0,0,0));A=atmo(10.2,'#5aa6d8',es=1.2,sd=(.75,.75,.2));l=sun((-.75,-.9,-.2),2.4) if 0 else sun((-.75,-.75,-.2),2.0);mv=dolly((-4,-23,1.6),(-3,-21,1.2),(0,0,0),lens=38)
    def up(t,T):x=-12+24*ss(1.4,3.4,t);cut.inputs[1].default_value=x-.6;cut.inputs[2].default_value=x+.6;mv(t/T,t)
    return up
@shot('k08','k7-.3',fps=8)
def k08(T):
    starworld(.6);H=hall(5);A=audience(H,FL,110,3);d=dusty(100,(22,22,9),(0,0,6),r=.014);mv=dolly((5,-15,7),(3,-13.4,6.2),(0,7,3.6),lens=24)
    def up(t,T):A(t*2.4,2.6);[setattr(o.location,'z',o.location.z) for o,_,_ in A.A];d(t);mv(t/T,t)
    return up
@shot('k09','k7+2.6',fps=8)
def k09(T):return rowshot(['573d195d','b458af2e','464baec8'],(-.8,-3.8,1.4),(-.3,-3.3,1.45),laugh=1,seed=41)
@shot('k10','k7+4.9',fps=8)
def k10(T):return rowshot(['9a49e336','29d68824','e951d392'],(.9,-3.9,1.4),(.4,-3.4,1.4),laugh=1,seed=45)
@shot('k11','k8-.3',fps=8)
def k11(T):
    Q=stage(50,sold=False);Q['D'].rig.location=(0,-60,0);area((-1.6,-1.2,2.6),(0,2.2,2.8),1,260,'#ffe8cc');area((2.4,3.8,3.8),(0,2.6,3.0),1,300,'#8fc0ff');mv=dolly((-.5,-.9,1.9),(-.2,-.3,2.0),(0,2.5,2.75),lens=36)
    def up(t,T):Q['A'](t*2,2);w=max(0,math.sin(t*8));Q['S'](t,look=.2*math.sin(t*1.7),nod=-.35+.3*w);Q['S'].o.location.z=.06*w;mv(t/T,t)
    return up
@shot('k12','k8+3.0')
def k12(T):
    Q=stage(0,host=False);D=Q['D'];d=desk(Q);p=paper(1,.10);p.location=d+V((0,0,.05));p.rotation_euler=(0,0,PI);Q['b'].location=(.62,-2.5,0);mv=dolly((.10,-1.45,1.75),(.02,-1.72,1.52),(0,-1.98,1.12),lens=40,focus=(0,-1.95,1.16),f=5);area((-.8,-1.4,2.2),(0,-1.95,1.1),.4,26,'#fff0dc')
    def up(t,T):Q['a'](t);mv(t/T,t)
    return up
@shot('k13','k8+5.6')
def k13(T):return rowshot(['bf6525e0','35731363','1154b39b'],(-.6,-3.7,1.3),(-.2,-3.2,1.3),(0,0,1.15),laugh=.5,seed=49)
@shot('k14','k8+8.0')
def k14(T):
    "the soldiers are not laughing"
    H,g=entry(light=.35);g(1);h=Horde(3,7,-10,dx=1.25,dy=1.3,seed=17);h(9,0,0,stop=1);area((-2.6,-7.6,2.8),(0,-10,1.5),.8,110,'#cfe4ff');mv=dolly((-1.6,-6.9,1.6),(1.2,-7.1,1.6),(-.4,-10,1.45),(.4,-10,1.45),lens=36,focus=(0,-10,1.5),f=5)
    def up(t,T):mv(t/T,t)
    return up
@shot('k15','k9-.4')
def k15(T):
    Q=stage(40);d=desk(Q);p=paper(1,.14);p.location=d+V((0,0,.07));p.rotation_euler=(0,0,0);Q['b'].location=(.62,-2.5,0);S_=Q['S'];S_.o.location=(0,-.55,0);S_.o.scale=(.82,)*3;area((-1.2,-1.4,2.6),(0,-1.2,1.6),.7,70,'#fff0dc');k=live('sig','#ffc860',14);sg=tube([(-.06+.12*i/24,.10*0-.10+.018*math.sin(i*1.1)*(1-i/40),.0725) for i in range(25)],.0016,5,'#fff',k);sg.parent=p;mv=dolly((2.3,-3.3,1.9),(1.8,-3.1,1.75),(-.05,-1.1,1.62),lens=26)
    def up(t,T):Q['A'](t*1.6,1.4);S_(t,look=0,nod=.75);alpha(sg,ss(.6,1.4,t));Q['a'](t,mouthSmile=.35,pitch=-.05);mv(t/T,t)
    return up
@shot('k16','k9a-.3')
def k16(T):
    Q=stage(0,host=False,sold=False);D=Q['D'];D.rig.location=(0,-60,0);Q['b'].location=(0,-60,0);d=desk(Q);p=paper(1,.10);p.location=d+V((0,0,.05));k=live('sig','#ffc860',10);g=np.random.default_rng(5);X=[]
    for i in range(18):
        x,y=-.094+.047*(i%4),.11-.045*(i//4);a=g.uniform(3,9);P=[(x+.032*j/16,y+.008*math.sin(j*a*.2+i)*C(j*.31*a*.2),.0515) for j in range(17)];o=tube(P,.0010,5,'#fff',k);o.parent=p;X.append(o)
    area((-.5,-1.5,1.9),(0,-1.95,1.05),.3,14,'#fff0dc');mv=dolly((.10,-2.38,1.50),(.03,-2.28,1.40),(0,-1.95,1.09),lens=42,focus=(0,-1.95,1.10),f=8)
    def up(t,T):[alpha(o,ss(.2+.2*i,.45+.2*i,t)) for i,o in enumerate(X)];mv(t/T,t)
    return up
def oorinseat(z0=1):
    starworld(.5);H=hall(5);r=H['R0']+1.3;z=H['dz'];W=watcher(robe='#2b3350');W.stand();W.rig.location=(0,r,z);A=Act(W,3);B=[being(k,None,(x,r+y,z),0,i+3) for i,(k,x,y) in enumerate((('573d195d',-1.5,.25),('464baec8',1.35,.2)))];C_=audience(H,[k for k in FL if k not in('573d195d','464baec8')][:7],34,7,(1,5));return W,A,B,C_,r,z
@shot('k17','k10-.3',fps=6)
def k17(T):
    W,A,B,C_,r,z=oorinseat();area((-1.8,r-2.8,z+2.8),(0,r,z+1.6),.8,90,'#dfeaff');mv=dolly((-.5,r-4.4,z+1.5),(-.2,r-2.9,z+1.7),(0,r,z+1.45),(0,r,z+1.75),lens=36,focus=(0,r-.1,z+1.8),f=4)
    def up(t,T):
        A(t*.4,yaw=0,pitch=.05);C_(t*2,2)
        for i,b in enumerate(B):w=max(0,math.sin(t*9.5+i*2));b(t,nod=-.3+.3*w);b.o.location.z=z+.05*w
        mv(t/T,t)
    return up
@shot('k18','k10+3.6')
def k18(T):
    W,A,B,C_,r,z=oorinseat();h=W.h;area((-.9,r-1.2,z+h+.2),(0,r,z+h-.2),.5,22,'#dfeaff');area((1.1,r+.6,z+h+.1),(0,r,z+h-.2),.4,22,'#ffb870');mv=dolly((.22,r-1.35,z+h-.20),(.10,r-.95,z+h-.20),(0,r,z+h-.21),lens=50,focus=(0,r-.12,z+h-.18),f=5)
    def up(t,T):A(t*.5,yaw=0,pitch=.10-.12*ss(1.0,2.0,t),eyeWide=.5*ss(1.2,2.2,t));C_(t*2,2);mv(t/T,t)
    return up
@shot('k19','k11-.4')
def k19(T):
    Q=stage(0,host=False);D=Q['D'];d=desk(Q);b=Q['b'];z=D.h;b.location=d+V((-.20,.02,0));b.rotation_euler=(0,0,.3);area((-1.2,-1.0,z+.5),(0,-2.6,z-.1),.6,40,'#fff0dc');area((1.3,-2.9,z+.3),(0,-2.6,z-.1),.5,36,'#8fb8ff');[D.hand(q,(.20+s*.09,-.52,1.30),dirn=(-s*.6,-1,-.3)) for q,s in(('l',1),('r',-1))];mv=dolly((.62,-.85,z-.02),(.50,-1.2,z-.02),(-.05,-2.5,z-.24),(0,-2.55,z-.14),lens=40,focus=(0,-2.5,z-.12),f=5)
    def up(t,T):Q['a'](t,pitch=.30-.34*ss(1.0,1.8,t),yaw=.12*ss(1.2,2,t),mouthSmile=.35*(1-ss(1.5,2.3,t)));mv(t/T,t)
    return up
@shot('k20','k12-.3')
def k20(T):
    "the same town. The same sun. Now you can see who came"
    dunecity(.10);p=ship('b',90);A=[inst(p,(x,y,z),(0,0,.12)) for x,y,z in((-70,420,120),(40,620,170),(150,520,105))];[alpha(flame(a,90),.8) for a in A];mv=dolly((-48,-60,19),(-42,-55,21),(-18,300,60),lens=30)
    def up(t,T):[setattr(a,'delta_location',(0,t*6,t*4)) for a in A];mv(t/T,t)
    return up
@shot('k21','k12+2.4')
def k21(T):
    "a cracked, dark world, and human ships leaving it"
    starworld(1.1,'#3a1c24',.7);m=pm('dead','red_laterite_soil_stones',.10,'#5a4e4a',.55,.2,bump=.3);t_=m.node_tree;b=[n for n in t_.nodes if n.type=='BSDF_PRINCIPLED'][0];L=t_.links.new;tc=nd(t_,'ShaderNodeTexCoord');n=nd(t_,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=.25;n.inputs['Detail'].default_value=8;L(tc.outputs['Object'],n.inputs['Vector']);mx=nd(t_,'ShaderNodeMix',data_type='RGBA');mx.inputs[0].default_value=.45;L(tc.outputs['Object'],mx.inputs[6]);L(n.outputs[1],mx.inputs[7]);v=nd(t_,'ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=.30;va=nd(t_,'ShaderNodeVectorMath',operation='ADD');L(tc.outputs['Object'],va.inputs[0]);ns=nd(t_,'ShaderNodeVectorMath',operation='SCALE');L(n.outputs[1],ns.inputs[0]);ns.inputs[3].default_value=3.0;L(ns.outputs[0],va.inputs[1]);L(va.outputs[0],v.inputs['Vector']);r=nd(t_,'ShaderNodeMapRange');r.inputs[1].default_value=.026;r.inputs[2].default_value=.0;L(v.outputs[0],r.inputs[0]);q=nd(t_,'ShaderNodeMath',operation='MULTIPLY');L(r.outputs[0],q.inputs[0]);q.inputs[1].default_value=7;b.inputs['Emission Color'].default_value=(1,.16,.03,1);L(q.outputs[0],b.inputs['Emission Strength']);sphere(10,m,(0,0,0),160);atmo(10.2,'#ff8a5a',es=.7,sd=(.9,.3,.3));sun((-.9,-.3,-.3),3.0,'#ffd8c0');R=rocks(150,V((3,3,3)),(.05,.9),4,tint='#5a504c');g=np.random.default_rng(2)
    for o,w in R:d=V((g.normal(.75,.35),g.normal(-.35,.4),g.normal(.55,.35))).normalized();o.location=d*float(g.uniform(10.4,14.5))
    O=armada(12,9,(-3.0,-14.5,-.6),(2.8,2.4,1.3),(.35,.8));mv=dolly((-3.4,-22,.6),(-4.4,-29,1.6),(.2,0,.4),lens=32)
    for a,f,k in O:a.rotation_euler=(0,0,-.10);alpha(f,.9)
    def up(t,T):
        for a,f,k in O:a.delta_location=(-.05*t,-t*(.75+.35*k[0]),.06*t)
        for o,w in R:o.rotation_euler=(w.x*t+w.y*9,w.y*t+w.z*9,w.z*9)
        mv(t/T,t)
    return up
