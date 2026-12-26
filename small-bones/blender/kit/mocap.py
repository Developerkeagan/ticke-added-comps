"""mocap.py - real people's movement (Carnegie Mellon motion capture, BVH) played on our own skeletons.
clip=load('13_14'); drive(H,clip,t)   t in seconds. Every body part follows the performer; feet are held to the ground."""
from mh import *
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
    leg=np.linalg.norm(W['LeftUpLeg'][0]-W['LeftLeg'][0])+np.linalg.norm(W['LeftLeg'][0]-W['LeftFoot'][0]);T={}
    for a,b in MAP:                                        # direction of each limb in the T-pose
        kid={'Arm':'ForeArm','ForeArm':'Hand','UpLeg':'Leg','Leg':'Foot'}.get(b.replace('Left','').replace('Right',''))
        if kid:s=b[:5] if b[0]=='R' else b[:4];d=W[s+kid][0]-W[b][0];T[a]=d/np.linalg.norm(d)
    an=np.minimum(W['LeftFoot'][1:,2],W['RightFoot'][1:,2]);floor=np.percentile(an,3);stand=W['Hips'][0][2]-W['LeftFoot'][0][2]
    return dict(floor=floor,stand=stand,D=D,W=W,leg=leg,n=len(M),T=T,dur=(len(M)-2)/120)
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
def drive(H,c,t,yaw=0,at=(0,0,0),walk=True,loop=False,start=0,keep=(),mirror=False):
    "pose H like the performer t seconds into the clip. yaw turns the whole performance; walk=False keeps them on the spot"
    f=(start+t)*120+1;n=c['n']-1;f=1+(f-1)%(n-1) if loop else min(max(f,1),n-1);i=int(f);u=f-i;j=min(i+1,n);T=_rest(H,c);H.PM={};k=H.leg/c['leg'] if hasattr(H,'leg') else None
    if k is None:b=H.rig.data.bones;H.leg=(b['thigh_l'].head_local-b['calf_l'].head_local).length+(b['calf_l'].head_local-b['foot_l'].head_local).length;k=H.leg/c['leg']
    i0=1+int(start*120);h0=c['W']['Hips'][i0];fw=c['D']['Hips'][i0]@np.array([0,-1,0]);y0=math.atan2(fw[0],-fw[1]);Y=np.array(Matrix.Rotation(yaw-y0,3,'Z'))
    for a,b in MAP:
        if a not in T or a in keep:continue
        q=Matrix(c['D'][b][i]).to_quaternion().slerp(Matrix(c['D'][b][j]).to_quaternion(),u);R=Matrix(Y@np.array(q.to_matrix())@T[a]).to_4x4();P=H._pm(a)
        if a=='pelvis':
            h=(c['W']['Hips'][i]*(1-u)+c['W']['Hips'][j]*u);d=Y@(h-h0)*k;b=H.rig.data.bones;R.translation=V((d[0]*walk,d[1]*walk,b['pelvis'].head_local.z+((h[2]-c['floor'])-c['stand'])*k))
        else:R.translation=P.translation
        H._set(a,R)
    if not getattr(H,'grip',None):[H.curl(q,.32,.2) for q in 'lr'];H.grip=1
    H.rig.location=at;return H
