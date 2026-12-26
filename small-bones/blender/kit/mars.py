"""mars.py - realistic Mars. NASA's own rover model on sand that keeps its tracks, scanned rocks, dust haze,
and a doorway cut out of the mountain's own surface, so that shut there is nothing to see."""
from cast import *
PH=AS+'/ph/'
def nz(p,o=4,h=.9):return noise.fractal(V(p),h,2.1,o)
def tex(t,f,scale,co,data=True,blend=.35):
    n=nd(t,'ShaderNodeTexImage');n.image=bpy.data.images.load(f,check_existing=True);n.projection='BOX';n.projection_blend=blend
    if data:n.image.colorspace_settings.name='Non-Color'
    m=nd(t,'ShaderNodeMapping');m.inputs['Scale'].default_value=(scale,)*3;t.links.new(co,m.inputs[0]);t.links.new(m.outputs[0],n.inputs[0]);return n.outputs[0]
HAZE=dict(c='#cfa27c',e=.75)
def haze(m,col=None,near=25,far=420,amt=.92):
    "dust in the air: things fade to sky colour with distance (cheap, no volume)"
    t=m.node_tree;o=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0];s=o.inputs[0].links[0].from_socket;c=nd(t,'ShaderNodeCameraData');r=nd(t,'ShaderNodeMapRange');r.interpolation_type='SMOOTHERSTEP';r.inputs[1].default_value=near-far*.6;r.inputs[2].default_value=far;r.inputs[4].default_value=amt;t.links.new(c.outputs['View Distance'],r.inputs[0]);e=nd(t,'ShaderNodeEmission');e.inputs[0].default_value=(*hx(col or HAZE['c']),1);e.inputs[1].default_value=HAZE['e'];x=nd(t,'ShaderNodeMixShader');lp=nd(t,'ShaderNodeLightPath');q=nd(t,'ShaderNodeMath',operation='MULTIPLY');t.links.new(r.outputs[0],q.inputs[0]);t.links.new(lp.outputs['Is Camera Ray'],q.inputs[1]);t.links.new(q.outputs[0],x.inputs[0]);t.links.new(s,x.inputs[1]);t.links.new(e.outputs[0],x.inputs[2]);t.links.new(x.outputs[0],o.inputs[0]);return m
def rockmat(name,a='rock_face_03',tint='#d9a688',scale=.35,sat=.42,val=1.5,sand='#b07a58',hz=True,attr='wp',dusty=.55):
    m,t,b=shader(name);L=t.links.new;co=nd(t,'ShaderNodeAttribute');co.attribute_name=attr;P=co.outputs['Vector'];c=tex(t,PH+a+'/diffuse.jpg',scale,P,False);h=nd(t,'ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=sat;h.inputs['Value'].default_value=val*1.5;L(c,h.inputs['Color']);mx=nd(t,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');mx.inputs[0].default_value=1;L(h.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(*hx(tint),1)
    n=nd(t,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=.6;n.inputs['Detail'].default_value=8;L(P,n.inputs['Vector']);g=nd(t,'ShaderNodeNewGeometry');sp=nd(t,'ShaderNodeSeparateXYZ');L(g.outputs['Normal'],sp.inputs[0]);ad=nd(t,'ShaderNodeMath',operation='MULTIPLY_ADD');L(n.outputs[0],ad.inputs[0]);ad.inputs[1].default_value=.8;L(sp.outputs[2],ad.inputs[2]);r=nd(t,'ShaderNodeMapRange');r.inputs[1].default_value=.75;r.inputs[2].default_value=1.15;r.inputs[4].default_value=dusty;L(ad.outputs[0],r.inputs[0]);m2=nd(t,'ShaderNodeMix',data_type='RGBA');L(r.outputs[0],m2.inputs[0]);L(mx.outputs[2],m2.inputs[6]);m2.inputs[7].default_value=(*hx(sand),1);L(m2.outputs[2],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=.93;b.inputs['Specular IOR Level'].default_value=.25;d=tex(t,PH+a+'/displacement.jpg',scale,P);bp=nd(t,'ShaderNodeBump');bp.inputs['Strength'].default_value=1;bp.inputs['Distance'].default_value=.10/scale*.35;L(d,bp.inputs['Height']);d2=tex(t,PH+a+'/displacement.jpg',scale*4.7,P);b2=nd(t,'ShaderNodeBump');b2.inputs['Strength'].default_value=.6;b2.inputs['Distance'].default_value=.02;L(d2,b2.inputs['Height']);L(bp.outputs[0],b2.inputs['Normal']);L(b2.outputs[0],b.inputs['Normal'])
    if hz:haze(m)
    return m
def sandmat(hz=True):
    m,t,b=shader('marssand');L=t.links.new;tc=nd(t,'ShaderNodeTexCoord');P=tc.outputs['Object'];c1=tex(t,PH+'red_sand/diffuse.jpg',.55,P,False);c2=tex(t,PH+'red_laterite_soil_stones/diffuse.jpg',.42,P,False);n=nd(t,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=.33;n.inputs['Detail'].default_value=7;L(P,n.inputs['Vector']);r=nd(t,'ShaderNodeMapRange');r.inputs[1].default_value=.44;r.inputs[2].default_value=.58;L(n.outputs[0],r.inputs[0]);mx=nd(t,'ShaderNodeMix',data_type='RGBA');L(r.outputs[0],mx.inputs[0]);L(c1,mx.inputs[6]);L(c2,mx.inputs[7])
    h=nd(t,'ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=.50;h.inputs['Value'].default_value=1.75;L(mx.outputs[2],h.inputs['Color']);ti=nd(t,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');ti.inputs[0].default_value=1;L(h.outputs[0],ti.inputs[6]);ti.inputs[7].default_value=(*hx('#f6d2b4'),1);tr=nd(t,'ShaderNodeAttribute');tr.attribute_name='trk';dk=nd(t,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');L(tr.outputs['Fac'],dk.inputs[0]);L(ti.outputs[2],dk.inputs[6]);dk.inputs[7].default_value=(.42,.36,.34,1);L(dk.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;b.inputs['Specular IOR Level'].default_value=.2
    d1=tex(t,PH+'red_sand/displacement.jpg',.55,P);d2=tex(t,PH+'red_laterite_soil_stones/displacement.jpg',.42,P);dm=nd(t,'ShaderNodeMix',data_type='FLOAT');L(r.outputs[0],dm.inputs[0]);L(d1,dm.inputs[2]);L(d2,dm.inputs[3]);bp=nd(t,'ShaderNodeBump');bp.inputs['Distance'].default_value=.05;bp.inputs['Strength'].default_value=.9;L(dm.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
    if hz:haze(m)
    return m
def gltf(a,h=None):
    f=PH+a+'/'+a+'.gltf';old=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f);O=[o for o in bpy.data.objects if o not in old and o.type=='MESH'];q=[realize(o) for o in O];[bpy.data.objects.remove(o) for o in [o for o in bpy.data.objects if o not in old and o not in q]];o=join(q,a) if len(q)>1 else q[0]
    X=np.array([v.co for v in o.data.vertices]);lo,hi=X.min(0),X.max(0);k=(h/(hi[2]-lo[2])) if h else 1;o.data.transform(Matrix.Scale(k,4)@Matrix.Translation((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2])));o.name=a;return o
class Mars:
    def __init__(s,size=700,n=520,fine=9,seed=3,center=(0,0),cliff=None,rocks=260,clear=2.4,flat_=0,ridge=True):
        s.seed=seed;s.cliff=cliff;u=np.linspace(-1,1,n);k=fine/size;ax=size*(k*u+(1-k)*np.sign(u)*np.abs(u)**5);s.X,s.Y=np.meshgrid(ax+center[0],ax+center[1]);s.n=n;s.ridge=ridge;s.Z=np.array([s.h(x,y) for x,y in zip(s.X.ravel(),s.Y.ravel())]).reshape(n,n);s.base=s.Z.copy()
        i,j=np.meshgrid(np.arange(n-1),np.arange(n-1));a=(j*n+i).ravel();F=np.stack([a,a+1,a+n+1,a+n],1);me=bpy.data.meshes.new('mars');me.from_pydata(np.column_stack([s.X.ravel(),s.Y.ravel(),s.Z.ravel()]).tolist(),[],F.tolist());me.shade_smooth();me.materials.append(sandmat());s.o=link(bpy.data.objects.new('mars',me));s.tr=me.attributes.new('trk','FLOAT','POINT');g=np.random.default_rng(seed)
        K=[gltf(q,1) for q in('namaqualand_boulder_03','namaqualand_boulder_05','rock_07','rock_09','boulder_01')];s.kinds=K
        for q in K:
            q.location=(0,0,-500);q.hide_render=True
            for m in q.data.materials:regrade_m(m,sat=.75,val=1.15,tint='#d89a72',rough=.95);haze(m)
        s.rocks=[]
        for i in range(rocks):
            r=float(g.choice([.06,.10,.17,.28,.45,.9,1.8],p=[.26,.24,.18,.14,.09,.06,.03]));R=g.uniform(1.5,8+90*(r>.3)+16*(r>.1));a=g.uniform(0,2*PI);x,y=center[0]+R*math.cos(a),center[1]+R*math.sin(a)
            if abs(x)<clear or(cliff and(y>cliff-1.0 or(abs(x)<3.5 and y>cliff-9))) or(r>.3 and R<11):continue
            o=link(K[i%5].copy());o.hide_render=False;o.location=(x,y,s.h(x,y)-r*.22);o.scale=(r*g.uniform(.8,1.3),r,r*g.uniform(.7,1));o.rotation_euler=(g.uniform(-.2,.2),g.uniform(-.2,.2),g.uniform(0,6));s.rocks.append(o)
    def h(s,x,y):
        R=math.hypot(x,y);q=.7*noise.noise(V((x*.07,y*.07,s.seed)))+.14*noise.noise(V((x*.4,y*.4,s.seed+5)))+.03*noise.noise(V((x*1.7,y*1.7,9)))+.010*noise.noise(V((x*6,y*6,2)))+.018*math.sin(6.5*(y+.35*x)+2.2*noise.noise(V((x*.5,y*.5,7))))*max(0,noise.noise(V((x*.13,y*.13,8)))+.25)
        far=float(ss(60,330,R))
        if s.ridge and far:q+=far*(55*max(0,noise.ridged_multi_fractal(V((x*.0042,y*.0042,s.seed+1)),1,2.1,6,1,2)-.55)+3*nz((x*.03,y*.03,3)))
        if s.cliff:w=float(ss(9,4,math.hypot(x*.9,y-s.cliff+1)));q=q*(1-w)+.012*noise.noise(V((x*3,y*3,4)))*w;q+=float(ss(s.cliff-5,s.cliff+.6,y))*1.3*float(ss(2.4,6,abs(x)))
        return q
    def press(s,pts,r=.20,depth=.055,cleat=0):
        for k,p in enumerate(pts):
            d=np.hypot(s.X-p[0],s.Y-p[1]);m=d<r*2.2
            if m.any():
                tgt=s.base[m]-depth*(1+.35*math.sin(cleat*22))*np.exp(-(d[m]/r)**6)+.4*depth*np.exp(-((d[m]-r*1.4)/(r*.3))**2);s.Z[m]=np.where(d[m]<r*1.1,np.minimum(s.Z[m],tgt),np.where(s.Z[m]<s.base[m]-.008,s.Z[m],np.maximum(s.Z[m],tgt)))
    def refresh(s):
        s.o.data.vertices.foreach_set('co',np.column_stack([s.X.ravel(),s.Y.ravel(),s.Z.ravel()]).ravel().astype(np.float32));s.tr.data.foreach_set('value',np.clip((s.base-s.Z).ravel()*16,0,.85).astype(np.float32));s.o.data.update()
class Rover:
    "Perseverance (NASA/JPL-Caltech). place() seats all six wheels on the ground and bends the suspension to match."
    WR=.262
    def __init__(s,ground):
        s.g=ground;old=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=AS+'/nasa/rover.glb');N=[o for o in bpy.data.objects if o not in old];bpy.context.view_layer.update();s.root=link(bpy.data.objects.new('rover',None));M={o.name.split('.')[0] if 0 else o.name:o for o in N if o.type=='MESH'};s.M=M
        par={};HEAD={'head','lens','Mastcam_Z_cams','microphones.001','NavCams'}
        w=realize(M['Wheels_objs']);sus=realize(M['suspension']);R={k:realize(o) for k,o in M.items() if k not in('Wheels_objs','suspension')};[bpy.data.objects.remove(o) for o in N]
        s.head=link(bpy.data.objects.new('rhead',None));s.head.location=(-.585,-.71,1.84);s.head.parent=s.root
        for k,o in R.items():
            if k in HEAD:o.data.transform(Matrix.Translation((.585,.71,-1.84)));o.parent=s.head
            else:o.parent=s.root
        me=w.data;v=np.zeros(len(me.vertices)*3);me.vertices.foreach_get('co',v);v=v.reshape(-1,3);sx=np.where(v[:,0]>0,1,-1);cy=[-1.095,.02,1.165];idx=np.abs(v[:,1:2]-np.array([cy])).argmin(1);s.w=[]
        for sd in(1,-1):
            for i in range(3):
                q=v[(sx==sd)&(idx==i)];c=(q.min(0)+q.max(0))/2;o=link(w.copy());o.data=w.data.copy();keep=set(np.where((sx==sd)&(idx==i))[0].tolist());bm=bmesh.new();bm.from_mesh(o.data);bm.verts.ensure_lookup_table();bmesh.ops.delete(bm,geom=[x for x in bm.verts if x.index not in keep],context='VERTS');bm.to_mesh(o.data);bm.free();o.data.transform(Matrix.Translation(-V(c)));e=link(bpy.data.objects.new('we',None));o.parent=e;s.w.append((e,o,sd,V(c)))
        bpy.data.objects.remove(w);s.sus=sus;sus.parent=s.root;x=np.zeros(len(sus.data.vertices)*3);sus.data.vertices.foreach_get('co',x);s.sx=x.reshape(-1,3);s.k=1-ss(.80,1.15,s.sx[:,2]);s.fur_=[0]*6
        for m in {m for o in [sus]+list(R.values())+[q[1] for q in s.w] for m in o.data.materials if m}:s.dusty(m)
    def dusty(s,m):
        "a film of red dust on everything that faces up, thicker low down"
        t=m.node_tree;b=[n for n in t.nodes if n.type=='BSDF_PRINCIPLED']
        if not b:return
        b=b[0];i=b.inputs['Base Color'];L=t.links.new;g=nd(t,'ShaderNodeNewGeometry');sp=nd(t,'ShaderNodeSeparateXYZ');L(g.outputs['Normal'],sp.inputs[0]);n=nd(t,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=5;n.inputs['Detail'].default_value=8;L(g.outputs['Position'],n.inputs['Vector']);a=nd(t,'ShaderNodeMath',operation='MULTIPLY_ADD');L(sp.outputs[2],a.inputs[0]);a.inputs[1].default_value=.25;L(n.outputs[0],a.inputs[2]);r=nd(t,'ShaderNodeMapRange');r.inputs[1].default_value=.42;r.inputs[2].default_value=.85;r.inputs[4].default_value=.62;L(a.outputs[0],r.inputs[0]);x=nd(t,'ShaderNodeMix',data_type='RGBA');L(r.outputs[0],x.inputs[0]);x.inputs[7].default_value=(*hx('#a8683f'),1)
        if i.links:L(i.links[0].from_socket,x.inputs[6])
        else:x.inputs[6].default_value=i.default_value
        L(x.outputs[2],i)
    def place(s,x,y,yaw,dist,steer=0,look=None):
        Rz=Matrix.Rotation(yaw,3,'Z');P=[]
        for e,o,sd,c in s.w:p=V((x,y,0))+Rz@V((c.x,c.y,0));z=sum(s.g(p.x+d,p.y) for d in(-.12,0,.12))/3+s.WR-.05;P.append(V((p.x,p.y,z)))
        fr,bk=(P[0]+P[3])/2,(P[2]+P[5])/2;l,r=(P[0]+P[1]+P[2])/3,(P[3]+P[4]+P[5])/3;yv=(bk-fr).normalized();xv=l-r;xv=(xv-yv*xv.dot(yv)).normalized();zv=xv.cross(yv);c=sum(P,V())/6;M=Matrix((xv,yv,zv)).transposed().to_4x4();M.translation=c-zv*s.WR-M.to_3x3()@V((0,.03,0));s.root.matrix_world=M;Mi=M.inverted();dz=[]
        for (e,o,sd,q),p in zip(s.w,P):st=steer*(1 if q.y<-.5 else -1 if q.y>.5 else 0);e.matrix_world=Matrix.Translation(p)@(M.to_3x3()@Matrix.Rotation(st,3,'Z')).to_4x4();o.rotation_euler=(dist/s.WR,0,0);dz.append((Mi@p).z-q.z)
        v=s.sx.copy();ys=[s.w[i][3].y for i in range(3)]
        for sd,k in((1,0),(-1,3)):m=np.sign(v[:,0])==sd;v[m,2]+=np.interp(v[m,1],ys,dz[k:k+3])*s.k[m]
        s.sus.data.vertices.foreach_set('co',v.ravel().astype(np.float32));s.sus.data.update()
        if look:s.head.rotation_euler=(look[1],0,look[0])
        s.P=P;return P
class Cliff:
    "the mountain wall. The doorway is pieces of that same wall: same surface, same normals, same stone."
    def __init__(s,mars,x=0,w=3.4,h=4.6,seed=5,width=150,height=70,st=.075):
        s.m=mars;s.x=x;s.w,s.h=w,h;Y=mars.cliff;s.gz=gz=mars.h(x,Y-2);cx=[0]
        while cx[-1]<width/2:cx.append(cx[-1]+st*(1 if cx[-1]<4 else min(16,1+(cx[-1]-4)*.16)))
        cx=[-q for q in cx[:0:-1]]+cx;cz=[-1.5]
        while cz[-1]<height:cz.append(cz[-1]+st*(1 if cz[-1]<6.5 else min(16,1+(cz[-1]-6.5)*.16)))
        def f(X,z):
            a=noise.ridged_multi_fractal(V((X*.045+3,z*.030,seed)),1,2.2,7,1,2);lay=z*.30+1.2*noise.noise(V((X*.05,z*.04,3)));b=lay-math.floor(lay);big=min(1,.25+abs(X)/9);return z*.26-(a-1)*2.6*big+.55*(math.floor(lay)*0+float(ss(.55,.95,b)))+.30*nz((X*.35,z*.6,seed+4),5)+.08*nz((X*1.7,z*2.6,seed+8),4)-.02*abs(X)
        nx,nzz=len(cx),len(cz);jt=lambda X,z:(X+.05*nz((X*3,z*3,31),3),z+.05*nz((X*3,z*3,41),3)) if abs(X)<4 and 0<z<6.5 else (X,z);P=np.array([(x+q[0],Y+f(*q),gz+q[1]) for z in cz for X in cx for q in[jt(X,z)]]);i,j=np.meshgrid(np.arange(nx-1),np.arange(nzz-1));a=(j*nx+i).ravel();F=np.stack([a,a+1,a+nx+1,a+nx],1);me=bpy.data.meshes.new('t');me.from_pydata(P.tolist(),[],F.tolist());me.update();N=np.zeros(len(P)*3);me.vertices.foreach_get('normal',N);N=N.reshape(-1,3);M=rockmat('cliff')
        C_=P[F].mean(1);u=(C_[:,0]-x)/(w/2);vz=(C_[:,2]-gz);wob=np.array([.10*noise.noise(V((q[0]*1.6,q[2]*1.6,2))) for q in C_]);ins=(np.abs(u)**2.2+np.clip((vz-h*.52)/(h*.48),0,9)**2.2+wob*2<1)&(vz>-.4);g=np.random.default_rng(4);S_=np.column_stack([g.uniform(-w/2,w/2,26)+x,g.uniform(0,h,26)+gz]);jx=np.array([[noise.noise(V((q[0]*2.2,q[2]*2.2,5)))*.22,noise.noise(V((q[0]*2.2,q[2]*2.2,15)))*.22] for q in C_[ins]]);cell=np.argmin(((C_[ins][:,None,[0,2]]+jx[:,None]-S_[None])**2).sum(2),1);s.o=s._piece('cliff',P,N,F[~ins],M,None);s.pl=[]
        for k in range(26):
            q=F[ins][cell==k]
            if len(q)>3:c=P[np.unique(q)].mean(0);s.pl.append((s._piece('slab',P,N,q,M,c),V(c),float(g.random()),(c[0]-x)/(w/2),(c[2]-gz)/h))
        s.f=f;s.lip(P,F[ins],M);s.room()
    def _piece(s,n,P,N,F,M,c,th=.34):
        u,inv=np.unique(F,return_inverse=True);F2=inv.reshape(-1,4);v=P[u];nn=N[u];wp=v.copy();k=len(u);Q=F2.tolist();sm=[True]*len(Q)
        if c is not None:
            v=v-c;E={}
            for f in Q:
                for a,b in zip(f,f[1:]+f[:1]):E[(a,b)]=1
            bd=[(a,b) for a,b in E if (b,a) not in E];v=np.vstack([v,v*[.93,1,.93]-nn*th]);wp=np.vstack([wp,wp-nn*th]);Q=Q+[[b,a,a+k,b+k] for a,b in bd]+[[i+k for i in f[::-1]] for f in F2.tolist()];nn=np.vstack([nn,-nn]);sm+=[False]*len(bd)+[True]*len(F2)
        me=bpy.data.meshes.new(n);me.from_pydata(v.tolist(),[],Q);a=me.attributes.new('wp','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',wp.ravel().astype(np.float32));me.materials.append(M);me.polygons.foreach_set('use_smooth',sm);L=np.zeros(len(me.loops),int);me.loops.foreach_get('vertex_index',L);ln=nn[L].copy();side=0
        if c is not None:
            for p in me.polygons:
                if not p.use_smooth:ln[list(p.loop_indices)]=p.normal
        me.normals_split_custom_set(ln.tolist());o=link(bpy.data.objects.new(n,me))
        if c is not None:o.location=c
        return o
    def lip(s,P,F,M):
        "broken rock thickness around the hole"
        E={}
        for q in F.tolist():
            for a,b in zip(q,q[1:]+q[:1]):E[(a,b)]=1
        v=[];f=[];g=np.random.default_rng(2);ix={}
        def I(k,l):
            if (k,l) not in ix:p=P[k].copy();c=np.array([s.x,p[1],s.gz+2.2]);d=c-p;d[1]=0;p=p+d*(.0,.012,-.01,.02)[l]+[0,(0,.25,.7,1.3)[l],0]+(np.array([nz(P[k]*2.5+l*9,3)*.06]*3)*[1,.6,1] if l else 0);ix[(k,l)]=len(v);v.append(p)
            return ix[(k,l)]
        for a,b in E:
            if (b,a) not in E:
                for l in range(3):f.append((I(a,l),I(b,l),I(b,l+1),I(a,l+1)))
        me=bpy.data.meshes.new('lip');me.from_pydata([tuple(q) for q in v],[],f);me.shade_smooth();at=me.attributes.new('wp','FLOAT_VECTOR','POINT');at.data.foreach_set('vector',np.array(v).ravel().astype(np.float32));me.materials.append(M);s.lp=link(bpy.data.objects.new('lip',me))
    def room(s):
        "behind it: a smooth lit throat running into the mountain"
        x,y,z=s.x,s.m.cliff+1.5,s.gz;W=pbr('oorinwall','#1a1f30',.28,.75,.3,'#7088b0',coat=.4,scale=3,bump=.05);s.lit=[]
        def ring(yy,k):return [(x+k*1.9*math.copysign(abs(C(a))**.7,C(a)),yy,z+k*(2.25*math.copysign(abs(S(a))**.85,S(a)) if S(a)>0 else 0)+k*2.0*(S(a)>=0)-.05) for a in np.linspace(0,PI,25)]+[(x-k*1.9,yy,z-.05),(x+k*1.9,yy,z-.05)]
        ys=np.arange(0,16,.25);t=loft([ring(y+d,1-.10*(i%6==0)-.04*(i%6==1)) for i,d in enumerate(ys)],'#1a1f30',W,cap=False);loft([ring(y+.06,.95),ring(y+1.0,1.28)],'#1a1f30',W,cap=False);box(3.8,16,.1,'#1a1f30',(x,y+8,z-.03),m=W,bev=0);box(4.4,.2,5.4,'#1a1f30',(x,y+15.8,z+2.4),m=W,bev=0)
        for k in range(8):
            m=mat('ol%d'%k,'#9fd8ff',emit='#7fc8ff',es=0);s.lit.append(m);tube([V(p) for p in ring(y+.9+k*1.5+.35,.955)[:25]],.022,6,'#8fd8ff',m)
        s.light=[point((x,y+2.0+3.6*k,z+3.3),0,'#9fd0ff',.35) for k in range(4)]
    def set(s,t):
        "0 shut (nothing to see) .. 1 open. Slabs sink inward, then slide aside behind the rock."
        for o,c,r,dx,dz in s.pl:
            a=.32*(1-abs(dx))*0+.30*abs(dz)+.12*r;q=float(np.clip((t-a*.8)/.62,0,1));inn=float(ss(0,.42,q));sl=float(ss(.34,1,q));sd=1 if dx>=0 else -1;o.location=c+V((sd*sl*(s.w*.62+.5*(1-abs(dx))),.85*inn+.12*r*inn,.05*S(r*9)*math.sin(PI*q)));o.rotation_euler=(0,0,sd*sl*.22);o.hide_render=q>.995
        for i,m in enumerate(s.lit):[setattr(n.inputs['Emission Strength'],'default_value',14*float(ss(.25+.05*i,.65+.05*i,t))) for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED']
        for l in s.light:l.data.energy=260*float(ss(.2,.8,t))
def ss(a,b,x):t=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return t*t*(3-2*t)
def night(st=1.0,seed=5,rot=2.2,tint=(.55,.50,.48),rocks_=160,ridge=True,sand=.6):
    "open country on Earth at night, real sky, real ground"
    HAZE.update(c='#0a1226',e=.55);import sets;sets.starworld(1.1*st,'#22345e',1.0);l=bpy.data.lights.new('moon','SUN');l.energy=.55*st;l.angle=.01;l.color=hx('#9db8ff');lo=link(bpy.data.objects.new('moon',l));lo.rotation_euler=V((-.6,-.5,.6)).to_track_quat('Z','Y').to_euler();M=Mars(seed=seed,rocks=rocks_,clear=1.6,ridge=ridge);HAZE.update(c='#cfa27c',e=.75)
    for m in list(M.o.data.materials)+[x for q in M.kinds for x in q.data.materials]:
        for b in [n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED']:
            i=b.inputs['Base Color'];s=i.links[0].from_socket;h=nd(m.node_tree,'ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=.32;h.inputs['Value'].default_value=sand;m.node_tree.links.new(s,h.inputs['Color']);m.node_tree.links.new(h.outputs[0],i)
    return M
def marssky(sun=(.9,.25),energy=4.2,top='#9a8272',low='#dfb491',st=1.0):
    "butterscotch sky, small pale sun. sun=(azimuth,elevation) in radians"
    w=bpy.data.worlds.new('mars');bpy.context.scene.world=w;w.use_nodes=True;t=w.node_tree;b=[n for n in t.nodes if n.type=='BACKGROUND'][0];g=nd(t,'ShaderNodeTexCoord');s_=nd(t,'ShaderNodeSeparateXYZ');t.links.new(g.outputs['Generated'],s_.inputs[0]);r=nd(t,'ShaderNodeValToRGB');t.links.new(s_.outputs[2],r.inputs[0]);r.color_ramp.elements[0].position=0;r.color_ramp.elements[0].color=(*hx(low),1);r.color_ramp.elements[1].position=.55;r.color_ramp.elements[1].color=(*hx(top),1);t.links.new(r.outputs[0],b.inputs[0]);b.inputs[1].default_value=st
    l=bpy.data.lights.new('sun','SUN');l.energy=energy;l.angle=.007;l.color=hx('#ffe2c4');o=link(bpy.data.objects.new('sun',l));d=V((math.cos(sun[1])*math.sin(sun[0]),-math.cos(sun[1])*math.cos(sun[0]),math.sin(sun[1])));o.rotation_euler=d.to_track_quat('Z','Y').to_euler();return o
