"""mh.py - lifelike people. Builds a human from the CC0 MakeHuman base mesh: body, face, scanned skin, real clothes, hair cards,
a 53-bone skeleton and 52 facial expressions.   P=human(gender=1,age=.6,race=dict(african=1),skin=...,wear=[...])
Assets are fetched by tools/fetch.py into $SB_ASSETS (they are too big for git)."""
from sb import *
import gzip,json,glob,functools
AS=os.environ.get('SB_ASSETS','/tmp/claude-0/s/197167295483/scratchpad/dl');D=AS+'/mpfb/mpfb/data';X_=AS+'/mh/x'
def cv(v):v=np.asarray(v,float);return np.stack([v[...,0],-v[...,2],v[...,1]],-1)*.1   # decimetres Y-up -> metres Z-up, facing -Y
@functools.lru_cache(None)
def base():
    v=[];uv=[];F=[];g=None;G={}
    for l in open(D+'/3dobjs/base.obj'):
        a=l.split()
        if not a:continue
        if a[0]=='v':v.append([float(q) for q in a[1:4]])
        elif a[0]=='vt':uv.append([float(q) for q in a[1:3]])
        elif a[0]=='g':g=a[1]
        elif a[0]=='f':q=[p.split('/') for p in a[1:]];i=[int(p[0])-1 for p in q];F.append((g,i,[int(p[1])-1 for p in q]));G.setdefault(g,set()).update(i)
    return np.array(v),np.array(uv),F,{k:sorted(q) for k,q in G.items()}
def readt(p):
    o=gzip.open if p.endswith('.gz') else open;I=[];X=[]
    for l in o(p,'rt'):
        a=l.split()
        if len(a)==4 and a[0][0]!='#':I.append(int(a[0]));X.append([float(q) for q in a[1:]])
    return np.array(I,int),np.array(X,float).reshape(-1,3)
def target(V_,p,w):
    if abs(w)<1e-4:return
    p=p if os.path.exists(p) else D+'/targets/'+p+'.target.gz';I,X=readt(p);V_[I]+=X*w
def macro(V_,gender=1,age=.5,muscle=.5,weight=.5,height=.5,prop=.6,race=None):
    "gender 0 female 1 male; age .19 child .5 young adult 1 old"
    A={'child':np.clip((.5-age)/.3125,0,1),'old':np.clip((age-.5)*2,0,1)};A['young']=1-A['child']-A['old'];S2={'female':1-gender,'male':gender}
    tri=lambda x,n:{f'min{n}':max(0,1-2*x),f'average{n}':1-abs(2*x-1),f'max{n}':max(0,2*x-1)};R_=race or{'caucasian':1};t=sum(R_.values())
    for s,sw in S2.items():
        for a,aw in A.items():
            for r,rw in R_.items():target(V_,f'macrodetails/{r}-{s}-{a}',sw*aw*rw/t)
            for m,mw in tri(muscle,'muscle').items():
                for w,ww in tri(weight,'weight').items():
                    k=sw*aw*mw*ww
                    if k<1e-4:continue
                    target(V_,f'macrodetails/universal-{s}-{a}-{m}-{w}',k)
                    h=2*height-1;abs(h)>1e-3 and target(V_,f'macrodetails/height/{s}-{a}-{m}-{w}-{"maxheight" if h>0 else "minheight"}',k*abs(h));q=2*prop-1;f=f'macrodetails/proportions/{s}-{a}-{m}-{w}-{"idealproportions" if q>0 else "uncommonproportions"}';os.path.exists(D+'/targets/'+f+'.target.gz') and target(V_,f,k*abs(q))
def detail(V_,d):
    "d: {'nose-scale-horiz':+.4,'l+r-cheek-bones':-.3,...}  sign picks the incr/decr (or up/down, out/in ...) half"
    PR=(('incr','decr'),('up','down'),('out','in'),('forward','backward'),('convex','concave'),('uncompress','compress'))
    for k,w in d.items():
        for n in([k.replace('l+r-',s) for s in('l-','r-')] if 'l+r-' in k else[k]):
            f=glob.glob(f'{D}/targets/*/{n}.target.gz')
            if f:target(V_,f[0],w);continue
            for a,b in PR:
                f=glob.glob(f'{D}/targets/*/{n}-{a if w>0 else b}.target.gz')
                if f:target(V_,f[0],abs(w));break
            else:print('no target',n)
def tex(p,cs=True):
    i=bpy.data.images.load(p,check_existing=True)
    if not cs:i.colorspace_settings.name='Non-Color'
    return i
def shader(name):
    m=bpy.data.materials.new(name)
    try:m.use_nodes=True
    except Exception:pass
    t=m.node_tree;b=[n for n in t.nodes if n.type=='BSDF_PRINCIPLED'][0];return m,t,b
def nd(t,k,**kw):
    n=t.nodes.new(k)
    for a,v in kw.items():
        if a[0]=='i' and a[1:].isdigit():n.inputs[int(a[1:])].default_value=v
        else:setattr(n,a,v)
    return n
def skinmat(p,tint=(1,1,1),rough=.46,sss=.14,pores=.10,oil=.25,gray=0):
    m,t,b=shader('skin');L=t.links.new;im=nd(t,'ShaderNodeTexImage');im.image=tex(p);mx=nd(t,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');mx.inputs[0].default_value=1;mx.inputs[7].default_value=(*tint,1);L(im.outputs[0],mx.inputs[6])
    hs=nd(t,'ShaderNodeHueSaturation');hs.inputs['Saturation'].default_value=1-gray;L(mx.outputs[2],hs.inputs['Color']);L(hs.outputs[0],b.inputs['Base Color']);b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(1,.32,.16);b.inputs['Subsurface Scale'].default_value=.012
    tc=nd(t,'ShaderNodeTexCoord');v=nd(t,'ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=620;L(tc.outputs['Object'],v.inputs['Vector']);n=nd(t,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=140;n.inputs['Detail'].default_value=5;L(tc.outputs['Object'],n.inputs['Vector'])
    bw=nd(t,'ShaderNodeRGBToBW');L(im.outputs[0],bw.inputs[0]);a=nd(t,'ShaderNodeMath',operation='MULTIPLY_ADD');L(n.outputs[0],a.inputs[0]);a.inputs[1].default_value=.5;L(v.outputs[0],a.inputs[2]);a2=nd(t,'ShaderNodeMath',operation='MULTIPLY_ADD');L(bw.outputs[0],a2.inputs[0]);a2.inputs[1].default_value=2.5;L(a.outputs[0],a2.inputs[2]);bp=nd(t,'ShaderNodeBump');bp.inputs['Strength'].default_value=pores;bp.inputs['Distance'].default_value=.0012;L(a2.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
    r=nd(t,'ShaderNodeMapRange');n2=nd(t,'ShaderNodeTexNoise');n2.inputs['Scale'].default_value=22;L(tc.outputs['Object'],n2.inputs['Vector']);L(n2.outputs[0],r.inputs[0]);r.inputs[1].default_value=.3;r.inputs[2].default_value=.7;r.inputs[3].default_value=rough-.07;r.inputs[4].default_value=rough+.09;L(r.outputs[0],b.inputs['Roughness']);b.inputs['Coat Weight'].default_value=oil*.35;b.inputs['Coat Roughness'].default_value=.33;return m
def clothmat(mh,name,tint=None,rough=.8,kind='cloth',weave=.25,sat=1,val=1):
    I={}
    for l in open(mh,errors='ignore'):
        a=l.split(None,1)
        if len(a)==2:I[a[0].lower()]=a[1].strip()
    dr=os.path.dirname(mh);f=lambda k:(lambda p:p if p and os.path.isfile(p) else None)(os.path.join(dr,I[k]) if k in I else None);m,t,b=shader(name);L=t.links.new;d=f('diffusetexture')
    if d:
        im=nd(t,'ShaderNodeTexImage');im.image=tex(d);hs=nd(t,'ShaderNodeHueSaturation');hs.inputs['Saturation'].default_value=sat;hs.inputs['Value'].default_value=val;L(im.outputs[0],hs.inputs['Color']);o=hs.outputs[0]
        if tint is not None:mx=nd(t,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');mx.inputs[0].default_value=1;mx.inputs[7].default_value=(*hx(tint),1);L(o,mx.inputs[6]);o=mx.outputs[2]
        L(o,b.inputs['Base Color'])
        if kind!='armor' and (I.get('transparent','').lower()=='true' or kind=='hair'):
            L(im.outputs[1],b.inputs['Alpha'])
    else:b.inputs['Base Color'].default_value=(*hx(tint or '#888888'),1)
    b.inputs['Roughness'].default_value=rough;rt=f('roughnessmaptexture') or f('roughnesstexture');mt=f('metallicmaptexture') or f('metallictexture')
    for p,q in((rt,'Roughness'),(mt,'Metallic')):
        if p:i=nd(t,'ShaderNodeTexImage');i.image=tex(p,False);L(i.outputs[0],b.inputs[q])
    n=f('normalmaptexture');no=None
    if n:i=nd(t,'ShaderNodeTexImage');i.image=tex(n,False);nm=nd(t,'ShaderNodeNormalMap');nm.inputs['Strength'].default_value=float(I.get('normalmapintensity',1));L(i.outputs[0],nm.inputs['Color']);no=nm.outputs[0]
    if kind=='cloth' and weave:
        b.inputs['Sheen Weight'].default_value=.25;b.inputs['Sheen Roughness'].default_value=.4;tc=nd(t,'ShaderNodeTexCoord');w=nd(t,'ShaderNodeTexNoise');w.inputs['Scale'].default_value=900;w2=nd(t,'ShaderNodeTexNoise');w2.inputs['Scale'].default_value=14;w2.inputs['Detail'].default_value=4;L(tc.outputs['Object'],w.inputs['Vector']);L(tc.outputs['Object'],w2.inputs['Vector']);a=nd(t,'ShaderNodeMath',operation='MULTIPLY_ADD');L(w2.outputs[0],a.inputs[0]);a.inputs[1].default_value=3.0;L(w.outputs[0],a.inputs[2]);bp=nd(t,'ShaderNodeBump');bp.inputs['Strength'].default_value=weave;bp.inputs['Distance'].default_value=.002;L(a.outputs[0],bp.inputs['Height']);no and L(no,bp.inputs['Normal']);no=bp.outputs[0]
    if kind=='hair':
        # fine strands: long thin noise along the lock, in colour, height and shine, so it never reads as plastic
        b.inputs['Roughness'].default_value=.58;b.inputs['Anisotropic'].default_value=.5;b.inputs['Specular IOR Level'].default_value=.22;uv=nd(t,'ShaderNodeTexCoord');mp=nd(t,'ShaderNodeMapping');mp.inputs['Scale'].default_value=STRAND;L(uv.outputs['UV'],mp.inputs[0]);z=nd(t,'ShaderNodeTexNoise');z.inputs['Scale'].default_value=1;z.inputs['Detail'].default_value=3;z.inputs['Roughness'].default_value=.7;L(mp.outputs[0],z.inputs['Vector'])
        r_=nd(t,'ShaderNodeMapRange');L(z.outputs[0],r_.inputs[0]);r_.inputs[1].default_value=.30;r_.inputs[2].default_value=.70;r_.inputs[3].default_value=.35;r_.inputs[4].default_value=1.45;bc=b.inputs['Base Color']
        if bc.links:mu=nd(t,'ShaderNodeVectorMath',operation='SCALE');L(bc.links[0].from_socket,mu.inputs[0]);L(r_.outputs[0],mu.inputs['Scale']);L(mu.outputs[0],bc)
        bh=nd(t,'ShaderNodeBump');bh.inputs['Distance'].default_value=.0016;bh.inputs['Strength'].default_value=.9;L(z.outputs[0],bh.inputs['Height']);no and L(no,bh.inputs['Normal']);no=bh.outputs[0]
    if kind=='armor':b.inputs['Coat Weight'].default_value=.25;b.inputs['Coat Roughness'].default_value=.2
    if no:L(no,b.inputs['Normal'])
    return m
STRAND=(260,5,1)
def mhclo(p):
    H={'dir':os.path.dirname(p),'del':[],'scale':{}};B_=[];md=None
    for l in open(p,errors='ignore'):
        a=l.split()
        if not a or a[0][0]=='#':continue
        if a[0]=='verts':md='v';continue
        if a[0]=='delete_verts':md='d';continue
        if a[0] in('x_scale','y_scale','z_scale'):H['scale'][a[0][0]]=(int(a[1]),int(a[2]),float(a[3]));continue
        if a[0] in('obj_file','material','name','z_depth','max_pole'):
            H[a[0]]=' '.join(a[1:]);continue
        if md=='v' and a[0].lstrip('-').isdigit():
            if len(a)==1:B_.append((int(a[0]),0,1,1,0,0,0,0,0))
            else:q=[float(z) for z in a[:9]]+[0]*(9-len(a));B_.append((int(q[0]),int(q[1]),int(q[2]),*q[3:]))
        elif md=='d':
            q=' '.join(a).replace('-',' - ').split();i=0
            while i<len(q):
                if i+2<len(q) and q[i+1]=='-':H['del']+=list(range(int(q[i]),int(q[i+2])+1));i+=3
                else:q[i].isdigit() and H['del'].append(int(q[i]));i+=1
    A=np.array(B_,float);H['i']=A[:,:3].astype(int);H['w']=A[:,3:6];H['o']=A[:,6:];return H
def fit(H,V_):
    s=np.array([abs(V_[H['scale'][k][0]][j]-V_[H['scale'][k][1]][j])/H['scale'][k][2] if k in H['scale'] else 1 for j,k in enumerate('xyz')]);return (V_[H['i']]*H['w'][...,None]).sum(1)+H['o']*s
def objf(p):
    v=[];uv=[];F=[];T=[]
    for l in open(p,errors='ignore'):
        a=l.split()
        if not a:continue
        if a[0]=='v':v.append([float(q) for q in a[1:4]])
        elif a[0]=='vt':uv.append([float(q) for q in a[1:3]])
        elif a[0]=='f':q=[z.split('/') for z in a[1:]];F.append([int(z[0])-1 for z in q]);T.append([int(z[1])-1 if len(z)>1 and z[1] else 0 for z in q])
    return np.array(v),np.array(uv) if uv else np.zeros((1,2)),F,T
def mk(name,co,F,uv,T,m,smooth=True):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(q) for q in co],[],F);l=me.uv_layers.new(name='uv');l.data.foreach_set('uv',np.array([uv[i] for t in T for i in t]).ravel());me.materials.append(m);me.polygons.foreach_set('use_smooth',[smooth]*len(F));me.update();return link(bpy.data.objects.new(name,me))
FACE=['browDownLeft','browDownRight','browInnerUp','browOuterUpLeft','browOuterUpRight','cheekSquintLeft','cheekSquintRight','eyeBlinkLeft','eyeBlinkRight','eyeLookDownLeft','eyeLookDownRight','eyeLookInLeft','eyeLookInRight','eyeLookOutLeft','eyeLookOutRight','eyeLookUpLeft','eyeLookUpRight','eyeSquintLeft','eyeSquintRight','eyeWideLeft','eyeWideRight','jawOpen','mouthFrownLeft','mouthFrownRight','mouthFunnel','mouthPressLeft','mouthPressRight','mouthPucker','mouthSmileLeft','mouthSmileRight','mouthStretchLeft','mouthStretchRight','mouthUpperUpLeft','mouthUpperUpRight','noseSneerLeft','noseSneerRight']
def find(n):
    if n.endswith('.mhclo'):return glob.glob(f'{X_}/*/*/*/{n}')[0]
    f=[q for q in glob.glob(f'{X_}/*/*/{n}/*.mhclo')]+[q for q in glob.glob(f'{X_}/*/*/*/{n}.mhclo')]
    if not f:raise FileNotFoundError(n)
    return f[0]
def skin(n):f=[q for q in glob.glob(f'{X_}/*/skins/{n}/*.png')+glob.glob(f'{X_}/*/skins/{n}/*.jp*g') if not any(k in q.lower() for k in('normal','spec','rough','bump','thumb'))];return max(f,key=os.path.getsize)
class Human:
    def _pm(s,b):
        "where a bone sits, worked out from the parents (no scene update needed)"
        B=s.rig.data.bones[b];p=B.parent;P=s.__dict__.setdefault('PM',{})
        if b in P:return P[b]
        M=(s._pm(p.name)@p.matrix_local.inverted() if p else Matrix())@B.matrix_local@s.rig.pose.bones[b].matrix_basis;P[b]=M;return M
    def _set(s,b,M):
        B=s.rig.data.bones[b];p=B.parent;M0=(s._pm(p.name)@p.matrix_local.inverted() if p else Matrix())@B.matrix_local;s.rig.pose.bones[b].matrix_basis=M0.inverted()@M;s.PM={}
    def aim(s,b,d,twist=0):
        "point a bone along d (body space: -Y is forward, +X is their left)"
        s.rig.pose.bones[b].matrix_basis=Matrix();s.PM={};M=s._pm(b);q=M.col[1].to_3d().normalized().rotation_difference(V(d).normalized());R=q.to_matrix()@M.to_3x3()@Matrix.Rotation(twist,3,'Y');N=R.to_4x4();N.translation=M.translation;s._set(b,N);return s
    def turn(s,b,yaw=0,pitch=0,roll=0):
        "rotate in body space: yaw to their left, pitch down/forward, roll to their left shoulder"
        s.rig.pose.bones[b].matrix_basis=Matrix();s.PM={};M=s._pm(b);R=(Matrix.Rotation(yaw,3,'Z')@Matrix.Rotation(pitch,3,'X')@Matrix.Rotation(roll,3,'Y'))@M.to_3x3();N=R.to_4x4();N.translation=M.translation;s._set(b,N);return s
    def _ik(s,a,b,t,pole):
        s.rig.pose.bones[a].matrix_basis=s.rig.pose.bones[b].matrix_basis=Matrix();s.PM={};A=s._pm(a).translation.copy();la=(s._pm(b).translation-A).length;lb=(s._pm({'lowerarm':'hand','calf':'foot'}[b[:-2]]+b[-2:]).translation-s._pm(b).translation).length;t=V(t);d=t-A;L=min(d.length,(la+lb)*.998);n=d.normalized();p=V(pole);p=(p-n*p.dot(n)).normalized();c=max(-1,min(1,(la*la+L*L-lb*lb)/(2*la*L)));e=A+n*la*c+p*la*math.sqrt(1-c*c);s.aim(a,e-A);s.aim(b,A+n*L-e);return s
    def hand(s,q,t,pole=(0,.6,-1),dirn=None,twist=0,tw_arm=0):
        "put a hand somewhere. q 'l' or 'r'. dirn = where the fingers point"
        x=1 if q=='l' else -1;s._ik('upperarm_'+q,'lowerarm_'+q,t,(pole[0]*x+.35*x,pole[1],pole[2]));dirn is not None and s.aim('hand_'+q,dirn,twist*x);return s
    def foot(s,q,t,pole=(0,-1,0),flat_=True):
        x=1 if q=='l' else -1;s._ik('thigh_'+q,'calf_'+q,t,(.12*x,-1,0));d=s.rig.data.bones['foot_'+q];s.aim('foot_'+q,d.matrix_local.col[1].to_3d()) if flat_ else 0;return s
    def curl(s,q,a=.5,thumb=.3):
        for f in('index','middle','ring','pinky'):
            for j in('01','02','03'):b=s.rig.pose.bones[f'{f}_{j}_{q}'];b.rotation_mode='XYZ';b.rotation_euler=(a*(.7 if j=='01' else 1),0,0)
        for j in('02','03'):b=s.rig.pose.bones[f'thumb_{j}_{q}'];b.rotation_mode='XYZ';b.rotation_euler=(thumb,0,0)
        s.PM={};return s
    def stand(s,wide=.085,arms=.12):
        k=s.h/1.75
        for q,x in(('l',1),('r',-1)):s.foot(q,(x*wide*k,s.rig.data.bones['foot_'+q].head_local.y,s.rig.data.bones['foot_'+q].head_local.z));s.aim('upperarm_'+q,(x*arms*1.35,.10,-1));s.aim('lowerarm_'+q,(x*arms*.6,-.16,-1));s.aim('hand_'+q,(x*.02,-.14,-1));s.curl(q,.28)
        return s
    def pose(s,**k):
        for n,r in k.items():
            b=s.rig.pose.bones[n];b.rotation_mode='XYZ';b.rotation_euler=r
        return s
    def face(s,**k):
        for n,v in k.items():
            for a in([n] if n in FACE else[n+'Left',n+'Right']):
                for o in s.objs:
                    if o.data.shape_keys and a in o.data.shape_keys.key_blocks:o.data.shape_keys.key_blocks[a].value=v
        return s
def human(gender=1,age=.6,muscle=.5,weight=.5,height=.5,prop=.65,race=None,skin_='middleage_caucasian_male',tint=(1,1,1),gray=0,details={},wear=(),hair=None,haircol=None,brows='mindfront_eyebrows_01',browcol=None,eye='brown',lashes='mindfront_eyelashes_01',beard=None,face=True,sub=1,name='human',rough=.46,warp=None,skinf=None,eyef=None,slim=.80,waist=.90):
    V0,uv,F,G=base();V_=V0.copy();macro(V_,gender,age,muscle,weight,height,prop,race);detail(V_,details);warp and warp(V_,G);H=Human();H.objs=[];ground=V_[G['body'],1].min();FT={}
    if face:
        for n in FACE:
            I,X=readt(f'{X_}/faceunits01/targets/faceunits/{n}.target');Z=np.zeros_like(V_);Z[I]=X;FT[n]=Z
    off=np.array([0,ground,0]);hide=set();W=json.load(open(D+'/rigs/standard/weights.game_engine.json'))['weights'];WM={b:(lambda a:(a[I_:=np.array([q[0] for q in p],int)].__setitem__(slice(None),0),a)[1])(np.zeros(len(V_))) if False else None for b,p in W.items()}
    bn=list(W);WA=np.zeros((len(V_),len(bn)),np.float32)
    for j,b in enumerate(bn):
        if W[b]:q=np.array(W[b]);WA[q[:,0].astype(int),j]=q[:,1]
    def bind(o,A,keys=None):
        A=A/np.maximum(A.sum(1,keepdims=True),1e-6)
        for j,b in enumerate(bn):
            I=np.where(A[:,j]>.004)[0]
            if len(I):
                g=o.vertex_groups.new(name=b)
                for i in I:g.add([int(i)],float(A[i,j]),'REPLACE')
        if keys:
            o.shape_key_add(name='Basis',from_mix=False);b0=np.zeros(len(o.data.vertices)*3);o.data.vertices.foreach_get('co',b0)
            for n,dl in keys.items():
                if np.abs(dl).max()<1e-5:continue
                k=o.shape_key_add(name=n,from_mix=False);k.value=0;k.data.foreach_set('co',b0+dl.ravel())
        H.objs.append(o);return o
    def add(n,m,kind='',push=0,sb_=0,solid=0,smooth=0):
        p=find(n);h=mhclo(p);co=fit(h,V_);v,u,f,t=objf(os.path.join(h['dir'],h['obj_file']));K=None
        if face and co[:,1].max()>V_[G['body'],1].max()-4.2:K={k:cv((Z[h['i']]*h['w'][...,None]).sum(1)) for k,Z in FT.items()}
        o=mk(n,cv(co-off),f,u,t,m(p,h) if callable(m) else m);A=(WA[h['i']]*np.abs(h['w'])[...,None]).sum(1);bind(o,A,K);hide.update(h['del']);
        if smooth:q=o.modifiers.new('sm','SMOOTH');q.factor=.5;q.iterations=smooth
        if push:q=o.modifiers.new('p','DISPLACE');q.strength=push;q.mid_level=0
        if solid:q=o.modifiers.new('s','SOLIDIFY');q.thickness=solid;q.offset=-1
        if sb_:q=o.modifiers.new('sub','SUBSURF');q.levels=q.render_levels=sb_
        return o
    mf=lambda **k:(lambda p,h:clothmat(os.path.join(h['dir'],h['material']),os.path.basename(h['dir']),**k))
    for w in wear:
        w=(w,{}) if isinstance(w,str) else w;k=dict(w[1]);a={q:k.pop(q) for q in('push','sb_','solid','smooth') if q in k};add(w[0],mf(**k),**a)['worn']=1
    # eyes: textured ball under a wet clear shell
    em,et,eb=shader('eye');im=nd(et,'ShaderNodeTexImage');im.image=tex(f'{X_}/makehuman_system_assets/eyes/materials/{eye}_eye.png');eh=nd(et,'ShaderNodeHueSaturation');eh.inputs['Hue'].default_value=.525 if eye=='brown' else .5;eh.inputs['Saturation'].default_value=.62 if eye=='brown' else .9;et.links.new(im.outputs[0],eh.inputs['Color']);et.links.new(eh.outputs[0],eb.inputs['Base Color']);eb.inputs['Roughness'].default_value=.08;eb.inputs['Coat Weight'].default_value=1;eb.inputs['Coat Roughness'].default_value=.02;eb.inputs['Subsurface Weight'].default_value=0;eb.inputs['Subsurface Scale'].default_value=.004;add('low-poly',eyef() if eyef else em,sb_=1)
    if hair:h=(hair,{}) if isinstance(hair,str) else hair;k=dict(h[1]);a={q:k.pop(q) for q in('push',) if q in k};add(h[0],mf(kind='hair',tint=haircol,**k),**a)
    if brows:add(brows,mf(kind='hair',tint=browcol or haircol))
    if lashes:add(lashes,mf(kind='hair',tint='#1a1412'))
    if beard:add(beard[0],mf(kind='hair',tint=beard[1]))
    tb=[q for q in glob.glob(f'{X_}/makehuman_system_assets/teeth/*/*.mhclo')];add(os.path.basename(os.path.dirname(sorted(tb)[0])),mf(kind='x',rough=.25))
    BF=[(i,t) for g,i,t in F if g=='body' and not all(q in hide for q in i)];used=sorted({q for i,_ in BF for q in i});H.used=np.array(used);mp={q:j for j,q in enumerate(used)};o=mk('body',cv(V_[used]-off),[[mp[q] for q in i] for i,_ in BF],uv,[t for _,t in BF],skinf(skin(skin_)) if skinf else skinmat(skin(skin_),tint,gray=gray,rough=rough));bind(o,WA[used],{k:cv(Z[used]) for k,Z in FT.items()} if face else None);q=o.modifiers.new('sub','SUBSURF');q.levels=q.render_levels=sub
    # skeleton from the joint cubes of the shaped body
    R_=json.load(open(D+'/rigs/standard/rig.game_engine.json'));a=bpy.data.armatures.new('rig');r=link(bpy.data.objects.new('rig',a));bpy.context.view_layer.objects.active=r;bpy.ops.object.mode_set(mode='EDIT')
    def pt(e):
        st=e.get('strategy')
        if st=='CUBE':return cv(V_[G[e['cube_name']]].mean(0)-off)
        if st=='VERTEX':return cv(V_[e['vertex_index']]-off)
        if st=='MEAN':return cv(V_[e['vertex_indices']].mean(0)-off)
        return np.array(e['default_position'])
    for n,b in R_.items():e=a.edit_bones.new(n);e.head,e.tail=pt(b['head']),pt(b['tail']);e.roll=b.get('roll',0)
    for n,b in R_.items():
        if b.get('parent'):a.edit_bones[n].parent=a.edit_bones[b['parent']]
    bpy.ops.object.mode_set(mode='OBJECT');r.hide_render=True;H.rig=r;H.root=r;H.h=float(cv(V_[G['body']]-off)[:,2].max());H.name=name
    for o in [o for o in H.objs if o.get('worn')]:tailor(o,r,slim,waist)
    [tailor(o,r,slim-.09,waist-.04) for o in H.objs if o.name.startswith('body')] if wear else 0
    for o in H.objs:o.parent=r;m=o.modifiers.new('rig','ARMATURE');m.object=r;o.modifiers.move(len(o.modifiers)-1,0)
    return H
def tailor(o,r,slim,waist):
    "take the clothes in: sleeves towards the arm bones, the trunk towards the spine"
    n=len(o.data.vertices);v=np.zeros(n*3);o.data.vertices.foreach_get('co',v);v=v.reshape(-1,3);N={g.index:g.name for g in o.vertex_groups};W={k:np.zeros(n) for k in N.values()}
    for i,q in enumerate(o.data.vertices):
        for g in q.groups:W[N[g.group]][i]=g.weight
    d=np.zeros_like(v)
    for q in 'lr':
        for b in('upperarm_','lowerarm_'):
            w=W.get(b+q)
            if w is None:continue
            B=r.data.bones[b+q];a=np.array(B.head_local);c=np.array(B.tail_local)-a;t=np.clip((v-a)@c/(c@c),0,1);p=a+t[:,None]*c;fade=np.where(t>.8,1-(t-.8)*3.2,1) if b[0]=='l' else 1;d+=(p-v)*((1-slim)*w*fade)[:,None]
        w=W.get('clavicle_'+q)
        if w is not None:d[:,2]-=w*.012
    c=sum(W.get(k,0) for k in('spine_01','spine_02','pelvis'));c=c+.5*W.get('spine_03',0)+.6*(W.get('thigh_l',0)+W.get('thigh_r',0))*(v[:,2]>r.data.bones['thigh_l'].head_local.z-.18);d[:,0]-=v[:,0]*c*(1-waist);x=(v+d).ravel()
    if o.data.shape_keys:
        for k in o.data.shape_keys.key_blocks:q=np.zeros(n*3);k.data.foreach_get('co',q);k.data.foreach_set('co',q+d.ravel())
    o.data.vertices.foreach_set('co',x);o.data.update()
def _hairmat(col,gray=0,rough=.32):
    m=bpy.data.materials.new('strands')
    try:m.use_nodes=True
    except Exception:pass
    t=m.node_tree;t.nodes.clear();o=nd(t,'ShaderNodeOutputMaterial');h=nd(t,'ShaderNodeBsdfHairPrincipled');i=nd(t,'ShaderNodeHairInfo');r=nd(t,'ShaderNodeValToRGB');h.parametrization='COLOR'
    r.color_ramp.interpolation='CONSTANT';c=np.array(hx(col));r.color_ramp.elements[0].color=(*c,1);e=r.color_ramp.elements[1];e.position=max(.001,1-gray);e.color=(.62,.61,.59,1);t.links.new(i.outputs['Random'],r.inputs[0]);t.links.new(r.outputs[0],h.inputs['Color']);h.inputs['Roughness'].default_value=rough;h.inputs['Radial Roughness'].default_value=.4;t.links.new(h.outputs[0],o.inputs[0]);return m
def strands(H,n=14000,length=.022,col='#1a120c',gray=0,comb=(0,-.2,-.35),curl=0,wild=.25,zone='scalp',lift=.5,taper=.4,rad=.00007,front=.815,fade=.35,part=0,seed=1,sleek=0,side=0):
    "real hair: thousands of separate strands rooted in the skin. zone: scalp or beard"
    B=[o for o in H.objs if o.name.startswith('body')][0];g=np.random.default_rng(seed);me=B.data;N=len(me.vertices);v=np.zeros(N*3);me.vertices.foreach_get('co',v);v=v.reshape(-1,3);top=v[:,2].max();hd=v[v[:,2]>top-.22];cx=0;cy=(hd[:,1].min()+hd[:,1].max())/2;ry=(hd[:,1].max()-hd[:,1].min())/2;me.calc_loop_triangles();T=np.array([t.vertices[:] for t in me.loop_triangles]);C_=v[T].mean(1);hh=.225
    def inz(p,j=0):
        z=(p[:,2]-(top-hh))/hh;a=np.degrees(np.arctan2(np.abs(p[:,0]),-(p[:,1]-cy)));
        if zone=='scalp':h=np.interp(a,[0,28,48,62,72,86,100,116,140,180],[front,front+.005,front-.06,front-.15,.52,.50,.60,.42,.20,.14]);ear=(np.abs(p[:,0])>.0755)&(z<.62);return (z>h+j)&~ear,np.clip((z-h)/.2,0,1)
        h=np.interp(a,[0,30,55,75,90],[.255,.30,.34,.46,.52]);lo=np.interp(a,[0,40,90],[.02,.03,.12]);mou=(np.abs(p[:,0])<.034)&(z>.19)&(z<.285)&(p[:,1]<cy-ry*.75);mo=(np.abs(p[:,0])<.036)&(z>.268)&(z<.315)&(p[:,1]<cy-ry*.7);return (((z<h)&(z>lo)&(a<88)&~mou)|mo)&(p[:,1]<cy+.01),np.clip((h-z)/.1,0,1)
    ok=(C_[:,2]>top-hh*1.05);ok&=inz(C_,-.03)[0];T=T[ok];a,b,c=v[T[:,0]],v[T[:,1]],v[T[:,2]];nr=np.cross(b-a,c-a);ar=np.linalg.norm(nr,axis=1);k=g.choice(len(T),n,p=ar/ar.sum());u=g.random((n,2));f=u.sum(1)>1;u[f]=1-u[f];p=a[k]+u[:,:1]*(b-a)[k]+u[:,1:]*(c-a)[k];nr=(nr/np.maximum(ar[:,None],1e-9))[k];q,ed=inz(p,g.uniform(-.02,.02,n));p,nr,ed=p[q],nr[q],ed[q];n=len(p);S_=7;t=np.linspace(0,1,S_)
    L=length*(1-fade*(1-ed))*g.uniform(.7,1.1,n);cb=np.array(comb,float)
    if part:cb=cb*np.ones((n,1));cb[:,0]+=np.sign(p[:,0]-part)*.5
    fl=np.array([[noise.noise(V(q_*22)),noise.noise(V(q_*22+9)),noise.noise(V(q_*22+19))] for q_ in p]);d0=nr*lift+cb*.35+g.normal(0,wild*.4,(n,3))+fl*wild;d1=cb+nr*.12+fl*wild*1.6+g.normal(0,wild*.35,(n,3));P=np.zeros((n,S_,3));P[:,0]=p-nr*.001;cur=P[:,0].copy();ph=g.random(n)*6.28+fl[:,0]*9
    e1=np.cross(nr,[0,0,1.]);e1/=np.maximum(np.linalg.norm(e1,axis=1,keepdims=True),1e-6);e2=np.cross(nr,e1)
    if sleek:
        # combed flat: every strand walks back over the skull itself, held a few millimetres off the skin
        from scipy.spatial import cKDTree
        S_=12;t=np.linspace(0,1,S_);j=g.choice(len(T),60000,p=ar/ar.sum());uu=g.random((60000,2));ff=uu.sum(1)>1;uu[ff]=1-uu[ff];sk=a[j]+uu[:,:1]*(b-a)[j]+uu[:,1:]*(c-a)[j];sn=np.cross(b-a,c-a);sn=(sn/np.maximum(np.linalg.norm(sn,axis=1,keepdims=True),1e-12))[j];KT=cKDTree(sk);P=np.zeros((n,S_,3));P[:,0]=p-nr*.001;cur=p.copy();hz=np.clip((p[:,2]-(top-hh))/hh,0,1);vol=sleek*(.25+.75*ed)*g.uniform(.25,1.0,n);way=np.array([noise.noise(V((q_[0]*70,q_[2]*18,3+q_[1]*18))) for q_ in p])
        for s in range(1,S_):
            w=t[s];di,ix=KT.query(cur,k=6);N_=sn[ix].mean(1);N_/=np.linalg.norm(N_,axis=1,keepdims=True);Q=sk[ix].mean(1);back=np.clip((cur[:,1]-cy)/ry,-1,1);up=np.clip((cur[:,2]-(top-.09))/.09,0,1);F=np.stack([side*up*(back<.3)+way*.16-np.sign(p[:,0])*.10*np.clip(back,0,1),1.0-.75*np.clip(back,0,1),-(1-up)*.55-1.5*np.clip(back,0,1)**2],1)+g.normal(0,wild*.05,(n,3));F-=N_*(F*N_).sum(1,keepdims=True);F/=np.maximum(np.linalg.norm(F,axis=1,keepdims=True),1e-6);cur=cur+F*(L/(S_-1))[:,None];on=((cur-Q)*N_).sum(1,keepdims=True);cur=cur-N_*on+N_*(vol*min(1,w*3.2)*(1-.35*w))[:,None]+N_*.0004;P[:,s]=cur
    for s in range(1,0 if sleek else S_):
        w=t[s];d=d0*(1-w)+d1*w;tn=(d*nr).sum(1,keepdims=True);d=d-nr*np.minimum(tn,0)*1.05+nr*.05;d/=np.linalg.norm(d,axis=1,keepdims=True);cur=cur+d*(L/(S_-1))[:,None];P[:,s]=cur
        if curl:P[:,s]+=curl*(e1*np.cos(ph+s*1.7)[:,None]+e2*np.sin(ph+s*1.7)[:,None])*w**.5
    hc=bpy.data.hair_curves.new('strands');hc.add_curves([S_]*n);hc.attributes['position'].data.foreach_set('vector',P.ravel()) if 'position' in hc.attributes else hc.points.foreach_set('position',P.ravel());ra=hc.attributes.get('radius') or hc.attributes.new('radius','FLOAT','POINT');ra.data.foreach_set('value',np.tile(rad*(1-taper*t),n));hc.materials.append(_hairmat(col,gray));o=link(bpy.data.objects.new('strands',hc));o.parent=H.rig;o.parent_type='BONE';o.parent_bone='head';bn=H.rig.data.bones['head'];o.matrix_parent_inverse=(bn.matrix_local@Matrix.Translation((0,bn.length,0))).inverted();H.strands=getattr(H,'strands',[])+[o];return o
@functools.lru_cache(None)
def beardpaint():
    "the weight paint, 0..1 for every point of the base head (same for every person). Lips and the inside of the mouth are painted out"
    V0,_,F,G=base();x,y,z=np.abs(V0[:,0]),V0[:,1],V0[:,2];a=np.degrees(np.arctan2(x,z-.55));st=lambda lo,hi,q:(lambda t:t*t*(3-2*t))(np.clip((q-lo)/(hi-lo),0,1))
    top=np.interp(a,[0,14,20,30,45,62,76,90],[6.46,6.50,6.66,6.70,6.72,6.84,7.12,7.20]);bot=np.interp(a,[0,40,90],[6.10,6.16,6.42]);jaw=(1-st(-.03,.06,y-top))*st(-.02,.12,y-bot)*(1-st(84,94,a))
    mou=st(6.70,6.75,y)*(1-st(6.875-.22*x.clip(.0,.4),6.93-.22*x.clip(.0,.4),y))*(1-st(.32,.40,x))*(z>1.15);side=(1-st(.05,.09,np.abs(x-.325)))*st(6.44,6.52,y)*(1-st(6.74,6.80,y))*(z>1.15);w=np.maximum(np.maximum(jaw,mou),side)
    lip=np.zeros(len(V0))
    for n in('upperlip-volume','lowerlip-volume','lowerlip-height'):
        I,X=readt(D+f'/targets/mouth/mouth-{n}-incr.target.gz');m=np.linalg.norm(X,axis=1);np.maximum.at(lip,I,m/m.max())
    w*=1-st(.10,.30,lip);w[(x<.24)&(y>6.47)&(y<6.725)]=0;w[(x<.34)&(y>6.40)&(y<6.80)&(z<1.36-1.0*x)]=0;w[(x>.70)&(y>6.75)]=0;return w
def beard(H,col='#2a221c',gray=0,amount=.6,thick=0):
    "grow a beard by weight paint: it is part of the skin, so it follows the jaw and lips. amount .3 shadow, .6 stubble, 1 full; thick = metres it stands off the face"
    o=[o for o in H.objs if o.name.startswith('body')][0];w=beardpaint()[H.used];g=o.vertex_groups.new(name='beard');[g.add([int(i)],float(w[i]),'REPLACE') for i in np.where(w>.004)[0]];at=o.data.attributes.new('beard','FLOAT','POINT');at.data.foreach_set('value',w.astype(np.float32))
    if thick:q=o.modifiers.new('beard','DISPLACE');q.vertex_group='beard';q.strength=thick;q.mid_level=0;o.modifiers.move(len(o.modifiers)-1,0)
    m=o.data.materials[0];t=m.node_tree;L=t.links.new;b=[n for n in t.nodes if n.type=='BSDF_PRINCIPLED'][0];A=nd(t,'ShaderNodeAttribute',attribute_name='beard');tc=nd(t,'ShaderNodeTexCoord');mp=nd(t,'ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,.30);L(tc.outputs['Object'],mp.inputs[0])
    wv=nd(t,'ShaderNodeTexNoise');wv.inputs['Scale'].default_value=90;L(tc.outputs['Object'],wv.inputs['Vector']);ad=nd(t,'ShaderNodeVectorMath',operation='MULTIPLY_ADD');L(wv.outputs[1],ad.inputs[0]);ad.inputs[1].default_value=(.0035,.0035,.002);L(mp.outputs[0],ad.inputs[2])
    v=nd(t,'ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=1050 if not thick else 1700;L(ad.outputs[0],v.inputs['Vector']);M=lambda op,x,y,c=None:(lambda n:([L(q,n.inputs[i]) if hasattr(q,'links') else setattr(n.inputs[i],'default_value',q) for i,q in enumerate((x,y,c)) if q is not None],n.outputs[0])[1])(nd(t,'ShaderNodeMath',operation=op))
    pn=nd(t,'ShaderNodeTexNoise');pn.inputs['Scale'].default_value=75;L(tc.outputs['Object'],pn.inputs['Vector']);W_=M('MULTIPLY',A.outputs['Fac'],M('MULTIPLY_ADD',pn.outputs[0],.7,.65));hair=nd(t,'ShaderNodeMapRange');hair.inputs[1].default_value=.52;hair.inputs[2].default_value=.22;L(v.outputs[0],hair.inputs[0]);cov=M('MINIMUM',M('MULTIPLY',W_,M('MULTIPLY_ADD',hair.outputs[0],amount*.75,amount*.35+max(0,amount-.7)*1.3)),1.0)
    rp=nd(t,'ShaderNodeSeparateColor');L(v.outputs['Color'],rp.inputs[0]);gr=nd(t,'ShaderNodeMix',data_type='RGBA');gr.inputs[6].default_value=(*hx(col),1);gr.inputs[7].default_value=(.42,.41,.39,1);L(M('LESS_THAN',rp.outputs[0],gray),gr.inputs[0]);mx=nd(t,'ShaderNodeMix',data_type='RGBA');L(cov,mx.inputs[0]);L(b.inputs['Base Color'].links[0].from_socket,mx.inputs[6]);L(gr.outputs[2],mx.inputs[7]);L(mx.outputs[2],b.inputs['Base Color'])
    bp=nd(t,'ShaderNodeBump');bp.inputs['Distance'].default_value=.0008+thick*.35;L(M('MULTIPLY',hair.outputs[0],cov),bp.inputs['Height']);L(b.inputs['Normal'].links[0].from_socket,bp.inputs['Normal']);L(bp.outputs[0],b.inputs['Normal']);H.beard=w;return H
def hdri(name,strength=1,rot=0):
    w=bpy.context.scene.world;t=w.node_tree;b=[n for n in t.nodes if n.type=='BACKGROUND'][0];e=nd(t,'ShaderNodeTexEnvironment');e.image=bpy.data.images.load(f'{AS}/hdri/{name}.hdr');c=nd(t,'ShaderNodeTexCoord');m=nd(t,'ShaderNodeMapping');m.inputs['Rotation'].default_value=(0,0,rot);t.links.new(c.outputs['Generated'],m.inputs[0]);t.links.new(m.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],b.inputs[0]);b.inputs[1].default_value=strength
