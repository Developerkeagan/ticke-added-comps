"""act.py - performers. Player: a person moved by a real recording, with a living face. Trooper: the exosuit, skinned to the same skeleton. Beast: an alien moved by its own skeleton."""
from sets import *
from mocap import *
UPRIGHT=[('41_10',a) for a in(5.2,6.6,5.9,7.4,5.5,7.0,6.2)]   # the stretch where the performer simply stands
class Player:
    "p=Player(who, clip, at, yaw, start). p(t, talk=0, **face) every frame. walk=False: feet stay, body acts"
    def __init__(s,H,clip,at=(0,0,0),yaw=0,start=0,seed=0,walk=True,loop=False,speed=1,**base):
        s.stance=None;s.H=who(H) if isinstance(H,str) else H
        if clip in('77_02','82_08','137_28'):clip,start=UPRIGHT[seed%len(UPRIGHT)];s.stance=seed+.4      # measured: these stay straight, nobody leans to one side
        s.c=load(clip);s.at=at;s.yaw=yaw;s.st=start;s.p=seed*3.1;s.walk=walk;s.loop=loop;s.sp=speed;s.b=base;s.look=None
    def __call__(s,t,talk=0,look=None,nod=0,**f):
        H=s.H;drive(H,s.c,max(0,t)*s.sp,yaw=s.yaw,at=s.at,walk=s.walk,loop=s.loop,start=s.st,stance=s.stance)
        if look is not None:s.gaze(look,nod)
        p=s.p;N=lambda a,b:noise.noise(V((t*a,p,b)));q=dict(s.b);q.update(f);c=(t+p)%3.7;q['eyeBlink']=max(q.get('eyeBlink',0),max(0,1-abs(c-.2)/.11),max(0,1-abs((t*.61+p)%5.3-.2)/.10))*(not q.pop('noblink',0))
        e=.35*N(.8,5);q['eyeLookOutLeft']=q['eyeLookInRight']=max(0,e);q['eyeLookOutRight']=q['eyeLookInLeft']=max(0,-e);q['browInnerUp']=q.get('browInnerUp',0)+.12*max(0,N(.6,7));q['noseSneer']=q.get('noseSneer',0)+.05*abs(N(.5,3))
        if talk:j=min(1,abs(N(4.6,1))*1.7+.22*max(0,math.sin(t*15+p)));q['jawOpen']=q.get('jawOpen',0)+.42*j*talk;q['mouthFunnel']=.55*max(0,N(3.9,2))*talk;q['mouthStretch']=.5*max(0,-N(3.9,2))*talk;q['mouthUpperUp']=.25*abs(N(4.2,9))*talk;q['browOuterUp']=.3*max(0,N(1.4,11))*talk
        else:q['mouthPress']=q.get('mouthPress',0)+.12*max(0,N(.4,8))
        H.face(**q);return s
    def gaze(s,at,k=0):
        "turn neck and head towards a point in the world, as far as a neck can go"
        H=s.H;M=H._pm('head');o=V(s.at)+M.translation;d=V(at)-o;d.normalize();f=H._pm('head').to_3x3()@H.rig.data.bones['head'].matrix_local.to_3x3().inverted()@V((0,-1,0));f.normalize();q=f.rotation_difference(d);ax,an=q.to_axis_angle();an=max(-1.05,min(1.05,an))
        for b,w in(('neck_01',.4),('head',.6)):M=H._pm(b);R=(Matrix.Rotation(an*w,3,ax)@M.to_3x3()).to_4x4();R.translation=M.translation;H._set(b,R)
    def grab(s,q,at,pole=(0,.6,-1),dirn=None,curl=.9):
        "hand on a thing in the world"
        s.H.hand(q,tuple(V(at)-V(s.at)),pole=pole,dirn=dirn);s.H.curl(q,curl,.5)
def skinned(o,H):
    "attach a finished sculpt to a skeleton that has been posed to match it: every point follows the nearest part of the body"
    from scipy.spatial import cKDTree
    B=[q for q in H.objs if q.name.startswith('body')][0];bn=[b.name for b in H.rig.data.bones];ix={n:i for i,n in enumerate(bn)};n=len(B.data.vertices);W=np.zeros((n,len(bn)));G={g.index:g.name for g in B.vertex_groups}
    for i,v in enumerate(B.data.vertices):
        for g in v.groups:
            if G[g.group] in ix:W[i,ix[G[g.group]]]=g.weight
    W/=np.maximum(W.sum(1,keepdims=True),1e-6);M=np.array([np.array(H._pm(b)@H.rig.data.bones[b].matrix_local.inverted()) for b in bn]);x=np.zeros(n*3);B.data.vertices.foreach_get('co',x);x=np.c_[x.reshape(-1,3),np.ones(n)];P=np.einsum('ij,jkl,il->ik',W,M,x)[:,:3]
    m=len(o.data.vertices);y=np.zeros(m*3);o.data.vertices.foreach_get('co',y);y=y.reshape(-1,3);d,j=cKDTree(P).query(y,k=8);w=1/(d+.01)**2;w/=w.sum(1,keepdims=True);U=(W[j]*w[...,None]).sum(1)
    # fingers stay one with the hand, toes with the foot: it is armour
    for a in bn:
        if a[:-5] in('index','middle','ring','pinky','thumb'):U[:,ix['hand_'+a[-1]]]+=U[:,ix[a]];U[:,ix[a]]=0
    # no part of a leg may follow the other leg, no hand the hip
    s=y[:,0]
    for q,sg in(('l',1),('r',-1)):
        for a in('thigh_','calf_','foot_','ball_'):I=sg*s<-.02;U[I,ix[a+('r' if q=='l' else 'l')]]+=U[I,ix[a+q]];U[I,ix[a+q]]=0
    # the rifle and both gauntlets are hard: each rides on its hand alone (places measured on the sculpt)
    z=y[:,2]
    for a,I in(('hand_r',((s<-.338)&(z>.63)&(z<1.04))|((s<-.28)&(z>.80)&(z<1.0))),('hand_l',(s>.338)&(z>.80)&(z<1.02))):U[I]=0;U[I,ix[a]]=1
    U[U.sum(1)<.02,ix['pelvis']]+=1;U/=U.sum(1,keepdims=True);A=np.einsum('ij,jkl->ikl',U,M);r=np.linalg.solve(A,np.c_[y,np.ones(m)][...,None])[:,:3,0];o.data.vertices.foreach_set('co',r.ravel());o.vertex_groups.clear()
    for k,b in enumerate(bn):
        I=np.where(U[:,k]>1e-3)[0]
        if len(I):
            g=o.vertex_groups.new(name=b)
            for i in I:g.add([int(i)],float(U[i,k]),'REPLACE')
    o.parent=H.rig;q=o.modifiers.new('rig','ARMATURE');q.object=H.rig;return o
def trooper():
    "the exosuit with a skeleton in it. Drive it like a person"
    o=exo();y=np.zeros(len(o.data.vertices)*3);o.data.vertices.foreach_get('co',y);y=y.reshape(-1,3);H=human(gender=1,muscle=.8,height=.72,prop=.9,wear=(),hair=None,brows=None,lashes=None,face=False,sub=0,name='trooper');k=H.rig.data.bones;f=[]
    for q,sg in(('l',1),('r',-1)):
        a=y[(y[:,2]<.12)&(sg*y[:,0]>0)];c=a.mean(0);H.foot(q,(c[0],k['foot_'+q].head_local.y+c[1]+.02,k['foot_'+q].head_local.z));z=y[(sg*y[:,0]>.24)&(y[:,2]>.72)&(y[:,2]<1.0)];h=z.mean(0) if len(z) else np.array([sg*.35,-.05,.85]);H.hand(q,(h[0],h[1],h[2]+.10),pole=(.5,1,-.3),dirn=(0,-.1,-1));f+=[c.round(2).tolist(),h.round(2).tolist()]
    print('SUIT feet and hands',f,'height',y[:,2].max().round(2),'body',round(H.h,2));skinned(o,H)
    for q in list(H.objs):bpy.data.objects.remove(q)
    H.objs=[o];return H
class Beast:
    "an alien with its own bones and its own recorded movement, played at its own pace"
    def __init__(s,i,h,loc=(0,0,0),rot=0,seed=0,pace=1,span=None):
        s.e=glb(i,h,rot=rot,loc=loc);a=[q for q in s.e.children_recursive if q.type=='ARMATURE'];s.a=a[0] if a else None;s.act=s.a.animation_data.action if s.a and s.a.animation_data else None;s.r=span or (tuple(s.act.frame_range) if s.act else (0,1));s.p=seed*17.3;s.k=pace
        if s.act:s.a.animation_data.action_slot=s.act.slots[0] if hasattr(s.act,'slots') and s.act.slots else None
    def __call__(s,t,k=1):
        "every beast has its own clock: strips are offset in time"
        if not s.act:return
        n=s.r[1]-s.r[0];u=(t*24*s.k*k+s.p)%(2*n);f=s.r[0]+(u if u<n else 2*n-u);from bpy_extras import anim_utils
        s.f=f;fc=getattr(s,'fc',None)
        if fc is None:
            cb=anim_utils.action_get_channelbag_for_slot(s.act,s.act.slots[0]);s.fc=fc=[(c,c.data_path,c.array_index) for c in cb.fcurves];s.a.animation_data_clear();s.D={}
        for c,d,i in fc:s.D.setdefault(d,{})[i]=c.evaluate(f)
        for d,v in s.D.items():
            p,_,a=d.rpartition('.')
            try:tg=s.a.path_resolve(p) if p else s.a
            except ValueError:continue
            x=list(getattr(tg,a));[x.__setitem__(i,q) for i,q in v.items()];setattr(tg,a,x)
# ---------- helmets, ranks, fire and falling ash
SUIT=[('matcreator_mc-skinsuit_2022',dict(tint='#2c2f2a',sat=0,val=2.2)),('matcreator_mc-scifi-armor_jupiter7',dict(tint='#4a5046',sat=.2,val=.9))]
class Helmet:
    "a space helmet with the visor up, riding on the head: shell, rim, two small lamps inside. No glass: it only softens the face"
    def __init__(s,H,k=1):
        s.H=H;b=H.rig.data.bones['head'];s.rest=b.matrix_local.inverted();c=V((0,b.head_local.y-.035*k,b.head_local.z+.052*k));s.c=c;K=pbr('hshell','#3c4238',.38,.7,.55,'#a8a89a',scale=9,bump=.2);R=pbr('hrim','#a84a12',.45,.35,.12,'#c89868',scale=9);r=.158*k;O=[]
        o=sphere(r,K,(0,0,0),256,'hshell');bm=bmesh.new();bm.from_mesh(o.data);w=lambda p:(p.y<-.02*k and (p.x/(.131*k))**2+((p.z-.006*k)/(.123*k))**2<1) or p.z<-.125*k;bmesh.ops.delete(bm,geom=[v for v in bm.verts if w(v.co)],context='VERTS');bm.to_mesh(o.data);bm.free();q=o.modifiers.new('s','SOLIDIFY');q.thickness=.011;q.offset=1;O.append(o)
        Q=clothm('hliner','#b8a890');o=sphere(r*.972,Q,(0,0,0),96,'hliner');bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.y<.012*k or v.co.z<-.11*k],context='VERTS');bm.to_mesh(o.data);bm.free();O.append(o)
        A=np.linspace(0,2*PI,129);f=lambda a,g=1:V((.131*k*g*C(a),0,.006*k+.123*k*g*S(a)));P=[]
        for a in A:p=f(a);p.y=-math.sqrt(max(1e-6,r*r-p.x**2-p.z**2))-.002;P.append(tuple(p))
        O.append(tube(P,.0145,28,'#fff',R))
        O.append(tube([(.112*k*C(a),.02*k+.118*k*S(a),-.128*k) for a in A],.017,24,'#fff',R));O.append(tube([(.118*k*C(a),.02*k+.124*k*S(a),-.152*k) for a in A],.013,24,'#fff',K))
        for x in(-1,1):O.append(cyl((x*r*.98,0,0),(x*(r+.030*k),0,0),.040*k,.034*k,64,'#444',R))
        s.L=[]
        for x,col in((-1,'#ffe6c4'),(1,'#a8d4ff')):l=area((x*.085*k,-.130*k,.075*k),(0,-.05*k,-.01*k),.07,42 if x<0 else 24,col);s.L.append(l);O.append(l)
        s.O=[(o,o.matrix_world.copy() if o.type=='LIGHT' else Matrix(o.matrix_basis)) for o in O]
    def __call__(s):
        s.H.PM={};M=Matrix.Translation(s.H.rig.location)@s.H.rig.rotation_euler.to_matrix().to_4x4()@s.H._pm('head')@s.rest@Matrix.Translation(s.c)
        for o,b in s.O:o.matrix_world=M@b
class Ranks:
    "soldiers in step, all from one recording of real men marching. A few share each body, everyone a hair early or late. odd=(row,col): the one who is out of step"
    def __init__(s,rows,cols,y0,clip='104_02',start=.6,dx=1.45,dy=1.75,yaw=PI,odd=None,seed=2,x0=0):
        s.c=load(clip);s.st=start;s.yaw=yaw;g=np.random.default_rng(seed);s.T=[trooper()];o=s.T[0].objs[0];s.src=o;o.hide_render=False;s.off=[0,.025,-.03]+([.56] if odd else []);s.M=[o.data.copy() for _ in s.off];s.O=[];s.o=o
        for m in s.M:
            q=bpy.data.objects.new('r',m);
        for r in range(rows):
            for c in range(cols):
                k=3 if odd==(r,c) else int(g.integers(3));q=link(bpy.data.objects.new('sol',s.M[k]));q.location=(x0+(c-(cols-1)/2)*dx+g.uniform(-.03,.03),y0-r*dy+g.uniform(-.04,.04),0);q.scale=(1,1,1) if k<3 else (.95,)*3;s.O.append(q)
                if k==3:s.odd=q
        o.hide_render=True      # never move it: its bones would stretch it
    def __call__(s,t):
        H=s.T[0]
        for m,d in zip(s.M,s.off):
            drive(H,s.c,t+d if 1 else 0,yaw=s.yaw,start=s.st);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();e=s.o.evaluated_get(dg);n=len(e.data.vertices);v=np.zeros(n*3,np.float32);e.data.vertices.foreach_get('co',v);v=v.reshape(-1,3);v=v@np.array(s.o.matrix_basis.to_3x3(),np.float32).T;m.vertices.foreach_set('co',v.ravel());m.update()
        s.o.hide_render=True
class Plume:
    "burning stuff trailing from a moving point: src(t) -> where it is. fire=1 flame that turns to smoke, 0 smoke only"
    def __init__(s,B,src,n=40,r=1,life=3,drift=(0,0,.4),fire=1,spread=.4,seed=1,grow=2.2,bright=1):
        s.src=src;s.r=r;s.L=life;s.d=V(drift);s.f=fire;s.g=grow;s.b=bright;g=np.random.default_rng(seed);s.O=[]
        for i in range(n):o=link(bpy.data.objects.new('pl',B.me));o.visible_shadow=False;s.O.append((o,(i+g.random()*.6)/n,V(g.normal(0,1,3))*spread,g.uniform(0,6,3),g.uniform(.7,1.3)))
    def __call__(s,t,on=1):
        for o,q,j,e,k in s.O:
            u=(t/s.L+q)%1;b=t-u*s.L;p=V(s.src(b))+j*s.r*(.4+1.3*u)+s.d*(u*s.L);o.location=p;o.scale=(max(.001,s.r*k*(.45+s.g*u)*on),)*3;o.rotation_euler=(e[0]+u*.6,e[1],e[2]+u*.4);w=(u*1.0 if s.f else .55+.45*u);o.color=(w,ss(.35,1,u),0,s.b*(1.9*(1-u)**1.6 if s.f else .02));o.hide_render=bool(on<=.01)
def ash(n=240,box_=(9,9,5),c=(0,0,2.4),seed=4,col='#8a8480',r=.006,wind=(.25,.1),v=.45,glow_=0):
    "flakes coming down out of the sky, each tumbling its own way"
    g=np.random.default_rng(seed);m=mat('ash',col,rough=1) if not glow_ else em('ashg',col,glow_);me=bpy.data.meshes.new('ash');me.from_pydata([(-1,-.6,0),(.8,-.9,.2),(1,.7,-.1),(-.5,1,.15)],[],[(0,1,2,3)]);me.materials.append(m);O=[(link(bpy.data.objects.new('a',me)),g.random(3),g.random(4)) for _ in range(n)]
    for o,_,q in O:o.scale=(r*(.4+1.5*q[0]**2),)*3
    def up(t):
        for o,p,q in O:
            z=(p[2]*box_[2]-t*v*(.6+.7*q[1]))%box_[2];x=(p[0]*box_[0]+t*wind[0]+.18*math.sin(t*1.1+q[2]*9))%box_[0];y=(p[1]*box_[1]+t*wind[1]+.18*math.sin(t*.9+q[3]*9))%box_[1];o.location=V(c)+V((x-box_[0]/2,y-box_[1]/2,z-box_[2]/2));o.rotation_euler=(t*2*q[0]+q[1]*6,t*1.6*q[2],q[3]*6+t)
    return up
class Pilot:
    "the old Skarn at the wheel: his own skeleton, both hands on the rim"
    def __init__(s,loc=(0,0,0),rot=0,h=2.45):
        s.e=glb('9975d04c',h,loc=loc,rot=rot);s.a=[q for q in s.e.children_recursive if q.type=='ARMATURE'][0];s.B=s.a.pose.bones
        for o in kids(s.e):
            for m in o.data.materials:m and regrade_m(m,sat=.7,val=.8,tint='#b8a8a0',rough=.45)
        A=s.a.animation_data.action if s.a.animation_data else None
        if A:s.a.animation_data_clear()
        s.r={b.name:(b.rotation_mode,b.matrix_basis.copy()) for b in s.B}
    def bone(s,n):return [b for b in s.B if b.name.startswith(n)][0]
    def bend(s,n,yaw=0,pitch=0,roll=0):
        b=s.bone(n);R=(Matrix.Rotation(yaw,3,'Z')@Matrix.Rotation(pitch,3,'X')@Matrix.Rotation(roll,3,'Y'));W=(s.a.matrix_world@b.bone.matrix_local).to_3x3().normalized();m=s.r[b.name][1].copy();L=(W.inverted()@R@W).to_4x4();b.matrix_basis=m@L
    def __call__(s,t,grips,strain=0,look=0,nod=0,mouth=0):
        N=lambda a,k:noise.noise(V((t*a,k,0)));s.bend('b_Spine_Middle02',pitch=.05*math.sin(t*1.7)+.10*strain*(1+.4*N(5,1)),roll=.14*strain*math.sin(t*1.3)+.03*N(8,4)*strain);s.bend('b_Spine_Upper',pitch=.03*math.sin(t*1.7+.5));s.bend('b_Neck',yaw=look*.5,pitch=nod*.5);s.bend('b_Head',yaw=look*.5+.05*N(.9,7),pitch=nod*.5+.05*N(1.1,3));s.bend('b_Mouth_Lower',pitch=mouth*.35)
        for k in 'Inner','Outer':
            for q in 'LR':
                for i in range(1,7):s.bend(f'b_Tentacle_{k}0{i}_{q}',yaw=.13*math.sin(t*1.9-i*.7+(q=='L')),roll=.10*math.sin(t*1.3-i*.6+(k=='Inner')))
        s.arms(grips)
    def _aim(s,n,d0,d1):
        "turn a bone so that direction d0 becomes d1 (world)"
        b=s.bone(n);R=V(d0).rotation_difference(V(d1)).to_matrix();A=s.a.matrix_world.to_3x3().normalized();M=b.matrix.copy();o=M.translation.copy();M=((A.inverted()@R@A).to_4x4()@Matrix.Translation(-o)@M);M.translation=o;b.matrix=M
    def arms(s,grips):
        "both hands really on the rim: shoulder, elbow, wrist, then the fingers closed round it"
        U=bpy.context.view_layer.update;W=lambda n:s.a.matrix_world@s.bone(n).head;U();K=[]
        for q,g,sg in zip('LR',grips,(1,-1)):
            S0,E,H=W('b_UpperArm_Big_'+q),W('b_LowerArm_Big_'+q),W('b_Metacarpals_Big_'+q);a,b=(E-S0).length,(H-E).length;g=V(g)+V((0,.09,.05));d=g-S0;L=min(d.length,(a+b)*.985);d.normalize();x=(a*a-b*b+L*L)/(2*L);h=math.sqrt(max(0,a*a-x*x));pole=V((sg*.9,.35,-.75));pole=(pole-d*pole.dot(d)).normalized();E2=S0+d*x+pole*h;K.append((q,S0+d*L,E2));s._aim('b_UpperArm_Big_'+q,E-S0,E2-S0)
        U()
        for q,g,E2 in K:E=W('b_LowerArm_Big_'+q);s._aim('b_LowerArm_Big_'+q,W('b_Metacarpals_Big_'+q)-E,g-E)
        U()
        for q,g,E2 in K:s._aim('b_Metacarpals_Big_'+q,W('b_Middle_Phalanx_Proximal_Big_'+q)-W('b_Metacarpals_Big_'+q),V((0,-1,.10)))
        U()
        for w,dr in(('Proximal',(0,-.75,-.65)),('Intermediate',(0,.15,-1)),('Distal',(0,.95,-.3))):
            for q,_,_ in K:
                for f in('Middle','Index','Ring'):
                    n=f'b_{f}_Phalanx_{w}_Big_{q}';nx={'Proximal':f'b_{f}_Phalanx_Intermediate_Big_{q}','Intermediate':f'b_{f}_Phalanx_Distal_Big_{q}'}.get(w);h=W(n);t=W(nx) if nx else s.a.matrix_world@s.bone(n).tail;s._aim(n,t-h,dr)
            U()

# ---------- things worn on the head, stairs, ships that burn
class OnHead:
    "anything that rides on the head: objs built round the origin = middle of the skull, face towards -Y"
    def __init__(s,H,objs):s.H=H;b=H.rig.data.bones['head'];s.rest=b.matrix_local.inverted();s.c=V((0,b.head_local.y-.012,b.head_local.z+.075));s.O=[(o,Matrix(o.matrix_basis)) for o in objs]
    def __call__(s):
        s.H.PM={};M=Matrix.Translation(s.H.rig.location)@s.H.rig.rotation_euler.to_matrix().to_4x4()@s.H._pm('head')@s.rest@Matrix.Translation(s.c)
        for o,b in s.O:o.matrix_world=M@b
    def at(s,p):
        s.H.PM={};return (Matrix.Translation(s.H.rig.location)@s.H.rig.rotation_euler.to_matrix().to_4x4()@s.H._pm('head')@s.rest@Matrix.Translation(s.c))@V(p)
def headset(H):
    K=pbr('hs','#1b1d20',.45,.4,.5,'#8a8a88',scale=9);F=pbr('hsf','#0d0d0e',.85);R=.108;O=[tube([(R*.86*S(a),.012,.012+R*1.12*C(a)) for a in np.linspace(-1.75,1.75,30)],.0055,10,'#222',K)]
    for x in(-1,1):O.append(cyl((x*.074,.010,-.012),(x*.094,.010,-.012),.036,.036,32,'#222',F));O.append(cyl((x*.094,.010,-.012),(x*.110,.010,-.012),.033,.026,32,'#222',K))
    O.append(tube(curve([(.100,.004,-.03),(.104,-.045,-.075),(.066,-.098,-.092),(.040,-.112,-.088)],16),.0028,8,'#222',K));O.append(sphere(.0085,F,(.036,-.113,-.087),24));return OnHead(H,O)
def fieldcap(H,col='#5a5e44'):
    m=clothm('cap',col);bm=bmesh.new();A=np.linspace(0,2*PI,49)[:-1];P=[(.099,.118,.028),(.101,.120,.050),(.101,.121,.075),(.097,.115,.092),(.070,.085,.103),(.02,.03,.106)];v=[[bm.verts.new((a*C(t)*(1+.012*S(7*t)),.004+b*S(t),h+.010*C(t-PI/2)*(-1 if h>.08 else 0))) for t in A] for a,b,h in P]
    for i in range(len(P)-1):
        for j in range(48):bm.faces.new((v[i][j],v[i][(j+1)%48],v[i+1][(j+1)%48],v[i+1][j]))
    bm.faces.new(v[-1]);me=bpy.data.meshes.new('cap');bm.to_mesh(me);bm.free();me.shade_smooth();me.materials.append(m);o=link(bpy.data.objects.new('cap',me));q=o.modifiers.new('s','SOLIDIFY');q.thickness=.003
    B=np.linspace(-1.05,1.05,25);V_=[(.101*S(t),-.118*C(t)+.004,.032) for t in B]+[((.088)*S(t),-.118*C(t)-.052*C(t*1.1),.020-.010*C(t)) for t in B];w=obj('bill',V_,[(i,i+1,26+i,25+i) for i in range(24)],m,None,2);q=w.modifiers.new('s','SOLIDIFY');q.thickness=.004;return OnHead(H,[o,w])
def climb(n=9,name='83_34',a=4.35,b=5.98,B_=34):
    "one real stride up a stair, repeated: the end of each stride is blended into the start of the next, one step-pair higher"
    c=load(name);i0,i1=int(a*120),int(b*120);L=i1-i0;p,h=c['A']['l'];off=np.median(p[int(6.1*120):int(7*120)],0)-np.median(p[int(4.5*120):int(5*120)],0);o=dict(c);D={k:[v[:1]] for k,v in c['D'].items()};W={k:[v[:1]] for k,v in c['W'].items()};A_={q:[c['A'][q][0][:1]] for q in 'lr'};w=np.zeros(L);w[-B_:]=np.linspace(0,1,B_);w=w*w*(3-2*w)
    for j in range(n):
        for k,v in c['D'].items():m=v[i0:i1]*(1-w)[:,None,None]+v[i0-L:i1-L]*w[:,None,None];u,_,vt=np.linalg.svd(m);D[k].append(u@vt)
        for k,v in c['W'].items():W[k].append(v[i0:i1]*(1-w)[:,None]+(v[i0-L:i1-L]+off)*w[:,None]+j*off)
        for q in 'lr':v=c['A'][q][0];A_[q].append(v[i0:i1]*(1-w)[:,None]+(v[i0-L:i1-L]+off)*w[:,None]+j*off)
    o['D']={k:np.concatenate(v) for k,v in D.items()};o['W']={k:np.concatenate(v) for k,v in W.items()};o['A']={q:(np.concatenate(v),None) for q,v in A_.items()};o['n']=len(o['W']['Hips']);o['dur']=(o['n']-2)/120;f=.5*off;s0=np.median(p[int(4.5*120):int(5*120)],0);o['step']=(s0,f);return o
def stairs(H,c,at,yaw,n=30,w=1.0,first=-3,m=None,rail=True):
    "iron steps exactly where the climber's feet land"
    if not hasattr(H,'leg'):drive(H,c,0)
    k=H.leg/c['leg'];h0=c['W']['Hips'][1];fw=c['D']['Hips'][1]@np.array([0,-1,0]);y0=math.atan2(fw[0],-fw[1]);Y=np.array(Matrix.Rotation(yaw-y0,3,'Z'));s0,f=c['step'];m=m or pm('istair','metal_plate_02',.5,'#8a8078',.6,.4,rough=.5,metal=.6);O=[]
    dr=Y@(f*[1,1,0]);dr=V(dr).normalized();sd=V((-dr.y,dr.x,0));P=[]
    for i in range(first,n):
        q=Y@((s0+i*f)-h0)*k;z=(s0[2]+i*f[2]-c['floor'])*k;q=V((q[0],q[1],0))+V(at);ln=np.linalg.norm(f[:2])*k;b=box(w,ln*.86,.035,'#777',(0,0,0),m=m,bev=.004);ctr=q+dr*.045;ctr.z=at[2]+z-.0175;b.location=ctr;b.rotation_euler=(0,0,math.atan2(dr.y,dr.x)-PI/2);O.append(b);P.append(ctr)
    e=P[-1]-P[0];r=pbr('irail','#3a3632',.5,.8,.7,'#a08a70',scale=5)
    for s in(-1,1):
        a=sd*s*(w/2+.02);O.append(beam(tuple(P[0]+a-V((0,0,.10))),tuple(P[-1]+a-V((0,0,.10))),.05,.22,'#444',r,.004))
        if rail:
            for h in(.95,.52):O.append(cyl(tuple(P[0]+a+V((0,0,h))),tuple(P[-1]+a+V((0,0,h))),.020,.020,12,'#444',r))
            O+=[cyl(tuple(q+a),tuple(q+a+V((0,0,.95))),.014,.014,10,'#444',r) for q in P[::2]]
    return P,dr
