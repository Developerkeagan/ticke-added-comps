"""ships.py - the Skarn war fleet. Noses point to -Y."""
from sb import *
from sb import _m
HULL='#4a1c1a';DK='#1c161b';MID='#2e2026';GO='#c07a24'
def M_():return mat('shiphull',None,rough=.42,metal=.75,wear=.28,vary=.08)
def T_():return mat('shipgold',None,rough=.3,metal=1,wear=.2)
def FIRE(s=7):return glow('#ff5512',s)
def greeble(o,n=200,s=.12,cols=(DK,MID,HULL,'#5a4038'),seed=1,win=.12,h=.35,wins=.22):
    "small raised panels, vents and lit windows scattered on the faces, lined up with each face"
    apply(o);me=o.data;g=random.Random(seed);A=[p.area for p in me.polygons];vs=[];fs=[];cs=[];wv=[];wf=[];mw=o.matrix_world
    for p in g.choices(list(me.polygons),A,k=n):
        nn=p.normal.copy();e=me.edges[me.loops[p.loop_indices[max(range(len(p.loop_indices)),key=lambda q:(me.vertices[me.loops[p.loop_indices[q]].vertex_index].co-me.vertices[me.loops[p.loop_indices[(q+1)%len(p.loop_indices)]].vertex_index].co).length)]].edge_index]
        x=(me.vertices[e.vertices[1]].co-me.vertices[e.vertices[0]].co).normalized();y=nn.cross(x);V3=[me.vertices[i].co for i in p.vertices];w=[g.random()+.35 for _ in V3];c=sum((v*q for v,q in zip(V3,w)),V())/sum(w);lim=math.sqrt(p.area)*.42
        if g.random()<win:
            a,b=s*wins*.16,s*wins*.5
            for k in range(g.randint(2,6)):
                q=c+x*(k*s*.2);
                if (q-p.center).length>lim*1.3:break
                j=len(wv);wv+=[q+nn*.006*s+x*a*i+y*b*t for i,t in((-1,-1),(1,-1),(1,1),(-1,1))];wf.append((j,j+1,j+2,j+3))
            continue
        a,b,t=min(lim,s*g.uniform(.4,1.7)),min(lim,s*g.uniform(.2,.7)),s*h*g.uniform(.3,1);j=len(vs);vs+=[c-nn*s*.05+x*a*i+y*b*k for i,k in((-1,-1),(1,-1),(1,1),(-1,1))]+[c+nn*t+x*a*.82*i+y*b*.78*k for i,k in((-1,-1),(1,-1),(1,1),(-1,1))];fs+=[(j+4,j+5,j+6,j+7)]+[(j+i,j+(i+1)%4,j+4+(i+1)%4,j+4+i) for i in range(4)];cs+=[g.choice(cols)]*5
    out=[]
    if vs:out.append(obj('gre',vs,fs,M_(),cs,.06))
    if wv:out.append(obj('win',wv,wf,glow('#ffb060',5)))
    for q in out:q.matrix_world=mw
    return out
def seg(a,b,w0,w1,h0,h1,col=HULL,up=(0,0,1),bev=.03,n=8,sq=.75):
    "armoured limb segment: rounded-square section, swollen toward the joint"
    a,b=V(a),V(b);d=(b-a).normalized();x=d.cross(V(up)).normalized();z=x.cross(d);R_=[]
    for t,k in((0,.72),(.08,1.0),(.45,.97),(.9,.90),(1,.66)):
        p=a.lerp(b,t);w,h=lerp(w0,w1,t)*k,lerp(h0,h1,t)*k;r=[]
        for j in range(n):q=(j+.5)/n*2*PI;c,s=C(q),S(q);r.append(p+x*(w/2*math.copysign(abs(c)**sq,c)*1.1)+z*(h/2*math.copysign(abs(s)**sq,s)*1.1))
        R_.append(r)
    return loft(R_,lambda i,j:DK if i in(0,3) else col if j%3 else MID,M_(),bev=bev)
def engine(p,d,r,depth=.6,s=9):
    p,d=V(p),V(d).normalized();o=[]
    o.append(cyl(p,p+d*r*depth*2,r,r*1.22,14,DK,M_(),cap=False));k=o[-1].modifiers.new('s','SOLIDIFY');k.thickness=r*.14
    o.append(cyl(p+d*r*depth*1.75,p+d*r*depth*2.05,r*1.27,r*1.24,14,GO,T_(),cap=False));k=o[-1].modifiers.new('s','SOLIDIFY');k.thickness=r*.12
    o.append(cyl(p+d*r*depth*.4,p+d*r*depth*.5,r*.95,r*.9,14,'#ff5512',FIRE(s)));o.append(cyl(p+d*r*depth*.5,p+d*r*depth*.6,r*.5,r*.4,14,'#ffc070',glow('#ffb45a',s*1.8)))
    for i in range(6):a=i*PI/3;q=V((0,0,1)).rotation_difference(d);f=q@V((C(a),S(a),0));o.append(beam(p+d*r*depth*1.2+f*r*.1,p+d*r*depth*1.2+f*r*1.02,r*.10,r*.10,DK,M_(),r*.01,up=d))
    m=bpy.data.materials.new('plume')
    try:m.use_nodes=True
    except Exception:pass
    t=m.node_tree;b=[n for n in t.nodes if n.type=='BSDF_PRINCIPLED'][0];ou=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0];t.nodes.remove(b);a=t.nodes.new('ShaderNodeAttribute');a.attribute_name='Col';e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*hx('#ff6420'),1);tr=t.nodes.new('ShaderNodeBsdfTransparent');mx=t.nodes.new('ShaderNodeMixShader');mu=t.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=.38;lw=t.nodes.new('ShaderNodeLayerWeight');iv=t.nodes.new('ShaderNodeMath');iv.operation='SUBTRACT';iv.inputs[0].default_value=1;m2=t.nodes.new('ShaderNodeMath');m2.operation='MULTIPLY';t.links.new(lw.outputs['Facing'],iv.inputs[1]);t.links.new(iv.outputs[0],m2.inputs[0]);t.links.new(a.outputs['Fac'],m2.inputs[1]);t.links.new(m2.outputs[0],mu.inputs[0]);t.links.new(mu.outputs[0],mx.inputs[0]);t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(e.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],ou.inputs[0]);e.inputs[1].default_value=2.2
    q=V((0,0,1)).rotation_difference(d);L=12;rg=[[p+d*r*(depth+k*.95)+q@V((r*lerp(.85,.05,k/L)*C(2*PI*j/16),r*lerp(.85,.05,k/L)*S(2*PI*j/16),0)) for j in range(16)] for k in range(L+1)];pl=loft(rg,lambda i,j:(((1-i/L)**1.6),)*3,m,cap=False,jit=0);pl.data.polygons.foreach_set('use_smooth',[True]*len(pl.data.polygons));o.append(pl);return o
def spike(a,b,r,col=GO):return tube([a,V(a).lerp(V(b),.5),b],r,6,col,T_(),taper=lambda t:1-.94*t)
def closedhand(open_=0.25):
    """The great warship: a mile-long armoured fist. The fingers open to let the fighters out."""
    P=[];palm=loft([[( w*x,y,h*z+c) for x,z in((-1,-.35),(-.86,-.9),(-.3,-1),(.3,-1),(.86,-.9),(1,-.35),(1,.35),(.80,.88),(.28,1),(-.28,1),(-.80,.88),(-1,.35))] for y,w,h,c in((9.5,1.6,1.3,0),(8.4,2.3,1.8,0),(5.6,2.5,1.9,0),(4.8,3.0,2.1,.1),(1.8,4.1,2.2,.25),(-2.2,4.7,2.05,.3),(-3.6,4.4,1.6,.2))],lambda i,j:DK if i in(0,2) else HULL if (i*5+j)%4 else MID,M_(),bev=.09);P.append(palm);P+=greeble(palm,520,.34,seed=1)
    for k in range(4):
        x=(k-1.5)*2.25;L=[3.9,4.7,4.9,4.1][k];q=-.15+open_*.35;p=V((x,-3.3,.75-.12*abs(k-1.5)));yaw=(k-1.5)*(.03+.13*open_)
        for j,(f,w) in enumerate(((1,1.95),(.78,1.8),(.62,1.6))):
            e=p+V((S(yaw)*C(q),-C(yaw)*C(q),S(q)))*L*f;s_=seg(p,e,w,w*.92,1.75-.2*j,1.5-.2*j,HULL,bev=.07);P.append(s_);P+=greeble(s_,90,.26,seed=10*k+j)
            d=(e-p).normalized();up=V((1,0,0)).cross(d).normalized()*-1;up=up if up.z>0 or j>1 else -up
            c=p+up*.15;P.append(cyl(c-V((w*.56,0,0)),c+V((w*.56,0,0)),.86-.10*j,None,12,DK,M_(),bev=.05));P+=[cyl(c+V((s*w*.55,0,0)),c+V((s*w*.63,0,0)),.52-.06*j,.44-.06*j,10,GO,T_(),bev=.03) for s in(1,-1)]
            P.append(hull([c+up*(1.0-.1*j)+V((a*w*.42,0,0))+d*b for a in(-1,1) for b in(-.55,.75)]+[c+up*(1.42-.12*j)+V((a*w*.20,0,0))+d*b for a in(-1,1) for b in(-.2,.45)],GO,T_(),.04));P.append(box(w*.10,L*f*.5,.10,loc=p.lerp(e,.6)+up*(.80-.1*j),rot=((e-p).to_track_quat('-Y','Z').to_euler()),m=FIRE(5),bev=0))
            p=e;q-=lerp(1.35,.42,open_)*(1 if j==0 else .92)
        d=(p-(e-V((0,0,0))));dd=V((S(yaw)*C(q+.4),-C(q+.4),S(q+.4)));P.append(spike(e,e+dd*1.8,.42))
    # thumb
    p=V((4.1,1.0,-.3));T=[p,p+V((2.2,-2.3,-.9)),p+V((2.1-1.2*(1-open_),-5.4,-1.8)),p+V((.9-1.6*(1-open_),-7.6,-2.2))]
    for j in range(3):s_=seg(T[j],T[j+1],2.0-.3*j,1.7-.3*j,1.8-.25*j,1.5-.25*j,HULL,bev=.07);P.append(s_);P+=greeble(s_,90,.26,seed=70+j);P.append(ico(1.02-.15*j,1,DK,M_(),T[j]))
    P.append(spike(T[3],T[3]+V((-.4,-1.6,-.1)),.42))
    # inside the fist: hangar fire
    P.append(box(6.6,.1,1.5,loc=(0,-3.62,.1),m=FIRE(4),bev=0));P.append(point((0,-6,-.6),1500,'#ff5a1a',1))
    # wrist: rings, tower, engines
    for y in(8.0,6.7,5.4):w=2.42+.05*(8-y);P.append(loft([[(w*k*C(a)*1.06,y+dy,1.95*k*S(a)) for a in np.linspace(0,2*PI,18,endpoint=False)] for dy,k in((.28,.98),(.18,1.08),(-.18,1.08),(-.28,.98))],lambda i,j:GO if j%3==0 else DK,T_(),cap=False,bev=.03))
    t=loft([[(x*w,y*l+2.4,z) for x,y in((-1,.7),(-.6,1),(.6,1),(1,.7),(.7,-.8),(0,-1.2),(-.7,-.8))] for z,w,l in((2.1,1.5,2.0),(3.2,1.05,1.5),(3.5,1.25,1.65),(4.1,1.0,1.3),(5.2,.25,.4))],lambda i,j:GO if i==1 else MID if j%2 else HULL,M_(),bev=.05);P.append(t);P+=greeble(t,90,.2,seed=5,win=.4);P.append(box(1.6,.06,.22,loc=(0,.62,3.75),m=glow('#ffb060',7),bev=0))
    for s in(1,-1):P.append(tube(curve([(s*.7,2.9,4.6),(s*1.9,3.4,5.6),(s*2.2,2.2,7.1)],6),.30,6,GO,T_(),taper=lambda t:1-.93*t));P.append(tube(curve([(s*4.2,2.5,.7),(s*6.0,4.2,1.4),(s*6.6,7.4,1.0)],6),.62,6,HULL,M_(),taper=lambda t:1-.92*t))
    for x,z,r in((0,.0,.95),(1.35,.45,.55),(-1.35,.45,.55),(1.2,-.75,.5),(-1.2,-.75,.5)):P+=engine((x,9.2,z),(0,1,0),r,s=10)
    return P
def talon():
    """One-pilot fighter: a hunting claw."""
    P=[];b=loft([[(x*w,y,z*h+c) for x,z in((-1,0),(-.55,-.8),(.55,-.8),(1,0),(.5,.75),(0,1),(-.5,.75))] for y,w,h,c in((2.6,.35,.30,.05),(1.9,.62,.5,.05),(.4,.72,.58,.08),(-1.2,.52,.44,.02),(-2.8,.20,.17,-.08),(-3.6,.03,.03,-.14))],lambda i,j:DK if i==0 else HULL if j%2 else MID,M_(),bev=.025);P.append(b);P+=greeble(b,120,.10,seed=2,win=0)
    P.append(hull([(x*.34,y,z) for x,y,z in((-1,.4,.52),(1,.4,.52),(-.9,-.9,.36),(.9,-.9,.36),(0,-1.75,.24),(0,.35,.88),(0,-.55,.74),(-.6,.2,.78),(.6,.2,.78))],'#200a08',mat('canopy',None,rough=.05,coat=1,emit='#ff5a18',es=.35),.015));P+=[tube([(s*.36,.42,.53),(s*.33,-.9,.38),(0,-1.80,.24)],.03,5,GO,T_()) for s in(1,-1)]
    for s in(1,-1):
        A=curve([(s*.55,1.3,.05),(s*1.7,1.5,.55),(s*2.5,.2,.55),(s*2.45,-1.9,.0),(s*1.75,-3.9,-.55)],5);n=len(A);rg=[]
        for i,p in enumerate(A):
            t=i/(n-1);d=(A[min(i+1,n-1)]-A[max(i-1,0)]).normalized();x=d.cross(V((0,0,1))).normalized();z=x.cross(d);w=.62*(1-t)**.6+.03;h=.17*(1-t)**.5+.02;rg.append([p+x*w*a+z*h*b_ for a,b_ in((-1,0),(-.4,.8),(.4,1),(1,.1),(.4,-1),(-.4,-.8))])
        w=loft(rg,lambda i,j:GO if i>n*.72 else DK if j in(2,3) else HULL,M_(),bev=.012);P.append(w);P+=greeble(w,50,.09,seed=6,win=0,h=.25)
        for k in range(4):p=A[4+k*3];P.append(spike(p+V((s*.1,0,.05)),p+V((s*(.75-.1*k),.55,.30)),.075))
        P.append(tube([p+V((0,0,.17)) for p in A[3:15]],.028,5,'#ff5512',FIRE(6)));P.append(cyl((s*.62,-.4,-.32),(s*.62,-3.0,-.32),.085,.06,8,DK,M_(),bev=.01));P.append(cyl((s*.62,-2.9,-.32),(s*.62,-3.06,-.32),.095,.09,8,GO,T_()));P.append(seg((s*.55,.7,-.25),(s*.62,-.6,-.32),.34,.24,.34,.24,MID,bev=.02));P+=engine((s*.42,2.3,.05),(0,1,0),.27,s=11)
    P.append(hull([(-.05,1.0,.6),(.05,1.0,.6),(-.05,2.5,.4),(.05,2.5,.4),(0,2.9,1.75),(0,2.2,1.55)],GO,T_(),.015));return P
def hornbreaker():
    """Siege ship: a spinal cannon between two horns, built to crack worlds."""
    P=[];sp=loft([[(x*w,y,z*h) for x,z in((-1,-.4),(-.5,-1),(.5,-1),(1,-.4),(1,.4),(.5,1),(-.5,1),(-1,.4))] for y,w,h in((9,.7,.8),(8,1.5,1.5),(4.5,1.9,1.8),(3,1.3,1.35),(-3,1.05,1.1),(-6,.8,.8))],lambda i,j:DK if i==0 else HULL if (i+j)%3 else MID,M_(),bev=.05);P.append(sp);P+=greeble(sp,320,.24,seed=3,win=.2)
    P.append(cyl((0,-5.5,0),(0,-13.5,0),.52,.42,12,DK,M_()));P.append(cyl((0,-13.3,0),(0,-13.9,0),.62,.70,12,GO,T_(),cap=False,bev=.03));P[-1].modifiers.new('s','SOLIDIFY').thickness=.16;P.append(cyl((0,-13.45,0),(0,-13.55,0),.44,.44,12,'#ff7a30',FIRE(14)))
    for k in range(7):y=-6.3-k*1.0;r_=.98-.05*k;P.append(loft([[(r_*q*C(a),y+dy,r_*q*S(a)) for a in np.linspace(0,2*PI,12,endpoint=False)] for dy,q in((.24,.8),(.16,1),(-.16,1),(-.24,.8))],lambda i,j:GO if j%4==0 else HULL,M_(),bev=.02));P.append(cyl((0,y-.36,0),(0,y-.60,0),.60,.60,12,'#ff5512',FIRE(5)))
    for k in range(9):
        y=6.8-k*1.35;h=2.9*S((k+1.2)/10.5*PI)+.7
        for s in(1,-1):A=curve([(s*.9,y,.6),(s*(1.4+h*.55),y+.4,.9+h*.30),(s*(1.2+h*.62),y-.5,-h*.55),(s*(.7+h*.2),y-1.2,-h*.95)],4);P.append(tube(A,.30,6,lambda i,j:GO if i>10 else HULL if j%2 else MID,M_(),taper=lambda t:1.1-1.0*t))
        P.append(spike((0,y,1.2),(0,y+1.1,1.8+h*.42),.24))
    for s in(1,-1):A=curve([(s*1.2,2.5,.9),(s*3.9,.6,1.7),(s*4.7,-4.5,1.9),(s*3.6,-9.6,1.3),(s*2.1,-12.8,.7)],7);P.append(tube(A,.85,9,lambda i,j:GO if i>21 else DK if i%5==0 else HULL,M_(),taper=lambda t:(1-.93*t**1.4)));P+=greeble(P[-1],100,.20,seed=9,win=.1);P.append(tube([p+V((-s*.0,0,.80*(1-.93*(i/20)**1.4))) for i,p in enumerate(A[2:18])],.05,5,'#ff5512',FIRE(5)))
    t=loft([[(x*w,y*l+5.6,z) for x,y in((-1,.8),(1,.8),(1,-.6),(0,-1.3),(-1,-.6))] for z,w,l in((1.6,1.1,1.8),(2.7,.8,1.4),(2.95,1.0,1.55),(3.6,.7,1.1),(4.4,.15,.3))],lambda i,j:GO if i==1 else MID,M_(),bev=.04);P.append(t);P+=greeble(t,60,.16,seed=5,win=.5)
    for x,z,r in((0,0,.62),(.95,.5,.40),(-.95,.5,.40),(.95,-.55,.40),(-.95,-.55,.40)):P+=engine((x,8.7,z),(0,1,0),r,s=11)
    return P
def broodbarge():
    """Troop lander: an armoured beetle that sets down on four legs and drops its jaw."""
    P=[];sc=lambda y,w,h,c:[(w*C(a),y,c+(h*S(a) if S(a)>0 else .42*h*S(a))) for a in np.linspace(0,2*PI,16,endpoint=False)];b=loft([sc(*q) for q in((4.6,1.2,.8,0),(3.8,2.5,1.7,0),(1.2,3.4,2.4,0),(-1.8,3.1,2.1,0),(-3.4,2.3,1.5,-.05),(-4.1,1.6,.9,-.1))],lambda i,j:MID if j>8 else DK if i==0 else '#331517',M_(),bev=.05);P.append(b);P+=greeble(b,260,.24,seed=4,win=.18)
    for k in range(6):
        y=3.5-k*1.32;w=np.interp(y,[-4.1,-3.4,-1.8,1.2,3.8,4.6],[1.6,2.3,3.1,3.4,2.5,1.2])*1.05;h=np.interp(y,[-4.1,-3.4,-1.8,1.2,3.8,4.6],[.9,1.5,2.1,2.4,1.7,.8])*1.08;an=np.linspace(-.12,PI+.12,15)
        o=loft([[((w+d)*C(a),y+dy,(h+d)*S(a)) for a in an] for dy,d in((.75,-.02),(-.1,.16),(-.78,.30))],lambda i,j:HULL if j%2 else '#5a2420',M_(),cap=False,close=False);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.14;bevel(o,.03);P.append(o);o=loft([[((w+d)*C(a),y+dy,(h+d)*S(a)) for a in an] for dy,d in((-.70,.30),(-.86,.34))],GO,T_(),cap=False,close=False);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.16;P.append(o);P.append(spike((0,y-.4,h+.25),(0,y+.9,h+1.15),.24))
        for s in(1,-1):P.append(spike((s*(w+.1),y-.4,.35),(s*(w+1.0),y+.5,.25),.17))
    for s in(1,-1):
        for y,f in((2.2,1),(-2.2,-1)):
            hp,kn,ft=V((s*2.4,y,-.5)),V((s*4.7,y+f*.8,.5)),V((s*5.0,y+f*1.2,-3.0));P+=[seg(hp,kn,1.0,.8,.9,.75,HULL,bev=.04),seg(kn,ft,.8,.5,.75,.5,MID,bev=.04),ico(.62,1,DK,M_(),kn)];P.append(hull([kn+V(q) for q in((s*.1,-.4,.45),(s*.1,.4,.45),(s*.75,0,.2),(s*.3,0,1.1),(s*.6,0,-.5))],GO,T_(),.03));P.append(tube([hp+V((0,0,-.35)),kn.lerp(ft,.45)],.12,6,'#8a8f9a',mat('ram',None,rough=.2,metal=1)))
            for a in(-.7,0,.7):P.append(tube([ft+V((0,0,.25)),ft+V((s*C(a)*.7,S(a)*.8,.05)),ft+V((s*C(a)*1.15,S(a)*1.25,-.22))],.22,6,DK,M_(),taper=lambda t:1-.8*t))
    # jaw ramp + mandibles + eyes
    P.append(hull([(x*1.45,-3.7,z) for x in(-1,1) for z in(-.55,-.75)]+[(x*1.15,-7.0,z) for x in(-1,1) for z in(-2.95,-3.1)],MID,M_(),.04));P.append(box(2.3,.1,1.15,loc=(0,-4.02,-.02),m=FIRE(6),bev=0));P.append(area((0,-4.3,.1),(0,-8,-2.6),1.6,900,'#ff6a20'))
    for i in range(7):t=(i+.5)/7;P.append(box(2.2-.4*t,.10,.10,GO,loc=(0,lerp(-3.8,-6.9,t),lerp(-.52,-2.9,t)),m=T_(),bev=.01))
    for s in(1,-1):
        P.append(tube(curve([(s*1.6,-3.6,.1),(s*2.5,-5.3,.1),(s*1.9,-7.0,-.5),(s*1.0,-7.7,-.8)],6),.42,7,lambda i,j:GO if i>13 else HULL,M_(),taper=lambda t:1-.92*t))
        for k in range(3):P.append(ico(.24-.04*k,2,'#ff6a20',FIRE(9),(s*(.55+.52*k),-4.05+.28*k,.72+.07*k),(1.3,.6,.7)))
        P+=engine((s*1.0,4.3,.35),(0,1,0),.50,s=10)
    P+=engine((0,4.5,-.15),(0,1,0),.36,s=10);return P
BUILD=('closedhand','talon','hornbreaker','broodbarge')
