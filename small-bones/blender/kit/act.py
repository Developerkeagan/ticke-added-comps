"""act.py - performers. Player: a person moved by a real recording, with a living face. Trooper: the exosuit, skinned to the same skeleton. Beast: an alien moved by its own skeleton."""
from sets import *
from mocap import *
class Player:
    "p=Player(who, clip, at, yaw, start). p(t, talk=0, **face) every frame. walk=False: feet stay, body acts"
    def __init__(s,H,clip,at=(0,0,0),yaw=0,start=0,seed=0,walk=True,loop=False,speed=1,**base):
        s.H=who(H) if isinstance(H,str) else H;s.c=load(clip);s.at=at;s.yaw=yaw;s.st=start;s.p=seed*3.1;s.walk=walk;s.loop=loop;s.sp=speed;s.b=base;s.look=None
    def __call__(s,t,talk=0,look=None,nod=0,**f):
        H=s.H;drive(H,s.c,max(0,t)*s.sp,yaw=s.yaw,at=s.at,walk=s.walk,loop=s.loop,start=s.st)
        if look is not None:s.gaze(look,nod)
        p=s.p;N=lambda a,b:noise.noise(V((t*a,p,b)));q=dict(s.b);q.update(f);c=(t+p)%3.7;q['eyeBlink']=max(q.get('eyeBlink',0),max(0,1-abs(c-.2)/.11),max(0,1-abs((t*.61+p)%5.3-.2)/.10))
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
        for a in('thigh_','calf_','foot_','ball_'):U[sg*s<-.02,ix[a+q]]=0
    # the rifle and both gauntlets are hard: each rides on its hand alone (places measured on the sculpt)
    z=y[:,2]
    for a,I in(('hand_r',((s<-.338)&(z>.63)&(z<1.04))|((s<-.28)&(z>.80)&(z<1.0))),('hand_l',(s>.338)&(z>.80)&(z<1.02))):U[I]=0;U[I,ix[a]]=1
    U[np.arange(m),U.argmax(1)]+=1e-6;U/=U.sum(1,keepdims=True);A=np.einsum('ij,jkl->ikl',U,M);r=np.linalg.solve(A,np.c_[y,np.ones(m)][...,None])[:,:3,0];o.data.vertices.foreach_set('co',r.ravel());o.vertex_groups.clear()
    for k,b in enumerate(bn):
        I=np.where(U[:,k]>.01)[0]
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
