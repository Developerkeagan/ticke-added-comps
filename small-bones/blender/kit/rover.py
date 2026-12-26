"""rover.py - Tansy, remade as a real machine: rocker-bogie legs, six cleated wheels that follow the ground and press tracks into it.
Also Mars terrain, and the watchers' door that is part of the mountain."""
from sb import *
from races import _ring
W_=lambda:mat('rpaint',None,rough=.45,coat=.15,vary=.05,wear=.12);K_=lambda:mat('rsteel',None,rough=.35,metal=.9,vary=.05);G_=lambda:mat('rgold',None,rough=.25,metal=1,bump=.35,bscale=60)
WR=.26;WX=1.05;WY=(-1.12,0.0,1.05)   # wheel radius, half track, wheel positions along the body (front is -Y)
def wheel():
    P=[];n=24;P.append(loft([[(x,r*C(a),r*S(a)) for a in np.linspace(0,2*PI,n,endpoint=False)] for x,r in((-.17,WR*.90),(-.15,WR*.97),(.15,WR*.97),(.17,WR*.90),(.15,WR*.86),(-.15,WR*.86),(-.17,WR*.90))],'#8d9299',K_(),cap=False))
    for i in range(n):
        a=i*2*PI/n;P.append(beam((-.15,WR*.985*C(a),WR*.985*S(a)),(0,WR*.985*C(a+.10),WR*.985*S(a+.10)),.020,.024,'#6a6f77',K_(),.003,up=(0,C(a),S(a))));P.append(beam((0,WR*.985*C(a+.10),WR*.985*S(a+.10)),(.15,WR*.985*C(a),WR*.985*S(a)),.020,.024,'#6a6f77',K_(),.003,up=(0,C(a),S(a))))
    for i in range(6):
        a=i*PI/3;P.append(tube(curve([(.02,.05*C(a),.05*S(a)),(.06,WR*.5*C(a+.35),WR*.5*S(a+.35)),(.0,WR*.87*C(a+.15),WR*.87*S(a+.15))],5),.012,5,'#b0b5bb',K_()))
    P.append(cyl((-.09,0,0),(.10,0,0),.062,None,12,'#c9ccd0',W_(),bev=.006));P.append(cyl((.10,0,0),(.12,0,0),.035,None,6,'#c8641e',W_()));return join(P,'wheel')
class Rover:
    def __init__(s,ground):
        s.g=ground;s.root=link(bpy.data.objects.new('rover',None));B=[];w='#d6d4cc';g='#a7aaad';dk='#2b2f36';o='#c8641e';W,K,G=W_(),K_(),G_()
        B+=[hull([(x*.62,y,z) for x in(-1,1) for y,z in((-.98,.78),(-1.04,.98),(-.96,1.10),(.86,1.10),(.98,.96),(.90,.76))],w,W,.03),box(1.30,1.75,.06,'#e4e2da',(0,-.05,1.13),m=W,bev=.015),hull([(x*.56,y,z) for x in(-1,1) for y,z in((-.80,.78),(.80,.78),(-.60,.64),(.60,.64))],'#b88a3a',G,.02)]
        g_=random.Random(4)
        for i in range(26):x,y=g_.uniform(-.5,.5),g_.uniform(-.8,.7);B.append(box(g_.uniform(.06,.20),g_.uniform(.06,.24),g_.uniform(.02,.08),g_.choice([g,'#c3c0b6',dk,'#8f9399']),(x,y,1.175),m=W,bev=.006))
        for i in range(8):a=g_.uniform(-.5,.5);B.append(tube(curve([(a,-.7+.18*i,1.18),(a+.12,-.66+.18*i,1.235),(a+.25,-.55+.18*i,1.18)],5),.009,5,['#c8641e',dk,'#3a5a7a'][i%3],W))
        for s_ in(1,-1):
            B.append(box(.02,.62,.20,dk,(s_*.632,-.1,.95),m=K,bev=.006))
            for i in range(5):B.append(cyl((s_*.63,-.85+.42*i,1.04),(s_*.645,-.85+.42*i,1.04),.018,None,6,g,K))
        # power unit: finned drum on the tail
        B+=[cyl((0,.98,1.02),(0,1.46,1.20),.17,.16,12,dk,K,bev=.01)]+[hull([V((0,1.22,1.11))+Euler((.36,0,0)).to_matrix()@V((r*C(a)+t*S(a),y,r*S(a)-t*C(a))) for r in(.16,.31) for y in(-.21,.21) for t in(-.008,.008)],g,K,.002) for a in np.linspace(0,2*PI,10,endpoint=False)]
        # dish and whip
        B+=[cyl((.36,.50,1.15),(.36,.50,1.42),.022,None,8,g,K),loft([[(.36+r*C(a),.50-.03+z*.5,1.55+r*S(a)*.9+z*.4) for a in np.linspace(0,2*PI,6,endpoint=False)] for r,z in((.03,.05),(.22,0),(.225,-.02),(.03,.02))],'#e4e2da',W),cyl((-.42,.72,1.15),(-.42,.72,1.95),.010,.005,6,dk,K)]
        s.body=put([join(B,'rbody')],name='rbodyE');s.body.parent=s.root
        # mast and head
        M=[cyl((-.36,-.72,1.14),(-.36,-.72,1.30),.075,.06,10,g,K,bev=.006),cyl((-.36,-.72,1.30),(-.36,-.72,1.98),.036,.032,10,w,W),tube(curve([(-.32,-.70,1.2),(-.29,-.70,1.6),(-.33,-.70,1.96)],5),.010,5,o,W)];m=join(M,'mast');m.parent=s.body
        H=[box(.46,.26,.19,w,(0,0,.16),m=W,bev=.02),box(.34,.05,.13,dk,(0,-.135,.165),m=K,bev=.008),cyl((0,0,-.02),(0,0,.07),.05,None,10,g,K)]+[cyl((x,-.15,.17),(x,-.185,.17),.042,.046,14,dk,K,cap=False) for x in(-.10,.10)]+[cyl((x,-.158,.17),(x,-.166,.17),.040,None,16,m=mat('rlens','#10243a',rough=.03,coat=1,emit='#2a7ac8',es=.25)) for x in(-.10,.10)]+[cyl((0,-.155,.215),(0,-.175,.215),.022,None,12,m=mat('rlens2','#3a0a08',rough=.03,coat=1,emit='#ff3a20',es=1.2)),box(.10,.12,.06,'#b88a3a',(.17,.02,.285),m=G,bev=.006)]
        s.head=put(H,(-.36,-.72,1.98),name='rhead');s.head.parent=s.body
        # arm
        s.arm=put([],(.30,-1.02,.92),name='rarm');s.arm.parent=s.body;s.fore=link(bpy.data.objects.new('rfore',None));s.fore.parent=s.arm;s.fore.location=(0,-.62,0);s.tool=link(bpy.data.objects.new('rtool',None));s.tool.parent=s.fore;s.tool.location=(0,-.56,0)
        def pr(os,p):
            for o_ in os:o_.parent=p
        pr([cyl((-.09,0,0),(.09,0,0),.075,None,12,g,K,bev=.006),beam((0,0,0),(0,-.62,0),.075,.095,w,W,.012),tube(curve([(.05,-.05,.05),(.06,-.3,.10),(.05,-.58,.05)],5),.010,5,o,W)],s.arm);pr([cyl((-.08,0,0),(.08,0,0),.062,None,12,o,W,bev=.006),beam((0,0,0),(0,-.56,0),.06,.075,w,W,.010)],s.fore)
        pr([cyl((-.07,0,0),(.07,0,0),.052,None,12,g,K,bev=.005),cyl((0,0,0),(0,0,-.16),.10,.10,8,dk,K,bev=.01),box(.10,.10,.12,'#b88a3a',(.10,0,-.10),m=G,bev=.008),cyl((-.06,-.05,-.15),(-.06,-.05,-.28),.020,.012,8,'#c9ccd0',K)]+[tube([(.03+.012*C(a),.03+.012*S(a),-.15),(.03+.030*C(a),.03+.03*S(a),-.24)],.0035,4,'#d8c89a',W) for a in np.linspace(0,6.28,9)],s.tool)
        s.arm.rotation_euler=(.55,0,0);s.fore.rotation_euler=(-1.9,0,0);s.tool.rotation_euler=(1.35,0,0)
        base=wheel();s.w=[];s.legs=[]
        for sd in(1,-1):
            for i,y in enumerate(WY):o_=base if not s.w else link(base.copy());e=link(bpy.data.objects.new('we',None));o_.parent=e;e.parent=None;e.rotation_mode='XYZ';o_.scale=(sd,1,1);s.w.append((e,o_,sd,y))
        s.K,s.W=K,W;s.dyn=[link(bpy.data.objects.new(f'leg{i}',bpy.data.meshes.new(f'leg{i}'))) for i in range(2)]
        s.unit=None
    def _legs(s,Mb,P):
        "rocker and bogie: rebuilt every frame between the hull pivot and the six hubs"
        for k,sd in enumerate((1,-1)):
            hub=[P[k*3+i] for i in range(3)];up=Mb.to_3x3()@V((0,0,1));inn=Mb.to_3x3()@V((-sd,0,0));h=[q+inn*.20 for q in hub];pv=Mb@V((sd*.70,-.12,.98));bg=(h[1]+h[2])/2+up*.36;kn=h[0]+up*.44+(h[1]-h[0])*.16
            seg=[(pv,kn,.085,.10),(kn,h[0]+up*.10,.075,.085),(h[0]+up*.12,h[0],.11,.11),(pv,bg,.085,.10),(bg,h[1]+up*.12,.07,.08),(h[1]+up*.13,h[1],.10,.10),(bg,h[2]+up*.12,.07,.08),(h[2]+up*.13,h[2],.10,.10)];v=[];f=[];c=[]
            for a,b,w,t in seg:
                y=(b-a).normalized();x=y.cross(inn).normalized()*(t/2);z=inn.normalized()*(w/2);j=len(v)
                for p in(a-y*.01,b+y*.01):v+=[p+x*q[0]+z*q[1] for q in((1,.7),(.7,1),(-.7,1),(-1,.7),(-1,-.7),(-.7,-1),(.7,-1),(1,-.7))]
                f+=[(j+i,j+(i+1)%8,j+8+(i+1)%8,j+8+i) for i in range(8)]+[tuple(range(j,j+8))[::-1],tuple(range(j+8,j+16))];c+=['#c9c7bf']*10
            for p,r in((pv,.13),(bg,.10),(kn,.085)):
                j=len(v);x=up.cross(inn).normalized();v+=[p+inn*d+(x*C(q)+up*S(q))*r for d in(-.07,.08) for q in np.linspace(0,2*PI,12,endpoint=False)];f+=[(j+i,j+(i+1)%12,j+12+(i+1)%12,j+12+i) for i in range(12)]+[tuple(range(j,j+12))[::-1],tuple(range(j+12,j+24))];c+=['#c8641e']*14
            o=s.dyn[k];me=o.data;me.clear_geometry();me.from_pydata([tuple(q) for q in v],[],f);me.update();me.materials.clear();me.materials.append(s.W);paint(o,c,.03);flat(o)
    def place(s,x,y,yaw,dist,steer=0,look=None):
        "sit on the ground: every wheel finds its own height, the hull takes the average"
        Rz=Matrix.Rotation(yaw,3,'Z');P=[]
        for e,o,sd,wy in s.w:
            p=V((x,y,0))+Rz@V((sd*WX,wy,0));z=max(s.g(p.x+d[0],p.y+d[1]) for d in((0,0),(0,.10),(0,-.10)))+WR-.045;P.append(V((p.x,p.y,z)))
        fr,bk=(P[0]+P[3])/2,(P[2]+P[5])/2;l,r=(P[0]+P[1]+P[2])/3,(P[3]+P[4]+P[5])/3;yv=(bk-fr).normalized();xv=(l-r);xv=(xv-yv*xv.dot(yv)).normalized();zv=xv.cross(yv);c=sum(P,V())/6;M=Matrix((xv,yv,zv)).transposed().to_4x4();M.translation=c-zv*WR+(Rz@V((0,.02,0)));s.root.matrix_world=M;s.body.location=(0,0,0)
        for (e,o,sd,wy),p in zip(s.w,P):
            st=steer*(1 if wy<-.5 else -1 if wy>.5 else 0);e.matrix_world=Matrix.Translation(p)@(M.to_3x3()@Matrix.Rotation(st,3,'Z')).to_4x4();o.rotation_euler=(dist/WR,0,0)
        s._legs(M,P);s.P=P;return P
def ss(a,b,x):t=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return t*t*(3-2*t)
MCOL=['#94603f','#a06a47','#875538','#ab7650','#8d5a3c'];RCOL=['#7a4a33','#865239','#6e412d','#8f5b40']
def jc(c,g,j=.07):return tuple(np.array(hx(c))*(1+g.uniform(-j,j)))
class Mars:
    """terrain with memory: h(x,y) is the ground, press() pushes wheel tracks into the mesh. The watchers' cliff stands at y=+cliff."""
    def __init__(s,size=70,n=300,seed=3,cliff=26,fine=7,center=(0,0),rocks=150,clear=2.6):
        s.seed=seed;s.cliff=cliff;u=np.linspace(-1,1,n);k=fine/size;ax=size*(k*u+(1-k)*np.sign(u)*np.abs(u)**4);s.X,s.Y=np.meshgrid(ax+center[0],ax+center[1]);s.n=n;s.Z=np.array([[s.h(x,y) for x in s.X[0]] for y in s.Y[:,0]]);s.base=s.Z.copy();v=np.column_stack([s.X.ravel(),s.Y.ravel(),s.Z.ravel()]);g=random.Random(seed);f=[];c=[]
        for j in range(n-1):
            for i in range(n-1):a=j*n+i;f+=[(a,a+1,a+n+1),(a,a+n+1,a+n)] if(i+j)%2 else[(a,a+1,a+n),(a+1,a+n+1,a+n)]
        ct=v[np.array(f)].mean(1)
        for q in ct:c.append(jc(MCOL[int(abs(noise.noise(V(q*.13))*5+g.random()*1.6))%5],g))
        s.o=obj('mars',v,f,mat('marsg',None,rough=.95,bump=.25,bscale=3.5),c,0);s.rocks=[]
        for i in range(rocks):
            x,y=g.uniform(-size*.45,size*.45),g.uniform(-size*.5,(cliff or size)-.5);r=g.choice([.06,.09,.14,.22,.4,.8])*(.6+.8*g.random())
            if cliff and y>cliff-7 and abs(x)<3.2:continue
            if abs(x)<clear or(r>.3 and math.hypot(x,y)<9):continue
            s.rocks.append(ico(r,1,RCOL[i%4],mat('rockm',None,rough=.9,bump=.3,bscale=6),(x,y,s.h(x,y)+r*.25),(1.1,.9,.72),noise_=.55,seed=i,rot=(0,0,i)))
    def h(s,x,y):
        q=.55*noise.noise(V((x*.10,y*.10,s.seed)))+.16*noise.noise(V((x*.42,y*.42,s.seed+5)))+.045*noise.noise(V((x*1.7,y*1.7,9)))
        far=float(ss(30,60,math.hypot(x,y)))*(6+7*noise.noise(V((x*.03,y*.03,11))));w=1
        if s.cliff:w=float(ss(9,4,math.hypot(x*.9,y-s.cliff+1)));q=q*(1-w)+.02*noise.noise(V((x,y,4)))*w
        return q+far+(float(ss(s.cliff-3.5,s.cliff+.5,y))*1.1*float(ss(2.4,5,abs(x))) if s.cliff else 0)
    def press(s,pts,r=.17,depth=.06):
        "sink the sand under each wheel and raise a small lip beside it"
        for p in pts:
            d=np.hypot(s.X-p[0],s.Y-p[1]);m=d<r*2.2
            if m.any():tgt=s.base[m]-depth*np.exp(-(d[m]/r)**4)+.45*depth*np.exp(-((d[m]-r*1.5)/(r*.35))**2);s.Z[m]=np.where(d[m]<r*1.15,np.minimum(s.Z[m],tgt),np.where(s.Z[m]<s.base[m]-.008,s.Z[m],np.maximum(s.Z[m],tgt)))
    def refresh(s):s.o.data.vertices.foreach_set('co',np.column_stack([s.X.ravel(),s.Y.ravel(),s.Z.ravel()]).ravel());s.o.data.update()
class Door:
    """The cliff, and a doorway made out of the cliff's own rock. Shut, there is nothing to see: the plates ARE the wall,
    with the same corners and colours as the rock around them. set(1) slides them apart, set(0) puts the mountain back."""
    def __init__(s,mars,x=0,w=3.1,h=4.3,seed=5,width=90,height=34):
        s.m=mars;s.x=x;s.w,s.h=w,h;g=random.Random(seed);C_=mars.cliff;s.gz=gz=mars.h(x,C_-1);cx=[0];st=.36
        while cx[-1]<width/2:cx.append(cx[-1]+st*(1 if cx[-1]<5 else 1+(cx[-1]-5)*.12))
        cx=[-q for q in cx[:0:-1]]+cx;cz=[-1.2]
        while cz[-1]<height:cz.append(cz[-1]+st*(1 if cz[-1]<6 else 1+(cz[-1]-6)*.10))
        nx,nz=len(cx),len(cz);P=[]
        def f(X,z):
            r=.34*z*.34+2.2*noise.noise(V((X*.07,z*.03,seed)))*min(1,abs(X)/6)+.75*noise.noise(V((X*.24,z*.12,seed+2)))+.30*noise.noise(V((X*.8,z*.55,seed+4)));lg=z*.42+.8*noise.noise(V((X*.1,0,3)));return r+.55*(math.floor(lg)+float(ss(.62,.98,lg-math.floor(lg))))*.75-.15*z*.42*2+.10*max(0,abs(X)-8)*-.5
        for j,z in enumerate(cz):
            for i,X in enumerate(cx):d=st*.24 if 0<i<nx-1 and 0<j else 0;k=1 if abs(X)<5 else 1+(abs(X)-5)*.12;X2=X+g.uniform(-d,d)*k;z2=z+g.uniform(-d,d)*k;P.append(V((x+X2,C_+f(X2,z2),gz+z2)))
        inside=lambda p:((p.x-x)/(w/2))**2+max(0,(p.z-gz-h*.52)/(h*.48))**2<1 and p.z>gz-.3
        F=[];c=[];M=mat('cliffm',None,rough=.95,bump=.25,bscale=2.5);s.pl=[];pg=random.Random(9)
        for j in range(nz-1):
            for i in range(nx-1):
                a=j*nx+i
                for t in([(a,a+1,a+nx+1),(a,a+nx+1,a+nx)] if(i+j)%2 else[(a,a+1,a+nx),(a+1,a+nx+1,a+nx)]):
                    q=[P[k] for k in t];m=sum(q,V())/3;col=jc(RCOL[int(abs(noise.noise(V((m.x*.12,m.z*.55,2)))*6+g.random()))%4],g,.08)
                    if inside(m):
                        n=(q[1]-q[0]).cross(q[2]-q[0]).normalized();n=n if n.y<0 else -n;o=obj('plate',[p-m for p in q]+[(p-m)*.86-n*.17 for p in q],[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)],M,[col]*5,0);o.location=m;s.pl.append((o,m,pg.random(),(m.x-x)/(w/2),(m.z-gz)/h))
                    else:F.append(t);c.append(col)
        s.o=obj('cliff',P,F,M,c,0);s.room()
    def room(s):
        "what is behind: a lit throat into the mountain"
        x,y,z=s.x,s.m.cliff+.2,s.gz;W=mat('oorinwall',None,rough=.4,metal=.4,coat=.2);s.lit=[]
        for k in range(7):
            yy=y+1.6+k*1.5;R_=1.62;arch=[(x+R_,yy,z)]+[(x+R_*C(a),yy,z+2.7+1.75*S(a)) for a in np.linspace(0,PI,11)]+[(x-R_,yy,z)]
            for a,b in zip(arch,arch[1:]):beam(a,b,.26,.34,'#2a2f4a',W,.02)
            m=mat('ol%d'%k,'#8fd8ff',emit='#6fc8ff',es=0);s.lit.append(m);tube([V((x+(p[0]-x)*.88,yy+.4,z+(p[2]-z)*.95)) for p in arch],.028,5,'#8fd8ff',m)
        loft([[(x+1.95*C(a),yy,z+(2.7+2.0*S(a))) for a in np.linspace(0,PI,14)]+[(x-1.95,yy,z-.1),(x+1.95,yy,z-.1)] for yy in(y+1.0,y+13)],'#1c2036',W,cap=False);box(3.8,13,.1,'#23283f',(x,y+7,z-.02),m=W,bev=.01);box(3.9,.1,5,'#1c2036',(x,y+13,z+2.3),m=W,bev=0);s.light=[point((x,y+2.4+3.4*k,z+3.4),0,'#8fd0ff',.3) for k in range(3)]
    def set(s,t):
        "0 shut (invisible) .. 1 open"
        for o,c,r,dx,dz in s.pl:
            a=.30*abs(dx)+.25*r;q=float(ss(a*.7,a*.7+.60,t));sd=1 if dx>=0 else -1;o.location=c+V((sd*(1.05-abs(dx))*s.w*.62*q+sd*.25*q,-.32*math.sin(PI*min(1,q*1.35)) if q<.74 else 0,.10*S(r*9)*math.sin(PI*q)))+V((0,.75*float(ss(.45,1,q)),0));o.rotation_euler=(math.sin(PI*q)*(r-.5)*1.3,sd*q*1.2,math.sin(PI*q)*dx*.8);k=1-.55*float(ss(.6,1,q));o.scale=(k,)*3;o.hide_render=q>.995
        for i,m in enumerate(s.lit):[setattr(n.inputs['Emission Strength'],'default_value',9*float(ss(.15+.05*i,.6+.05*i,t))) for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED']
        for l in s.light:l.data.energy=190*float(ss(.1,.7,t))
