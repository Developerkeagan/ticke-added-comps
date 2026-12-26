"""mocap.py - real people's movement (Carnegie Mellon motion capture, BVH) played on our own skeletons.
clip=load('13_14'); drive(H,clip,t)   t in seconds. Every body part follows the performer; feet are held to the ground."""
from mh import *
from scipy.ndimage import gaussian_filter1d
MC=os.environ.get('SB_MOCAP','/home/user/una-dinosauria/cmu-mocap/data')
MAP=[('pelvis','Hips'),('spine_01','LowerBack'),('spine_02','Spine'),('spine_03','Spine1'),('neck_01','Neck1'),('head','Head')]+[(a+q,Q+b) for q,Q in(('_l','Left'),('_r','Right')) for a,b in(('clavicle','Shoulder'),('upperarm','Arm'),('lowerarm','ForeArm'),('hand','Hand'),('thigh','UpLeg'),('calf','Leg'),('foot','Foot'),('ball','ToeBase'))]
def _rot(ax,a):
    c,s=np.cos(a),np.sin(a);o=np.zeros_like(c);i=np.ones_like(c);M={'X':[i,o,o,o,c,-s,o,s,c],'Y':[c,o,s,o,i,o,-s,o,c],'Z':[c,-s,o,s,c,o,o,o,i]}[ax];return np.stack(M,-1).reshape(-1,3,3)
Z_=np.array([[1.,0,0],[0,0,-1],[0,1,0]])   # Y-up facing +Z  ->  Z-up facing -Y
BENT={"113_21"}   # recordings where the performer stands crooked: never use
def lean(c):
    "worst sideways tilt of head against chest, in degrees; standing clips should stay under 15"
    U=np.array([0,0,1.]);h,s=c["D"]["Head"]@U,c["D"]["Spine1"]@U;return float(np.degrees(np.arccos(np.clip((h*s).sum(1),-1,1)))[1:].max())
@functools.lru_cache(None)
def load(n):
    "world rotation of every joint relative to the T-pose, and the hips' path, at 120 a second"
    assert n not in BENT,n
    f=glob.glob(f'{MC}/*/{n}.bvh')[0];L=open(f).read().split('\n');J=[];st=[];k=0;c=0
    while not L[k].startswith('MOTION'):
        a=L[k].split()
        if a and a[0] in('ROOT','JOINT'):J.append(dict(n=a[1],p=st[-1] if st else -1));cur=len(J)-1
        elif a and a[0]=='End':cur=None
        elif a and a[0]=='{':st.append(cur if cur is not None else st[-1])
        elif a and a[0]=='}':st.pop()
        elif a and a[0]=='OFFSET' and cur is not None:J[cur]['o']=np.array(a[1:],float)
        elif a and a[0]=='CHANNELS':J[cur]['c']=(c,a[2:]);c+=int(a[1])
        k+=1
    M=np.array([l.split() for l in L[k+3:] if l.strip()],float);R={};P={}
    for i,j in enumerate(J):
        c0,ch=j['c'];r=np.broadcast_to(np.eye(3),(len(M),3,3));p=np.broadcast_to(j['o'],(len(M),3)).copy()
        for q,h in enumerate(ch):
            if 'rot' in h:r=r@_rot(h[0],np.radians(M[:,c0+q]))
            else:p.__setitem__((slice(None),'XYZ'.index(h[0])),M[:,c0+q])
        if j['p']>=0:q=j['p'];R[i]=R[q]@r;P[i]=P[q]+(R[q]@p[...,None])[...,0]
        else:R[i],P[i]=r,p
    N={j['n']:i for i,j in enumerate(J)};D={n:Z_@R[i]@np.transpose(R[i][:1],(0,2,1))@Z_.T for n,i in N.items()};W={n:P[i]@Z_.T for n,i in N.items()}
    D={n:_calm(d) for n,d in D.items()};W={n:np.concatenate([w[:1],gaussian_filter1d(w[1:],4,axis=0,mode='nearest')]) for n,w in W.items()}
    leg=np.linalg.norm(W['LeftUpLeg'][0]-W['LeftLeg'][0])+np.linalg.norm(W['LeftLeg'][0]-W['LeftFoot'][0]);T={}
    for a,b in MAP:                                        # direction of each limb in the T-pose
        kid={'Arm':'ForeArm','ForeArm':'Hand','UpLeg':'Leg','Leg':'Foot'}.get(b.replace('Left','').replace('Right',''))
        if kid:s=b[:5] if b[0]=='R' else b[:4];d=W[s+kid][0]-W[b][0];T[a]=d/np.linalg.norm(d)
    an=np.minimum(W['LeftFoot'][1:,2],W['RightFoot'][1:,2]);floor=np.percentile(an,3);stand=W['Hips'][0][2]-W['LeftFoot'][0][2]
    A={q:_plant(W[Q+'Foot'],W[Q+'ToeBase'],leg,floor) for q,Q in(('l','Left'),('r','Right'))}
    return dict(A=A,floor=floor,stand=stand,D=D,W=W,leg=leg,n=len(M),T=T,dur=(len(M)-2)/120)
def _calm(d,k=4):
    "take the camera jitter out of a recording (about 1/30 s), without touching the movement itself"
    m=gaussian_filter1d(d[1:],k,axis=0,mode='nearest');u,_,v=np.linalg.svd(m);f=np.linalg.det(u@v)<0;u[f,:,-1]*=-1;return np.concatenate([d[:1],u@v])
def _plant(a,toe,leg,floor):
    "where the ankle goes: while a foot carries weight it is held to one spot, then let go smoothly. returns (path, held 0..1)"
    m=.85/leg;p=a.copy();sp=np.linalg.norm(np.gradient(p[1:],axis=0),axis=1)*120*m;ts=np.linalg.norm(np.gradient(toe[1:],axis=0),axis=1)*120*m;on=np.concatenate([[False],(sp<.42)&(ts<.30)]);i=1;hold=np.zeros(len(p));q=p.copy();R=[]
    while i<len(p):
        if on[i]:
            j=i
            while j<len(p) and on[j]:j+=1
            if j-i>=9:R.append((i,j))
            i=j
        else:i+=1
    off=np.zeros_like(p);w=np.zeros(len(p))
    for i,j in R:off[i:j]=np.median(p[i:j],0)-p[i:j];hold[i:j]=1
    # carry each correction out past the ends of the hold and fade it, so nothing snaps
    out=np.zeros_like(p);F=14
    for i,j in R:
        out[i:j]+=off[i:j]
        for n in range(1,F):
            f=.5+.5*math.cos(math.pi*n/F)
            if i-n>0 and not hold[i-n]:out[i-n]+=off[i]*f
            if j-1+n<len(p) and not hold[j-1+n]:out[j-1+n]+=off[j-1]*f
    return p+out,hold
def _leg(H,q,tgt):
    "bend hip and knee so the ankle reaches tgt, turning the recorded pose as little as possible"
    a,b,f='thigh_'+q,'calf_'+q,'foot_'+q;A=H._pm(a);B=H._pm(b);C=H._pm(f);F=C.copy();h,k,e=A.translation.copy(),B.translation.copy(),C.translation.copy();la,lb=(k-h).length,(e-k).length;d=V(tgt)-h;L=max(min(d.length,(la+lb)*.9985),abs(la-lb)*1.02);n=d.normalized();bend=(k-h)-(e-h).normalized()*(k-h).dot((e-h).normalized())
    if bend.length<1e-4:bend=V((0,-1,0))
    bend=(e-h).normalized().rotation_difference(n)@bend;bend=(bend-n*bend.dot(n)).normalized();c=max(-1,min(1,(la*la+L*L-lb*lb)/(2*la*L)));K=h+n*la*c+bend*la*math.sqrt(1-c*c);E=h+n*L
    M=((k-h).rotation_difference(K-h).to_matrix()@A.to_3x3()).to_4x4();M.translation=h;H._set(a,M);B2=H._pm(b);v=H._pm(f).translation-K;M=(v.rotation_difference(E-K).to_matrix()@B2.to_3x3()).to_4x4();M.translation=B2.translation;H._set(b,M);F.translation=H._pm(f).translation;H._set(f,F)
def _rest(H,c):
    "how each of our bones must turn to stand in the performer's T-pose"
    if hasattr(H,'tp'):return H.tp
    H.tp={}
    for a,_ in MAP:
        B=H.rig.data.bones.get(a)
        if not B:continue
        r=np.array(B.matrix_local.to_3x3())
        if a in c['T']:q=(B.tail_local-B.head_local).normalized();r=np.array(q.rotation_difference(V(c['T'][a])).to_matrix())@r
        H.tp[a]=r
    for q in 'lr':
        for a,b in(('hand_','lowerarm_'),):
            A=H.rig.data.bones[a+q];Bn=H.rig.data.bones[b+q];H.tp[a+q]=H.tp[b+q]@np.array(Bn.matrix_local.to_3x3()).T@np.array(A.matrix_local.to_3x3())
    return H.tp
def _lift(H,c):
    "raise or lower the hips until our legs are exactly as straight as the performer's, measured over the recording"
    L=H.__dict__.setdefault('lift',{});key=id(c['W'])
    if key in L:return L[key]
    L[key]=0;W=c['W'];h=0
    for _ in range(5):
        D=[]
        for i in np.linspace(2,c['n']-3,24).astype(int):
            L[key]=h;drive(H,c,(i-1)/120,_raw=True)
            for q,Q in(('l','Left'),('r','Right')):
                p=c['A'][q][0][i]
                if (p[2]-c['floor'])*(.85/c['leg'])>.05:continue
                a,k_,f=W[Q+'UpLeg'][i],W[Q+'Leg'][i],W[Q+'Foot'][i];u,v=a-k_,f-k_;cs=u@v/np.linalg.norm(u)/np.linalg.norm(v);A_,K_,F_=[np.array(H._pm(x+q).translation) for x in('thigh_','calf_','foot_')];la,lb=np.linalg.norm(A_-K_),np.linalg.norm(F_-K_);want=math.sqrt(la*la+lb*lb-2*la*lb*cs);D.append(want-np.linalg.norm(A_-F_))
        if not D:break
        h+=1.15*float(np.mean(D))
    L[key]=h;H.location_=None;return h
def drive(H,c,t,yaw=0,at=(0,0,0),walk=True,loop=False,start=0,keep=(),mirror=False,_raw=False,stance=None):
    "pose H like the performer t seconds into the clip. yaw turns the whole performance; walk=False keeps them on the spot"
    f=(start+t)*120+1;n=c['n']-1;f=1+(f-1)%(n-1) if loop else min(max(f,1),n-1);i=int(f);u=f-i;j=min(i+1,n);T=_rest(H,c);H.PM={};k=H.leg/c['leg'] if hasattr(H,'leg') else None
    if k is None:b=H.rig.data.bones;H.leg=(b['thigh_l'].head_local-b['calf_l'].head_local).length+(b['calf_l'].head_local-b['foot_l'].head_local).length;k=H.leg/c['leg']
    i0=1+int(start*120);h0=c['W']['Hips'][i0];fw=c['D']['Hips'][i0]@np.array([0,-1,0]);y0=math.atan2(fw[0],-fw[1]);Y=np.array(Matrix.Rotation(yaw-y0,3,'Z'))
    if stance is not None:walk=False;keep=tuple(keep)+tuple(a+q for a in('thigh_','calf_','foot_','ball_') for q in 'lr')
    up=_lift(H,c) if walk and not _raw else (H.lift.get(id(c['W']),0) if _raw else 0)
    for a,b in MAP:
        if a not in T or a in keep:continue
        q=Matrix(c['D'][b][i]).to_quaternion().slerp(Matrix(c['D'][b][j]).to_quaternion(),u);R=Matrix(Y@np.array(q.to_matrix())@T[a]).to_4x4();P=H._pm(a)
        if a=='pelvis':
            h=(c['W']['Hips'][i]*(1-u)+c['W']['Hips'][j]*u);d=Y@(h-h0)*k;b=H.rig.data.bones;R.translation=V((d[0]*walk,d[1]*walk,b['pelvis'].head_local.z+up+((h[2]-c['floor'])-c['stand'])*k))
        else:R.translation=P.translation
        H._set(a,R)
    if stance is not None:
        # standing: the recorded body on straight legs, feet flat, weight drifting slowly from one to the other
        b=H.rig.data.bones;g=(start+t);sw=.016*math.sin(g*.55+stance*2.3)+.007*math.sin(g*1.27+stance);w=math.sin(g*.55+stance*2.3);RZ=lambda a:Matrix.Rotation(a,3,'Z');M=H._pm('pelvis');M=M.copy();M.translation=RZ(yaw)@V((sw,.004*math.sin(g*.8+stance),0))+V((0,0,b['pelvis'].head_local.z-.006));H._set('pelvis',M)
        for q,x in(('l',1),('r',-1)):
            for a in('thigh_','calf_','foot_','ball_'):H.rig.pose.bones[a+q].matrix_basis=Matrix()
            H.PM={};f=b['foot_'+q];out=yaw+x*(.10+.05*math.sin(stance*3+x));p=RZ(yaw)@V((x*.098*H.h/1.75,f.head_local.y+.022*x*math.sin(stance*5),0));T_=H._pm('thigh_'+q);R=(RZ(yaw)@b['thigh_'+q].matrix_local.to_3x3()).to_4x4();R.translation=T_.translation;H._set('thigh_'+q,R);_leg(H,q,(p.x,p.y,f.head_local.z));F=(RZ(out)@f.matrix_local.to_3x3()).to_4x4();F.translation=H._pm('foot_'+q).translation;H._set('foot_'+q,F)
    if walk:
        for q in 'lr':
            p,_=c['A'][q];p=p[i]*(1-u)+p[j]*u;d=Y@(p-h0)*k;_leg(H,q,(d[0],d[1],H.rig.data.bones['foot_'+q].head_local.z+max(0,(p[2]-c['floor'])*k)))
            t=H._pm('ball_'+q);low=t.translation.z-H.rig.data.bones['ball_'+q].head_local.z
            if low<-.004:       # toes never go through the floor
                M=H._pm('foot_'+q);v=t.translation-M.translation;g=v.copy();g.z-=low;R=(v.rotation_difference(g).to_matrix()@M.to_3x3()).to_4x4();R.translation=M.translation;H._set('foot_'+q,R)
    if not getattr(H,'grip',None):[H.curl(q,.32,.2) for q in 'lr'];H.grip=1
    H.rig.location=at;return H
