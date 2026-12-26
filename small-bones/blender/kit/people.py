"""people.py - humans with sculpted faces, layered clothes and a real skeleton.
person(...) -> Actor. Actor.hand('L',(x,y,z)), .foot, .look, .face(brow,smile,lid), all keyframeable."""
from races import *
from races import _ring
import sb
B_={'pelvis':((0,.0,.93),(0,.0,1.06),None),'spine':((0,.0,1.06),(0,.01,1.26),'pelvis'),'chest':((0,.01,1.26),(0,.015,1.455),'spine'),'neck':((0,.015,1.455),(0,-.005,1.545),'chest'),'head':((0,-.005,1.545),(0,-.005,1.80),'neck')}
for s_,x_ in(('L',1),('R',-1)):
    B_.update({'upper'+s_:((x_*.178,.015,1.415),(x_*.235,.030,1.145),'chest'),'fore'+s_:((x_*.235,.030,1.145),(x_*.265,-.030,.905),'upper'+s_),'hand'+s_:((x_*.265,-.030,.905),(x_*.272,-.055,.80),'fore'+s_),'thigh'+s_:((x_*.092,.0,.92),(x_*.100,-.012,.505),'pelvis'),'shin'+s_:((x_*.100,-.012,.505),(x_*.103,.030,.085),'thigh'+s_),'foot'+s_:((x_*.103,.030,.085),(x_*.110,-.13,.03),'shin'+s_),
    'lid'+s_:((x_*.0325,-.066,1.645),(x_*.0325,-.12,1.645),'head'),'brow'+s_:((x_*.035,-.10,1.672),(x_*.035,-.13,1.672),'head'),'mouth'+s_:((x_*.026,-.10,1.568),(x_*.026,-.13,1.568),'head')})
SKIN=lambda c=0:mat('hskin',None,rough=.48,sss=.05,bump=.03,bscale=120)
def fab(b=.22,sc=260,r=.86):return mat('fabric',None,rough=r,sheen=.25,bump=b,bscale=sc)
def armature(name='rig'):
    a=bpy.data.armatures.new(name);o=link(bpy.data.objects.new(name,a));bpy.context.view_layer.objects.active=o;bpy.ops.object.mode_set(mode='EDIT')
    for n,(h,t,p) in B_.items():
        e=a.edit_bones.new(n);e.head,e.tail=h,t;
        if p:e.parent=a.edit_bones[p]
    bpy.ops.object.mode_set(mode='OBJECT');o.hide_render=True
    for b in o.pose.bones:b.rotation_mode='XYZ'
    return o
def _cap(X,a,b):a,b=np.array(a),np.array(b);d=b-a;t=np.clip(((X-a)@d)/(d@d),0,1);return np.linalg.norm(X-a-t[:,None]*d,axis=1)
def _co(o):v=np.zeros(len(o.data.vertices)*3);o.data.vertices.foreach_get('co',v);v=v.reshape(-1,3);M=np.array(o.matrix_basis);return v@M[:3,:3].T+M[:3,3]
RAD={'pelvis':.15,'spine':.13,'chest':.16,'neck':.055,'head':.10,'upper':.055,'fore':.042,'hand':.035,'thigh':.085,'shin':.055,'foot':.045}
def weigh(o,only=None,face=False):
    X=_co(o);N=list(only) if only else [b for b in B_ if b[:3] not in('lid','bro','mou')]
    W=np.stack([np.exp(-np.clip(_cap(X,*B_[b][:2])-RAD[b.rstrip('LR') if b[-1] in 'LR' else b]*.6,0,None)**2/(2*.028**2))+1e-12 for b in N],1)
    # each side keeps to itself
    for j,b in enumerate(N):
        if b[-1] in 'LR' and b!='head':s=1 if b[-1]=='L' else -1;W[:,j]*=1/(1+np.exp(-(X[:,0]*s)/.012))
        if b.startswith(('upper','fore','hand')):W[:,j]*=np.where((np.abs(X[:,0])<.15),.02,1)
    W/=W.sum(1,keepdims=True);W[W<.04]=0;W/=W.sum(1,keepdims=True)
    for j,b in enumerate(N):
        g=o.vertex_groups.new(name=b)
        for i in np.where(W[:,j]>0)[0]:g.add([int(i)],float(W[i,j]),'REPLACE')
    return o
def rigid(o,bone):g=o.vertex_groups.new(name=bone);g.add(list(range(len(o.data.vertices))),1,'REPLACE');return o
def facew(o):
    "head skin: mostly head, with soft pulls at the brows and mouth corners"
    X=_co(o);h=o.vertex_groups.new(name='head');G={}
    for b in('browL','browR','mouthL','mouthR'):
        c=np.array(B_[b][0]);r=np.array([.024,.05,.013]) if b[:2]=='br' else np.array([.016,.04,.013]);G[b]=.9*np.exp(-(((X-c)/r)**2).sum(1)/2)*(X[:,1]<-.03)
    T=sum(G.values());n=np.where(X[:,2]<1.525,np.clip((1.525-X[:,2])/.05,0,1),0);gn=o.vertex_groups.new(name='neck')
    for b,w in G.items():
        g=o.vertex_groups.new(name=b)
        for i in np.where(w>.02)[0]:g.add([int(i)],float(w[i]/max(1,T[i])),'REPLACE')
    for i in range(len(X)):h.add([i],float(max(0,1-T[i])*(1-n[i])),'REPLACE');n[i]>0 and gn.add([i],float(n[i]),'REPLACE')
    return o
class Actor:
    def __init__(s,rig,objs,h):
        s.rig=rig;s.objs=objs;s.h=h;s.root=link(bpy.data.objects.new('actor',None));rig.parent=s.root;s.root.scale=(h,)*3;s.t={}
        for o in objs:
            if o.parent is None:o.parent=s.root
            m=o.modifiers.new('rig','ARMATURE');m.object=rig;o.modifiers.move(len(o.modifiers)-1,0)
        for q,x in(('L',1),('R',-1)):
            for lim,b,tip,pole in(('hand','fore','hand',(x*.55,.9,1.0)),('foot','shin','foot',(x*.16,-1.6,.6))):
                e=link(bpy.data.objects.new(lim+q,None));e.parent=s.root;e.location=B_[tip+q][0];p=link(bpy.data.objects.new(lim+'P'+q,None));p.parent=s.root;p.location=pole;c=rig.pose.bones[b+q].constraints.new('IK');c.target=e;c.pole_target=p;c.chain_count=2;c.use_stretch=False;s.t[lim+q]=e;s.t[lim+'P'+q]=p
                h_,t_=V(B_[('upper' if lim=='hand' else 'thigh')+q][0]),V(B_[('upper' if lim=='hand' else 'thigh')+q][1]);bone=rig.data.bones[('upper' if lim=='hand' else 'thigh')+q]
                ch=V(B_[tip+q][0])-h_;pr=V(pole)-h_;n=ch.normalized();pr=(pr-n*pr.dot(n)).normalized();xa=bone.matrix_local.to_3x3().col[0];xa=(xa-n*xa.dot(n)).normalized();ang=math.atan2(n.dot(xa.cross(pr)),xa.dot(pr));c.pole_angle=ang if 0 else -ang
                e.empty_display_size=.05
        s._pole()
    def _pole(s):
        "find the pole angle that leaves the rest pose undisturbed"
        for q in 'LR':
            for lim,b,up in(('hand','fore','upper'),('foot','shin','thigh')):
                c=s.rig.pose.bones[b+q].constraints['IK'];best=None;rest=V(B_[b+q][0])
                for k in range(24):
                    c.pole_angle=-PI+k*PI/12;bpy.context.view_layer.update();e=(s.rig.pose.bones[b+q].head-rest).length+.3*(1-s.rig.pose.bones[up+q].matrix.to_quaternion().dot(s.rig.data.bones[up+q].matrix_local.to_quaternion())**2)
                    if best is None or e<best[0]:best=(e,c.pole_angle)
                c.pole_angle=best[1]
        bpy.context.view_layer.update()
    def k(s,o,f,*p):
        if f is not None:[o.keyframe_insert(q,frame=f) for q in p]
        return s
    def at(s,loc=None,rot=None,f=None):
        if loc is not None:s.root.location=loc
        if rot is not None:s.root.rotation_euler=(0,0,rot)
        return s.k(s.root,f,'location','rotation_euler')
    def hand(s,q,p,rot=None,f=None,elbow=None):
        s.t['hand'+q].location=p;s.k(s.t['hand'+q],f,'location')
        if elbow:s.t['handP'+q].location=elbow;s.k(s.t['handP'+q],f,'location')
        if rot is not None:b=s.rig.pose.bones['hand'+q];b.rotation_euler=rot;s.k(b,f,'rotation_euler')
        return s
    def foot(s,q,p,f=None,rot=None):
        s.t['foot'+q].location=p;s.k(s.t['foot'+q],f,'location')
        if rot is not None:b=s.rig.pose.bones['foot'+q];b.rotation_euler=rot;s.k(b,f,'rotation_euler')
        return s
    def bone(s,n,rot,f=None,loc=None):
        b=s.rig.pose.bones[n];b.rotation_euler=rot
        if loc is not None:b.location=loc
        return s.k(b,f,'rotation_euler',*(['location'] if loc is not None else []))
    def look(s,yaw=0,pitch=0,roll=0,f=None):
        "yaw + = to their left, pitch + = down"
        s.bone('neck',(pitch*.35,yaw*.35,roll*.4),f);return s.bone('head',(pitch*.65,yaw*.65,roll*.6),f)
    def lean(s,fwd=0,yaw=0,f=None):s.bone('spine',(fwd*.5,yaw*.4,0),f);return s.bone('chest',(fwd*.5,yaw*.6,0),f)
    def face(s,brow=0,worry=0,smile=0,lid=0,f=None):
        "brow: up +/down - ; worry: inner ends up + / angry - ; smile + / frown - ; lid 0 open .. 1 shut"
        for q,x in(('L',1),('R',-1)):
            b=s.rig.pose.bones['brow'+q];b.location=(0,0,0);M=s.rig.data.bones['brow'+q].matrix_local.to_3x3().inverted();b.location=M@V((-x*max(0,-worry)*.004,0,brow*.006+0));b.rotation_euler=(0,-worry*.30*x,0);s.k(b,f,'location','rotation_euler')
            b=s.rig.pose.bones['mouth'+q];M=s.rig.data.bones['mouth'+q].matrix_local.to_3x3().inverted();b.location=M@V((x*.004*max(0,smile),0,.0065*smile));s.k(b,f,'location')
            b=s.rig.pose.bones['lid'+q];b.rotation_euler=(-lid*.95,0,0);s.k(b,f,'rotation_euler')
        return s
    def sit(s,seat=.50,f=None):
        d=seat+.075-.92;s.bone('pelvis',(0,0,0),f,loc=s.rig.data.bones['pelvis'].matrix_local.to_3x3().inverted()@V((0,0,d)))
        for q,x in(('L',1),('R',-1)):s.foot(q,(x*.12,-.40,.085),f)
        return s
    def blink(s,frames,lid=0):
        for f in frames:
            for df,v in((-2,lid),(0,1),(2,lid)):
                for q in 'LR':b=s.rig.pose.bones['lid'+q];b.rotation_euler=(-v*.95,0,0);b.keyframe_insert('rotation_euler',frame=f+df)
        return s
def head(sk,sex='m',age=0,jaw=1,nose=1,lip=None,hair='short',hc='#1a1412',beard=None,brow=None,eyec='#4a2e18',wide=1,glasses=0,seed=1):
    O=[];z=1.62;d=np.array(hx(sk));dk=tuple(d*.72);lp=hx(lip) if lip else tuple(d*np.array([.80,.52,.50]));f=sex=='f';n=Clay(.022);w=wide
    n.ell((0,.010,z+.062),(.074*w,.094,.084),sk).ell((0,-.030,z-.005),(.063*w,.072,.080),sk,k=.03).cap((0,-.050,z-.070),(0,-.062,z-.088),.036*jaw*(.88 if f else 1),.025*jaw,sk,k=.03).ell((.047*w,-.016,z-.052),(.016*jaw,.036,.028),sk,sym=True,k=.03)
    n.ell((.043*w,-.062,z-.012),(.021,.022,.015),sk,sym=True,k=.026).cap((.012,-.088,z+.044),(.052*w,-.070,z+.045),.0095 if f else .0125,.008,sk,sym=True,k=.016)
    n.cap((0,-.088,z+.032),(0,-.108-.004*nose,z-.018),.0068,.0088*nose,sk,k=.012).ell((.0095,-.100,z-.022),(.0072*nose,.0085,.0062),sk,sym=True,k=.007)
    n.ell((0,-.077,z-.048),(.030,.013,.020),sk,k=.028)
    n.cap((-.0215,-.0865,z-.0525),(0,-.0960,z-.0490),.0034,.0050,lp,k=.006).cap((0,-.0960,z-.0490),(.0215,-.0865,z-.0525),.0050,.0034,lp,k=.006).cap((-.016,-.0880,z-.0595),(.016,-.0880,z-.0595),.0046,.0046,lp,k=.007).ell((0,-.0925,z-.0592),(.014,.006,.0050),lp,k=.006).ell((0,-.1010,z-.0543),(.022,.013,.0012),tuple(d*.25),cut=True,k=.003)
    n.ell((0,-.084,z-.088),(.017,.014,.011),sk,k=.014)
    n.ell((.0325,-.092,z+.0245),(.0185,.020,.0125),sk,sym=True,cut=True,k=.010)
    n.cap((0,.012,z-.075),(0,.018,z-.175),.047 if not f else .040,.052 if not f else .045,sk,k=.03).ell((.075*w,.012,z+.005),(.010,.020,.031),sk,rot=(.15,0,.35),sym=True,k=.008).ell((.083*w,.008,z+.006),(.005,.011,.019),dk,rot=(.15,0,.35),sym=True,cut=True,k=.005)
    if age:
        n.cap((.020,-.094,z-.022),(.036,-.080,z-.055),.004,.003,sk,sym=True,k=.004)
        for q in range(3):n.cap((-.030,-.088+.004*q,z+.070+.013*q),(.030,-.088+.004*q,z+.070+.013*q),.0022,.0022,dk,cut=True,k=.004)
        n.ell((.032,-.086,z+.004),(.014,.008,.006),dk,sym=True,k=.008)
    if beard:n.ell((0,-.060,z-.085),(.050*jaw,.050,.036),beard,k=.012).ell((.056*w,-.018,z-.045),(.016,.034,.045),beard,sym=True,k=.012).cap((-.024,-.098,z-.040),(.024,-.098,z-.040),.0058,.0058,beard,k=.006)
    o=n.mesh(3300,190,SKIN(),name='face',jit=.018);facew(o);O.append(o)
    # eyes with lids that close
    for q,x in(('L',1),('R',-1)):
        e=blink_eye((x*.0325,-.0735,z+.0245),.0162,eyec,s=x,pupil=.45,rot=x*.06,lid=tuple(d*.93),open_=(.27 if not f else .33,.50),tilt=-.05,white='#d9d4cc',iw=.62,lidm=SKIN())
        for i,p in enumerate(e):apply(p);rigid(p,'lid'+q if i==2 else 'head');O.append(p)
        if f or 1:
            u=[(x*(.0325+.0165*C(a)),-.0735-.0165*S(1.0+.25*S(a)),z+.0245+.0085*S(a)*1.05) for a in np.linspace(.15,PI-.15,8)];l=tube(u,.0014 if f else .0009,4,'#0c0806');rigid(l,'lid'+q);O.append(l)
        bc=brow or hc;by=z+.0505;br=hull([(x*.013,-.1005,by-.004),(x*.014,-.1015,by+.0035),(x*.034,-.0965,by+.0085),(x*.034,-.0975,by+.0025),(x*.055,-.079,by+.002),(x*.054,-.082,by-.001),(x*.014,-.090,by),(x*.034,-.086,by+.005)],bc,mat('hair',None,rough=.5,coat=.2),0);rigid(br,'brow'+q);O.append(br)
    if glasses:
        for x in(1,-1):p=_ring((x*.033,-.102,z+.022),.0215,.0017,(PI/2,0,x*.10),'#22262e',mat('frame',None,rough=.3,metal=.6),n=20);rigid(p,'head');O.append(p);p=tube([(x*.053,-.098,z+.026),(x*.078,-.01,z+.020)],.0015,5,'#22262e');rigid(p,'head');O.append(p)
        p=tube([(-.012,-.106,z+.026),(0,-.109,z+.028),(.012,-.106,z+.026)],.0015,5,'#22262e');rigid(p,'head');O.append(p)
    for p in hairdo(hair,hc,z,w,seed):rigid(p,'head');O.append(p)
    return O
def hairdo(kind,c,z,w=1,seed=1):
    if kind in(None,'bald'):return[]
    H=mat('hair',None,rough=.5,coat=.2);g=random.Random(seed);cl=tuple(np.array(hx(c))*1.35);n=Clay(.02);O=[]
    if kind=='afro':
        n.ell((0,.022,z+.095),(.112*w,.115,.095),c)
        for i in range(60):a=g.uniform(0,6.28);t=math.acos(g.uniform(-.15,1));p=V((C(a)*S(t)*.108*w,.022+S(a)*S(t)*.112,z+.095+C(t)*.092));(p.y<-.055 and p.z<z+.098) or n.ell(p,g.uniform(.018,.028),c if i%3 else cl,k=.008)
        n.ell((0,-.10,z+.02),(.070,.060,.060),c,cut=True,k=.012);return[n.mesh(1500,90,H,name='hair')]
    n.ell((0,.018,z+.070),(.081*w,.098,.086),c).ell((0,.050,z+.010),(.074*w,.062,.070),c)
    fr={'crop':.052,'short':.060,'side':.066,'bun':.058,'bob':.060,'curls':.060,'grey':.058}.get(kind,.06)
    if kind in('bob',):n.cap((.074*w,.012,z+.05),(.078*w,.0,z-.075),.022,.026,c,sym=True).cap((0,.075,z+.04),(0,.07,z-.08),.06,.055,c)
    if kind=='bun':n.ell((0,.115,z+.105),(.044,.042,.042),c,k=.012)
    if kind=='curls':
        for i in range(70):a=g.uniform(0,6.28);t=math.acos(g.uniform(-.35,1));p=V((C(a)*S(t)*.086*w,.026+S(a)*S(t)*.100,z+.062+C(t)*.088));(p.y<-.050 and p.z<z+.072) or n.ell(p,g.uniform(.014,.022),c if i%3 else cl,k=.006)
    n.ell((0,-.085,z+fr-.062),(.062*w,.055,.060),c,cut=True,k=.010).ell((.090*w,-.035,z-.030),(.030,.050,.055),c,cut=True,sym=True,k=.010) if kind!='bob' else n.ell((0,-.092,z+fr-.075),(.060*w,.058,.074),c,cut=True,k=.010)
    if kind in('short','side','grey'):
        for i in range(34):
            u=(i%9)/8-.5;v=i//9;x=u*.130*w;y=-.066+.045*v+.02*abs(u);z0=z+.138+.012*min(v,2)-.12*u*u-(.02 if v==3 else 0);dx=(.030 if kind=='side' else u*.03)+g.uniform(-.006,.006);n.cap((x-dx*.6,y,z0),(x+dx,y+(.022 if kind!='short' else .010),z0+g.uniform(.006,.020)*(1.3 if kind=='short' else .7)),.013,.007,c if i%3 else cl,k=.007)
    O.append(n.mesh(1300,130,H,name='hair',jit=.06))
    return O
def torso(sex,bulk,cols,legs,shoes,coat=0,skirt=0):
    "one sculpted garment: cols=(jacket,sleeve)"
    f=sex=='f';b=Clay(.05);j,sl=cols;w=bulk
    b=Clay(.035);b.cap((0,.0,1.03),(0,.005,1.12),.128*w*(.92 if f else 1.10),.125*w*(.90 if f else 1.12),j).ell((0,.008,1.28),(.168*w,.112*w,.145),j).cap((0,.018,1.445),(.150*w,.014,1.405),.052,.044,j,sym=True).ell((0,.012,1.37),(.150*w,.090,.060),j).ell((0,.008,.985),(.150*w*(1.06 if f else 1),.115*w,.085),j if coat else legs)
    if f:b.ell((.068,-.085,1.285),(.058,.045,.055),j,sym=True,k=.045)
    for q,x in(('L',1),('R',-1)):
        B=lambda n:B_[n+q];b.ell((x*.176*(.96+.04*w),.015,1.392),(.050,.054,.052),sl,k=.025).chain([B('upper')[0],B('upper')[1],V(B('fore')[1])*.93+V(B('fore')[0])*.07],[.047*w**.5,.044*w**.5,.036],sl,k=.02)
        for t in(.35,.62):p=V(B('fore')[0]).lerp(V(B('fore')[1]),t);b.ell(p,(.044,.044,.010),sl,k=.014)
        b.chain([B('thigh')[0],B('thigh')[1],B('shin')[1]],[.082*w**.5,.060,.047],legs,k=.035)
        for t in(.0,.80,.90):p=V(B('shin')[0]).lerp(V(B('shin')[1]),t);b.ell(p,(.066-.010*t,.064-.008*t,.013),legs,k=.02)
        an=V(B('shin')[1]);b.cap(an+V((0,.012,-.045)),an+V((x*.010,-.135,-.052)),.036,.030,shoes,k=.015).cap(an+V((0,.0,.005)),an+V((0,-.02,-.04)),.043,.038,shoes,k=.02).ell(an+V((x*.006,-.060,-.077)),(.045,.118,.010),'#15110f',k=.006)
    o=b.mesh(4200,190,fab(),name='clothes',jit=.03)
    if not coat:return[weigh(o)]
    # coat skirt: open at the front, hangs from the waist, follows the thighs a little
    L=1.0-(.10 if coat==1 else .48);an=np.linspace(-PI/2+.10,1.5*PI-.10,36);rg=[[(lerp(.142,.168+(.05 if coat==2 else 0),t)*w*C(a)*(1+.03*S(9*a)*t),.005+lerp(.122,.135+(.05 if coat==2 else 0),t)*w*S(a)*(1+.03*S(9*a)*t),lerp(1.075,L,t)) for a in an] for t in np.linspace(0,1,10)]
    k=loft(rg,tuple(np.array(hx(j))),fab(),cap=False,close=False,jit=.03);q=k.modifiers.new('s','SOLIDIFY');q.thickness=.008;apply(k);X=_co(k);G={b_:k.vertex_groups.new(name=b_) for b_ in('pelvis','spine','thighL','thighR')}
    for i,p in enumerate(X):
        t=np.clip((1.05-p[2])/.5,0,1)*.75;s_=1/(1+math.exp(-p[0]/.05));u=np.clip((p[2]-1.0)/.08,0,1);G['spine'].add([i],float(u),'REPLACE');G['pelvis'].add([i],float((1-t)*(1-u)),'REPLACE');G['thighL'].add([i],float(t*s_*(1-u)),'REPLACE');G['thighR'].add([i],float(t*(1-s_)*(1-u)),'REPLACE')
    return[weigh(o),k]
def hands(sk,glove=None):
    c=glove or sk;h=Clay(.008)
    for q,x in(('L',1),('R',-1)):
        w=V(B_['hand'+q][0]);d=(V(B_['hand'+q][1])-w).normalized();h.cap(w-d*.05,w+d*.01,.027,.026,c,k=.01);p=V((-x,0,0));s=V((0,-1,0));s=(s-d*s.dot(d)).normalized();h.ell(w+d*.055,(.017,.040,.046),c,rot=(-.25,0,0),k=.012)
        for i in range(4):
            a=w+d*.088+s*(.030-.0195*i);L=[.074,.082,.076,.060][i];j=a+(d+p*.10)*L*.45;e=j+(d+p*.35).normalized()*L*.32;t=e+(d+p*.65).normalized()*L*.25;h.cap(a,j,.0098,.0088,c).cap(j,e,.0088,.0080,c).cap(e,t,.0080,.0062,c)
        a=w+d*.030+s*.034;j=a+(d*.6+s*.75+p*.25).normalized()*.042;h.cap(a,j,.0125,.0100,c).cap(j,j+(d*.9+s*.3+p*.3).normalized()*.034,.0098,.0072,c)
    o=h.mesh(1700,260,SKIN() if not glove else fab(.1),name='hands',jit=.02);X=_co(o)
    for q,x in(('L',1),('R',-1)):g=o.vertex_groups.new(name='hand'+q);g.add([int(i) for i in np.where(X[:,0]*x>0)[0]],1,'REPLACE')
    return o
def chest_y(x,z,w=1):return .008-.112*w*math.sqrt(max(0,1-(x/(.172*w))**2-((z-1.28)/.19)**2*.55))
def dress(kind,o,w=1,f=False,acc={}):
    P=[];F=fab();G=GOLD();cy=lambda x,z:chest_y(x,z,w)-(.032*math.exp(-((abs(x)-.068)/.04)**2-((z-1.285)/.05)**2) if f else 0)
    def patch(pts,col,t=.006,m=None,b='chest'):P.append(rigid(hull([(x,cy(x,z)-e,z) for x,z in pts for e in(.001,t)],col,m or F,.0015),b));return P[-1]
    def collar(col,r=.058,h=.034,flare=1.12,open_=.5,m=None):
        an=np.linspace(-PI/2+open_,1.5*PI-open_,18);q=loft([[(r*k*C(a),.014+r*.98*k*S(a),z) for a in an] for z,k in((1.436,1.10),(1.445+h,.98),(1.445+h*.45,flare*1.10))],col,m or F,cap=False,close=False);s=q.modifiers.new('s','SOLIDIFY');s.thickness=.005;apply(q);P.append(rigid(q,'chest'))
    if kind in('suit','labcoat','uniform'):
        sh=acc.get('shirt','#d9d6cf');la=acc.get('lapel') or tuple(np.array(hx(o))*.80)
        zb=1.19 if kind!='uniform' else 1.33;patch([(-.040,1.445),(.040,1.445),(0,zb),(-.030,1.36),(.030,1.36)],sh,.004)
        for x in(1,-1):
            P.append(rigid(hull([(x*a,cy(x*a,z)-e,z) for a,z in((.030,1.462),(.066,1.430),(.080,1.365),(.052,1.352),(.050,1.335),(.004,zb-.01)) for e in(.004,.011)],la,F,.002),'chest'))
        if acc.get('tie'):P.append(rigid(hull([(x,cy(x,z)-e,z) for x,z in((-.011,1.432),(.011,1.432),(-.008,1.41),(.008,1.41)) for e in(.006,.018)],acc['tie'],F,.002),'chest'));patch([(-.007,1.41),(.007,1.41),(-.017,1.25),(.017,1.25),(0,1.225)],acc['tie'],.012)
        for i in range(2 if kind!='labcoat' else 4):P.append(rigid(cyl((.012,cy(0,zb-.035-.07*i)-.004,zb-.035-.07*i),(.012,cy(0,zb-.035-.07*i)-.012,zb-.035-.07*i),.007,.006,8,'#c9a24a' if kind=='uniform' else '#15151a',G if kind=='uniform' else F),'chest' if i<1 else 'spine'))
        collar(sh,.054,.034,1.05,.35);collar(la,.061,.026,1.12,.95)
        for x in(1,-1):P.append(rigid(hull([(x*a,cy(x*a,1.10)-e+.012,z) for a,z in((.060,1.075),(.125,1.080),(.125,1.050),(.060,1.045)) for e in(.004,.013)],la,F,.002),'spine'))
        if kind=='labcoat':patch([(.055,1.335),(.110,1.335),(.110,1.265),(.055,1.265)],tuple(np.array(hx(o))*.93),.009);[P.append(rigid(cyl((.070+.013*i,cy(.07,1.33)-.012,1.30),(.070+.013*i,cy(.07,1.33)-.012,1.352),.0035,None,6,['#2a4a9a','#a03030'][i]),'chest')) for i in range(2)]
        if kind=='uniform':
            for i in range(9):patch([(.060+.019*(i%3)+a*.0088,1.345-.0125*(i//3)+b_*.0050) for a in(-1,1) for b_ in(-1,1)],['#8a2a2a','#2a4a8a','#c9a24a','#2f6a3a','#d9d6cf'][(i*3+1)%5],.010)
            for x in(1,-1):P.append(rigid(hull([(x*a,y,z) for a,y,z in((.085,-.030,1.462),(.085,.050,1.462),(.190,-.030,1.438),(.190,.055,1.438),(.215,.012,1.420),(.14,.01,1.468))],tuple(np.array(hx(o))*.7),F,.003),'chest'));[P.append(rigid(ico(.0085,1,'#d8b45a',G,(x*(.115+.026*i),.010,1.474-.007*i),(1,1,.5)),'chest')) for i in range(3)]
            P.append(rigid(loft([circ(1.075,.154*w,22,.146*w),circ(1.108,.151*w,22,.143*w)],'#1a1612',mat('leather',None,rough=.4,coat=.3),cap=False),'spine'));P[-1].modifiers.new('s','SOLIDIFY').thickness=.006;apply(P[-1]);P.append(rigid(box(.040,.010,.032,'#c9a24a',(0,-.150*w,1.091),m=G,bev=.003),'spine'))
    elif kind=='cardigan':
        patch([(-.036,1.44),(.036,1.44),(0,1.26),(-.028,1.36),(.028,1.36)],acc.get('shirt','#e6dccb'),.005);collar(acc.get('shirt','#e6dccb'),.055,.026)
        for x in(1,-1):P.append(rigid(hull([(x*a,cy(x*a,z)-e,z) for a,z in((.036,1.445),(.050,1.440),(.016,1.26),(.002,1.26),(.014,1.12),(.002,1.12)) for e in(.003,.010)],tuple(np.array(hx(o))*.75),F,.002),'chest'))
        for i in range(4):z_=1.245-.045*i;P.append(rigid(ico(.0075,1,'#e8e0d0',mat('pearl',None,rough=.2,coat=1),(.008,cy(0,z_)-.012,z_)),'chest' if z_>1.2 else 'spine'))
        for i in range(17):a=-PI/2+(i-8)*.17;P.append(rigid(ico(.0068,2,'#e8e0d0',mat('pearl',None,rough=.2,coat=1),(.062*C(a),.004+.080*S(a),1.440+.018*(1+S(a)))),'chest'))
    elif kind=='hoodie':
        collar(tuple(np.array(hx(o))*.85),.066,.045,1.35,.35);[P.append(rigid(tube([(x*.022,cy(.02,1.43)-.012,1.435),(x*.026,cy(.02,1.38)-.012,1.37),(x*.022,cy(.02,1.33)-.010,1.315)],.0032,5,'#e8e4da'),'chest')) for x in(1,-1)];patch([(-.095,1.155),(.095,1.155),(.115,1.08),(-.115,1.08)],tuple(np.array(hx(o))*.85),.010,b='spine')
    elif kind=='hivis':
        R=mat('reflect',None,rough=.25,metal=.4,emit='#c8d4e0',es=.12)
        for z_ in(1.13,1.24):q=loft([[((.176 if z_>1.2 else .150)*w*C(a),.008+(.122 if z_>1.2 else .134)*w*S(a)*1.0,z_+d) for a in np.linspace(0,2*PI,24,endpoint=False)] for d in(-.018,.018)],'#c4ccd4',R,cap=False);q.modifiers.new('s','SOLIDIFY').thickness=.004;apply(q);P.append(weigh(q,('spine','chest')))
        for x in(1,-1):patch([(x*.075,1.445),(x*.105,1.445),(x*.100,1.255),(x*.070,1.255)],'#c4ccd4',.007,R)
        patch([(-.004,1.44),(.004,1.44),(.004,1.12),(-.004,1.12)],'#30343a',.007);collar(o,.068,.03,1.2,.4)
        hz=1.62+.075;P.append(rigid(loft([circ(hz-.004,.108,20,.126,cy=.005),circ(hz+.004,.104,20,.122,cy=.005),circ(hz+.045,.095,20,.113,cy=.008),circ(hz+.080,.066,20,.080,cy=.010),circ(hz+.094,.022,20,.030,cy=.010)],acc.get('hat','#e0a01e'),mat('hat',None,rough=.25,coat=.6)),'head'));P.append(rigid(hull([(-.07,-.105,hz),(.07,-.105,hz),(-.045,-.155,hz-.012),(.045,-.155,hz-.012),(-.07,-.10,hz+.006),(.07,-.10,hz+.006)],acc.get('hat','#e0a01e'),mat('hat',None,rough=.25,coat=.6),.002),'head'));P.append(rigid(box(.016,.20,.012,acc.get('hat','#e0a01e'),(0,.005,hz+.088),m=mat('hat',None,rough=.25,coat=.6),bev=.004),'head'))
    return P
def exosuit(c='#4a5058',a='#c8641e',visor=True,glowc='#5fd8ff'):
    "powered frame: plates ride on the bones, pistons across the joints, a reactor on the spine"
    P=[];M=mat('exo',None,rough=.36,metal=.7,wear=.3,vary=.06);O=mat('exop',None,rough=.4,coat=.35,wear=.15);K=mat('steel2',None,rough=.3,metal=1);E=glow(glowc,6);dk='#1c2026'
    R=lambda o,b:(P.append(rigid(o,b)),o)[1]
    R(hull([(x*.165,-.115,1.42) for x in(-1,1)]+[(x*.185,-.105,1.30) for x in(-1,1)]+[(x*.10,-.165,1.40) for x in(-1,1)]+[(x*.11,-.172,1.27) for x in(-1,1)]+[(x*.09,-.145,1.20) for x in(-1,1)]+[(x*.17,-.02,1.44) for x in(-1,1)],c,M,.008),'chest');R(hull([(x*.045,-.170,1.385) for x in(-1,1)]+[(x*.030,-.184,1.30) for x in(-1,1)]+[(0,-.186,1.36),(0,-.165,1.25)],a,O,.004),'chest');R(cyl((0,-.18,1.335),(0,-.196,1.335),.026,.022,6,glowc,E),'chest')
    for i in range(3):R(hull([(x*(.115-.006*i),-.128-.006*0,1.185-.048*i) for x in(-1,1)]+[(x*(.110-.006*i),-.135,1.150-.048*i) for x in(-1,1)]+[(x*.05,-.156,1.182-.048*i) for x in(-1,1)]+[(x*.05,-.158,1.148-.048*i) for x in(-1,1)],dk if i%2 else c,M,.004),'spine')
    R(hull([(x*.13,.115,1.44) for x in(-1,1)]+[(x*.15,.125,1.18) for x in(-1,1)]+[(x*.09,.235,1.40) for x in(-1,1)]+[(x*.10,.225,1.20) for x in(-1,1)],c,M,.010),'chest');[R(cyl((x*.055,.215,1.18),(x*.055,.215,1.46),.034,None,10,a,O,bev=.004),'chest') for x in(1,-1)];[R(cyl((x*.055,.215,1.30+.05*i),(x*.055,.215,1.31+.05*i),.036,None,10,glowc,E),'chest') for x in(1,-1) for i in range(2)]
    q=loft([circ(1.00,.172,16,.150),circ(1.07,.165,16,.145)],dk,M,cap=False);q.modifiers.new('s','SOLIDIFY').thickness=.016;apply(q);R(q,'pelvis')
    for s,x in(('L',1),('R',-1)):
        g=lambda n:(V(B_[n+s][0]),V(B_[n+s][1]));h,t=g('upper');R(hull([(x*a_,y,z) for a_,y,z in((.12,-.085,1.475),(.12,.10,1.475),(.255,-.095,1.455),(.255,.115,1.455),(.300,-.075,1.345),(.300,.095,1.345),(.20,.01,1.515),(.245,-.10,1.36),(.245,.12,1.36))],c,M,.010),'upper'+s);R(hull([(x*a_,y,z) for a_,y,z in((.21,-.03,1.500),(.21,.05,1.500),(.292,-.03,1.42),(.292,.05,1.42),(.306,.01,1.36),(.25,.01,1.505))],a,O,.004),'upper'+s)
        R(beam(h.lerp(t,.50)+V((x*.05,.01,0)),t+V((x*.05,.01,.02)),.03,.055,dk,M,.004),'upper'+s);R(cyl(t+V((x*.035,0,0)),t+V((x*.082,0,0)),.040,None,12,a,O,bev=.004),'upper'+s)
        h,t=g('fore');d=(t-h).normalized();R(loft([[h+d*(k*.24)+V((0,0,0))+(V((0,0,1)).rotation_difference(d))@V((r*C(q_),r*1.08*S(q_),0)) for q_ in np.linspace(0,2*PI,8,endpoint=False)] for k,r in((.18,.050),(.28,.064),(.75,.060),(.88,.048))],lambda i,j:c if j%2 else dk,M,bev=.004),'fore'+s);R(beam(h+d*.06+V((x*.064,0,0)),h+d*.20+V((x*.062,0,0)),.012,.03,glowc,E,.001),'fore'+s)
        h,t=g('thigh');m=h.lerp(t,.45);R(hull([m+V((x*a_,y,z)) for a_,y,z in((.090,-.075,.13),(.090,.065,.13),(-.02,-.105,.11),(.075,-.075,-.13),(.075,.055,-.13),(-.02,-.092,-.12),(.112,0,.05))],c,M,.008),'thigh'+s);R(hull([m+V((x*a_,y,z)) for a_,y,z in((.055,-.098,.08),(.0,-.115,.08),(.05,-.092,-.08),(.0,-.104,-.08),(.03,-.120,0))],a,O,.003),'thigh'+s);R(cyl(V((x*.150,.03,.96)),V((x*.180,.03,.96)),.055,None,12,dk,M,bev=.005),'pelvis')
        R(cyl(t+V((x*.060,0,0)),t+V((x*.095,0,0)),.048,None,12,a,O,bev=.004),'thigh'+s);R(beam((x*.166,.03,.95),t+V((x*.078,.02,.03)),.022,.040,dk,M,.004),'thigh'+s)
        h,t=g('shin');R(hull([h+V((x*a_,y,z)) for a_,y,z in((.045,-.085,.07),(-.045,-.085,.07),(.055,-.070,-.05),(-.050,-.070,-.05),(0,-.112,.02))],c,M,.006),'shin'+s);m=h.lerp(t,.5);R(hull([m+V((x*a_,y,z)) for a_,y,z in((.066,-.05,.13),(.066,.055,.13),(-.052,-.05,.13),(0,-.085,.13),(.056,-.05,-.14),(.056,.05,-.14),(-.046,-.05,-.14),(0,-.075,-.15))],c,M,.007),'shin'+s);R(cyl(h+V((x*.075,.02,-.03)),t+V((x*.065,.02,.06)),.011,None,7,'#b8c0c8',K),'shin'+s)
        R(hull([(x*a_,y,z) for a_,y,z in((.050,.09,0),(.165,.09,0),(.050,-.17,0),(.165,-.17,0),(.060,.08,.06),(.155,.08,.06),(.065,-.10,.085),(.150,-.10,.085),(.065,-.17,.040),(.150,-.17,.040))],dk,M,.006),'foot'+s);R(cyl(V((x*.12,.215,1.24)),V((x*.215,.10,1.42)),.014,None,7,'#b8c0c8',K),'chest')
    z=1.62
    if visor is not None:
        n=Clay(.02);n.ell((0,.010,z+.030),(.112,.130,.125),c).cap((0,-.030,z-.085),(0,.05,z-.085),.058,.072,c).ell((0,-.16,z+.010),(.098,.100,.078),dk,cut=True,k=.010).ell((0,-.0,z-.02),(.086,.110,.13),dk,cut=True,k=.006);q=n.mesh(1400,120,M,name='helm');R(q,'head')
        if visor:R(loft([[(.092*k*S(a),.012-.134*k_*C(a),z+dz) for a in np.linspace(-.95,.95,9)] for dz,k,k_ in((.078,.90,.88),(.030,1.05,1.04),(-.050,.90,.98))],'#0b1a22',mat('visor',None,rough=.03,coat=1,metal=.4,emit=glowc,es=.10),cap=False,close=False),'head')
        for x in(1,-1):R(cyl((x*.104,.015,z+.015),(x*.130,.015,z+.015),.034,.028,10,a,O,bev=.003),'head');R(box(.004,.05,.010,loc=(x*.1315,.015,z+.015),m=E,bev=0),'head')
    return P
def rifle(kind=0,glowc='#5fd8ff'):
    """sci-fi weapons, barrel toward -Y, grip at the origin. 0 rail rifle, 1 ring lance, 2 fork cannon, 3 drum"""
    M=mat('exo',None,rough=.36,metal=.7,wear=.3,vary=.06);O=mat('exop',None,rough=.4,coat=.35,wear=.15);E=glow(glowc,9);c,dk,a='#59616b','#1c2026','#c8641e';P=[box(.035,.05,.12,dk,(0,.02,-.05),(.3,0,0),m=M,bev=.006)]
    if kind==0:
        P+=[hull([(x*.032,y,z) for x in(-1,1) for y,z in((.26,.0),(.26,.10),(-.30,.02),(-.30,.09),(.0,.115),(-.10,.0))],c,M,.006),hull([(x*.026,y,z) for x in(-1,1) for y,z in((.26,.09),(.44,.05),(.44,-.05),(.26,.02))],dk,M,.006)]
        for x in(1,-1):P.append(beam((x*.020,-.28,.055),(x*.020,-.95,.055),.014,.055,c,M,.003))
        for i in range(7):P.append(box(.060,.022,.070,dk,(0,-.34-.085*i,.055),m=M,bev=.003));P.append(box(.018,.050,.020,loc=(0,-.382-.085*i,.055),m=E,bev=0))
        P+=[box(.030,.16,.035,dk,(0,-.02,.145),m=M,bev=.005),cyl((0,-.10,.145),(0,-.104,.145),.013,None,10,glowc,E),box(.040,.13,.10,a,(0,-.16,-.035),m=O,bev=.006)]
    elif kind==1:
        P+=[cyl((0,.45,.05),(0,-.80,.05),.024,None,8,dk,M),hull([(x*.045,y,z) for x in(-1,1) for y,z in((.20,-.01),(.16,.12),(-.25,.11),(-.30,.0))],c,M,.008)]
        for i,r in enumerate((.10,.082,.064)):P.append(_ring((0,-.86-.10*i,.05),r,.012,(PI/2,0,0),c,M,n=22));P.append(_ring((0,-.86-.10*i,.05),r-.016,.004,(PI/2,0,0),glowc,E,n=22))
        for i in range(3):q=i*2*PI/3+PI/2;P.append(beam((.02*C(q),-.72,.05+.02*S(q)),(.075*C(q),-1.08,.05+.075*S(q)),.014,.022,a,O,.002))
        P.append(ico(.030,2,'#e8fbff',glow(glowc,16),(0,-1.0,.05)));P.append(cyl((0,.45,.05),(0,.62,.05),.045,.030,8,a,O,bev=.004))
    elif kind==2:
        P+=[hull([(x*.055,y,z) for x in(-1,1) for y,z in((.34,-.03),(.30,.13),(-.30,.15),(-.36,-.03))],c,M,.010)]
        for x in(1,-1):P.append(tube(curve([(x*.045,-.30,.06),(x*.10,-.52,.07),(x*.075,-.82,.06),(x*.030,-.98,.06)],6),.030,7,dk,M,taper=lambda t:1-.75*t));P.append(tube(curve([(x*.030,-.36,.075),(x*.080,-.54,.080),(x*.056,-.80,.070)],6),.007,5,glowc,E))
        P+=[ico(.040,2,'#f0fcff',glow(glowc,18),(0,-.66,.065)),cyl((-.09,.10,.05),(.09,.10,.05),.065,None,12,a,O,bev=.006),box(.05,.22,.03,dk,(0,0,.17),m=M,bev=.005)]
    else:
        P+=[hull([(x*.040,y,z) for x in(-1,1) for y,z in((.36,.0),(.30,.12),(-.24,.13),(-.28,-.01))],c,M,.008),cyl((0,-.05,-.085),(0,-.16,-.085),.085,None,14,dk,M,bev=.006),cyl((0,-.162,-.085),(0,-.166,-.085),.055,None,14,glowc,E)]
        for i in range(6):q=i*PI/3;P.append(cyl((.034*C(q),-.24,.06+.034*S(q)),(.034*C(q),-.82,.06+.034*S(q)),.013,None,7,'#8a929c',M))
        for y in(-.40,-.62,-.80):P.append(cyl((0,y,.06),(0,y-.025,.06),.056,None,12,a,O,bev=.003))
    return P
def person(sex='m',skin='#c98d68',outfit='suit',top='#2d3850',legs='#23262e',shoes='#1a1512',bulk=1,h=1,age=0,hair='short',hc='#1a1412',exo=None,gun=None,acc={},glove=None,**hd):
    rig=armature();O=head(skin,sex,age,hair=None if(exo is not None and exo.get('visor',True) is not None) or outfit=='hivis' else hair,hc=hc,**hd)
    if outfit=='hivis' and hair not in(None,'bald'):n=Clay(.02);n.ell((0,.035,1.635),(.079,.075,.055),hc).ell((0,-.075,1.62),(.070,.07,.08),hc,cut=True,k=.01);O.append(rigid(n.mesh(300,60,mat('hair',None,rough=.5,coat=.2)),'head'))
    O+=torso(sex,bulk,(top,acc.get('sleeve',top)),legs,shoes,coat=outfit in('labcoat','suit','uniform','cardigan') and (2 if outfit=='labcoat' else 1));O.append(hands(skin,glove or('#1c2026' if exo is not None else None)))
    if outfit!='under':O+=dress(outfit,top,bulk,sex=='f',acc)
    if exo is not None:O+=exosuit(**exo)
    for o in O:apply(o)
    # one object per material family keeps scenes light
    G={}
    for o in O:G.setdefault(o.data.materials[0].name,[]).append(o)
    O=[join(v,k) if len(v)>1 else v[0] for k,v in G.items()];A=Actor(rig,O,h)
    if gun is not None:
        r=rifle(gun,exo.get('glowc','#5fd8ff') if exo else '#5fd8ff');e=link(bpy.data.objects.new('gun',None))
        for p in r:p.parent=e
        e.parent=A.root;A.gun=e
    return A
def save(A,path):
    bpy.context.scene.frame_set(1);bpy.data.libraries.write(path,set([A.root,A.rig]+list(A.rig.children)+[o for o in bpy.data.objects if o.parent==A.root or(o.parent and o.parent.parent==A.root)]),compress=True)
def load(n):
    "a saved human, ready to pose"
    with bpy.data.libraries.load(f"{sb.LIB}/{n}.blend") as(a,b):N=list(a.objects);b.objects=a.objects
    A=Actor.__new__(Actor);A.t={};A.objs=[];A.gun=None
    for nm,o in zip(N,b.objects):
        link(o);k=nm.split('.')[0]
        if k=='actor':A.root=o;A.h=o.scale[0]
        elif o.type=='ARMATURE':A.rig=o;o.hide_render=True
        elif k=='gun':A.gun=o
        elif k in('handL','handR','footL','footR','handPL','handPR','footPL','footPR'):A.t[k]=o
        elif o.type=='MESH':A.objs.append(o)
    return A
def aim(A,f=None,pos=(-.05,-.26,1.16),rot=(0,0,.25),pitch=0):
    "carry the weapon across the body with both hands on it"
    A.gun.location=pos;A.gun.rotation_euler=(pitch,0,rot[2]);M=Euler((pitch,0,rot[2])).to_matrix();g=V(pos);A.hand('R',g+M@V((-.03,.06,-.07)),elbow=(-.75,.5,.9));A.hand('L',g+M@V((.04,-.24,-.03)),elbow=(.75,.2,.8));return A
CAST={
 'wanjiru':dict(sex='f',skin='#6b4330',outfit='labcoat',top='#d9dcd8',legs='#2a2c36',hair='bun',hc='#120d0b',age=0,lip='#6e2f2c',acc=dict(shirt='#2f6a62'),h=.97,glasses=0,jaw=.94,eyec='#2a160c'),
 'reyes':dict(skin='#a97450',outfit='uniform',top='#39422f',legs='#39422f',hair='crop',hc='#6a6864',beard=None,brow='#6a6864',age=1,bulk=1.1,jaw=1.12,acc=dict(shirt='#b8ae90',tie='#23281e'),h=1.04,eyec='#3a3a30'),
 'dolores':dict(sex='f',skin='#c49a7c',outfit='cardigan',top='#7d3f4a',legs='#4a4650',hair='curls',hc='#c9c6c2',brow='#8f8a86',age=1,glasses=1,h=.90,jaw=.95,lip='#a8625c',eyec='#4a5a6a'),
 'director':dict(skin='#c99572',outfit='suit',top='#252b38',legs='#252b38',hair='grey',hc='#8f8d8a',age=1,acc=dict(tie='#7a2a2c'),eyec='#46606e'),
 'minister':dict(sex='f',skin='#d8ab8c',outfit='suit',top='#5a2a34',legs='#2a2228',hair='bob',hc='#5a3a22',acc=dict(shirt='#e8e0d4'),h=.96,eyec='#3a5a4a'),
 'chair':dict(skin='#4a2e20',outfit='suit',top='#3a3a40',legs='#3a3a40',hair='crop',hc='#2a2826',beard='#5a5652',age=1,acc=dict(tie='#8a6a2a'),bulk=1.08,eyec='#1c100a'),
 'aide':dict(skin='#dcb08c',outfit='suit',top='#1f2a3a',legs='#1f2a3a',hair='side',hc='#15110f',acc=dict(tie='#2f4a7a'),eyec='#1c120c',jaw=.95),
 'tech1':dict(sex='f',skin='#e0b494',outfit='hoodie',top='#3f5f7a',legs='#2a3040',hair='bob',hc='#2a1a12',glasses=1,h=.95),
 'tech2':dict(skin='#7a4e36',outfit='hoodie',top='#8a5a2a',legs='#2a2c36',hair='afro',hc='#120d0b'),
 'girl':dict(sex='f',skin='#b07a58',outfit='hoodie',top='#a8402e',legs='#2f3b50',hair='bob',hc='#17100c',h=.80,jaw=.86,eyec='#2a160c'),
 'worker1':dict(skin='#8a5a40',outfit='hivis',top='#d85a18',legs='#243047',shoes='#5a4028',hair='short',acc=dict(sleeve='#28323f')),
 'worker2':dict(sex='f',skin='#d9a98a',outfit='hivis',top='#d85a18',legs='#243047',shoes='#5a4028',hair='short',hc='#5b3a24',acc=dict(sleeve='#28323f',hat='#d8d4c8')),
 'worker3':dict(skin='#5a3522',outfit='hivis',top='#b0bc20',legs='#243047',shoes='#5a4028',hair='short',acc=dict(sleeve='#28323f',hat='#3f7fb8'),bulk=1.08),
 'soldier1':dict(skin='#8a5a40',outfit='under',top='#20242b',legs='#20242b',exo=dict(),gun=0,h=1.06),
 'soldier2':dict(sex='f',skin='#d9a98a',outfit='under',top='#20242b',legs='#20242b',exo=dict(visor=None,c='#5a5e54',a='#d0a02a'),gun=1,hair='bun',hc='#5b3a24',h=1.0),
 'soldier3':dict(skin='#5a3522',outfit='under',top='#20242b',legs='#20242b',exo=dict(c='#2f353d',a='#a02a24',glowc='#ff7a3a'),gun=2,bulk=1.1,h=1.1),
 'soldier4':dict(skin='#c98d68',outfit='under',top='#20242b',legs='#20242b',exo=dict(visor=False,c='#6a7078',a='#2f6a9a'),gun=3,h=1.03),
}
def cast(n,**k):return person(**{**CAST[n],**k})
