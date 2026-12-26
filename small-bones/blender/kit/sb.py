"""sb.py - the Small Bones Blender kit: sculpted low-poly bodies with seamless joints, simulated cloth, bevelled hard surfaces.
Units: metres, Z up, characters face -Y."""
import bpy,bmesh,math,random,os,numpy as np
from mathutils import Vector as V,Matrix,Euler,noise
from skimage.measure import marching_cubes
PI=math.pi;S=math.sin;C=math.cos;R=random.Random(7)
def lerp(a,b,t):return a+(b-a)*t
def hx(c):
    if not isinstance(c,str):return tuple(c)[:3]
    c=c.lstrip('#');c=c if len(c)==6 else ''.join(x*2 for x in c);q=[int(c[i:i+2],16)/255 for i in(0,2,4)];return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in q)
def reset(sky=(.02,.02,.03),strength=1.):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;w=bpy.data.worlds.new("w");s.world=w
    try:w.use_nodes=True
    except Exception:pass
    b=[n for n in w.node_tree.nodes if n.type=='BACKGROUND'][0];b.inputs[0].default_value=(*hx(sky),1);b.inputs[1].default_value=strength;_m.clear();return s
# ---------- materials ----------
_m={}
def mat(name='paint',color=None,rough=.62,metal=0,emit=None,es=0,alpha=1,trans=0,sss=0,coat=0,vary=.0,bump=0,bscale=30,ior=1.45,sheen=0,wear=0):
    """color=None uses the painted face colours of the mesh"""
    key=(name,color if isinstance(color,(str,type(None))) else tuple(color),rough,metal,emit,es,alpha,trans,sss,coat,vary,bump,bscale,ior,sheen,wear)
    if key in _m:return _m[key]
    m=bpy.data.materials.new(name)
    try:m.use_nodes=True
    except Exception:pass
    t=m.node_tree;b=[n for n in t.nodes if n.type=='BSDF_PRINCIPLED'][0];I=b.inputs
    def link(a,z):t.links.new(a,z)
    if color is None:
        a=t.nodes.new('ShaderNodeAttribute');a.attribute_name='Col';src=a.outputs['Color']
    else:
        a=t.nodes.new('ShaderNodeRGB');a.outputs[0].default_value=(*hx(color),1);src=a.outputs[0]
    if wear:
        g=t.nodes.new('ShaderNodeNewGeometry');r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.52;r.color_ramp.elements[1].position=.60;link(g.outputs['Pointiness'],r.inputs[0]);mx=t.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='ADD';mu=t.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=wear;link(r.outputs[0],mu.inputs[0]);link(mu.outputs[0],mx.inputs[0]);link(src,mx.inputs[6]);mx.inputs[7].default_value=(.55,.5,.45,1);src=mx.outputs[2]
    if vary:
        n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=bscale*.25;tc=t.nodes.new('ShaderNodeTexCoord');link(tc.outputs['Object'],n.inputs['Vector']);h=t.nodes.new('ShaderNodeHueSaturation');mr=t.nodes.new('ShaderNodeMapRange');mr.inputs[3].default_value=1-vary;mr.inputs[4].default_value=1+vary;link(n.outputs[0],mr.inputs[0]);link(mr.outputs[0],h.inputs['Value']);link(src,h.inputs['Color']);src=h.outputs[0]
    link(src,I['Base Color'])
    if bump:
        n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=bscale;n.inputs['Detail'].default_value=5;tc=t.nodes.new('ShaderNodeTexCoord');link(tc.outputs['Object'],n.inputs['Vector']);bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.02;link(n.outputs[0],bp.inputs['Height']);link(bp.outputs[0],I['Normal'])
    I['Roughness'].default_value=rough;I['Metallic'].default_value=metal;I['IOR'].default_value=ior;I['Alpha'].default_value=alpha
    I['Transmission Weight'].default_value=trans;I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=(.05,.025,.015);I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.08;I['Sheen Weight'].default_value=sheen
    if emit:I['Emission Color'].default_value=(*hx(emit),1);I['Emission Strength'].default_value=es
    _m[key]=m;return m
def glow(c,s=6):return mat('glow',c,emit=c,es=s)
# ---------- meshes ----------
def link(o):bpy.context.scene.collection.objects.link(o);return o
def obj(name,verts,faces,m=None,cols=None,jit=.05,smooth=False):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(v) for v in verts],[],[tuple(int(i) for i in f) for f in faces]);me.update();o=link(bpy.data.objects.new(name,me))
    if m:me.materials.append(m)
    if cols is not None:paint(o,cols,jit)
    if not smooth:flat(o)
    return o
def flat(o):o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons));return o
def paint(o,cols,jit=.05):
    me=o.data;n=len(me.polygons);c=np.array([hx(cols)]*n if isinstance(cols,(str,tuple)) else [hx(q) for q in cols],float);c*=(1+np.random.default_rng(3).uniform(-jit,jit,(n,1)))
    a=me.color_attributes.get('Col') or me.color_attributes.new('Col','FLOAT_COLOR','CORNER');lt=np.zeros(len(me.loops),int);me.loops.foreach_get('index',lt);pl=np.zeros(n,int);me.polygons.foreach_get('loop_total',pl);f=np.repeat(np.arange(n),pl);d=np.ones((len(me.loops),4));d[:,:3]=np.clip(c[f],0,None);a.data.foreach_set('color',d.ravel());return o
def bevel(o,w=.02,seg=1,ang=.5):
    b=o.modifiers.new('bev','BEVEL');b.width=w;b.segments=seg;b.limit_method='ANGLE';b.angle_limit=ang;return o
def join(os,name='joined'):
    os=[o for o in os if o];apply(os);bpy.ops.object.select_all(action='DESELECT')
    for o in os:o.select_set(True)
    bpy.context.view_layer.objects.active=os[0];bpy.ops.object.join();os[0].name=name;return os[0]
def apply(os):
    dg=bpy.context.evaluated_depsgraph_get()
    for o in os if isinstance(os,(list,tuple)) else[os]:
        if o.modifiers:
            me=bpy.data.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg);o.modifiers.clear();o.data=me
def hull(pts,col='#888888',m=None,bev=.02,jit=.05,loc=(0,0,0),rot=(0,0,0),sc=1,name='hull',seg=1):
    bm=bmesh.new();[bm.verts.new(p) for p in pts];r=bmesh.ops.convex_hull(bm,input=bm.verts);bmesh.ops.delete(bm,geom=list({g for g in r['geom_interior']+r['geom_unused'] if isinstance(g,bmesh.types.BMVert)}),context='VERTS');bmesh.ops.dissolve_limit(bm,angle_limit=.02,verts=bm.verts,edges=bm.edges);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free();o=link(bpy.data.objects.new(name,me));me.materials.append(m or mat());paint(o,col,jit);o.location=loc;o.rotation_euler=rot;o.scale=(sc,)*3 if not hasattr(sc,'__len__') else sc
    if bev:bevel(o,bev,seg)
    return o
def box(sx,sy,sz,col='#888888',loc=(0,0,0),rot=(0,0,0),m=None,bev=.02,taper=1,**k):
    x,y,z=sx/2,sy/2,sz/2;return hull([(a*x*(taper if c>0 else 1),b*y*(taper if c>0 else 1),c*z) for a in(-1,1) for b in(-1,1) for c in(-1,1)],col,m,bev,loc=loc,rot=rot,**k)
def beam(a,b,w,h,col='#888888',m=None,bev=.01,up=(0,0,1),tip=1,**k):
    a,b=V(a),V(b);d=(b-a);L=d.length;y=d.normalized();u=V(up);
    if abs(y.dot(u))>.98:u=V((1,0,0))
    x=y.cross(u).normalized();z=x.cross(y);pts=[p+x*(s*w/2*q)+z*(t*h/2*q) for p,q in((a,1),(b,tip)) for s in(-1,1) for t in(-1,1)];return hull(pts,col,m,bev,**k)
def loft(rings,col='#888888',m=None,cap=True,close=True,jit=.05,name='loft',bev=0,**k):
    """rings: list of equal-length point lists. col may be f(i,j)->colour"""
    n=len(rings[0]);v=[p for r in rings for p in r];f=[];c=[];N=n if close else n-1
    for i in range(len(rings)-1):
        for j in range(N):
            f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j));c.append(col(i,j) if callable(col) else col)
    if cap:
        f.append(tuple(range(n))[::-1]);c.append(col(0,0) if callable(col) else col);f.append(tuple((len(rings)-1)*n+j for j in range(n)));c.append(col(len(rings)-2,0) if callable(col) else col)
    keep=[i for i,q in enumerate(c) if q is not None];f=[f[i] for i in keep];c=[c[i] for i in keep];o=obj(name,v,f,m or mat(),c,jit)
    if len(rings[0])>=8:o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));o.data.set_sharp_from_angle(angle=.72)   # round things look round, edges stay crisp
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free()
    if bev:bevel(o,bev)
    return o
def circ(z,r,n=16,ry=None,cx=0,cy=0,a0=0):ry=r if ry is None else ry;return[(cx+r*C(a0+2*PI*j/n),cy+ry*S(a0+2*PI*j/n),z) for j in range(n)]
def cyl(a,b,r1,r2=None,n=12,col='#888888',m=None,bev=0,cap=True,**k):
    a,b=V(a),V(b);d=(b-a).normalized();q=V((0,0,1)).rotation_difference(d);r2=r1 if r2 is None else r2
    return loft([[a+q@V((r1*C(2*PI*j/n),r1*S(2*PI*j/n),0)) for j in range(n)],[b+q@V((max(r2,1e-4)*C(2*PI*j/n),max(r2,1e-4)*S(2*PI*j/n),0)) for j in range(n)]],col,m,cap,bev=bev,**k)
def ico(r=1,sub=2,col='#888888',m=None,loc=(0,0,0),sc=(1,1,1),jit=.05,noise_=0,smooth=False,seed=0,rot=(0,0,0)):
    bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=r);
    if noise_:
        for v in bm.verts:v.co*=1+noise_*noise.noise(v.co/r*1.7+V((seed*3.1,seed*1.7,seed)))
    me=bpy.data.meshes.new('ico');bm.to_mesh(me);bm.free();o=link(bpy.data.objects.new('ico',me));me.materials.append(m or mat());paint(o,col,jit);o.location=loc;o.scale=sc;o.rotation_euler=rot
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def tube(pts,r,n=8,col='#888888',m=None,taper=None,**k):
    pts=[V(p) for p in pts];rings=[];x=None
    for i,p in enumerate(pts):
        d=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized()
        if x is None:x=d.orthogonal().normalized()
        x=(x-d*x.dot(d)).normalized();y=d.cross(x);t=i/(len(pts)-1);q=r*(taper(t) if taper else 1);rings.append([p+x*(q*C(2*PI*j/n))+y*(q*S(2*PI*j/n)) for j in range(n)])
    return loft(rings,col,m,**k)
def curve(pts,n=16):
    "smooth curve through points"
    P=[V(p) for p in pts];P=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]];o=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3]
        for k in range(n):
            t=k/n;o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o+[P[-2]]
# ---------- sculpting: smooth-blended capsules and ellipsoids -> one skin ----------
class Clay:
    def __init__(s,k=.04):s.p=[];s.k=k
    def cap(s,a,b,r1,r2=None,col='#888888',k=None,flat=1,sym=False,cut=False):
        for sx in((1,-1) if sym else(1,)):
            f=np.array([sx,1,1]);s.p.append(('c',np.array(a,float)*f,np.array(b,float)*f,r1,r1 if r2 is None else r2,hx(col),k,cut))
        return s
    def ell(s,c,r,col='#888888',rot=(0,0,0),k=None,sym=False,cut=False):
        for sx in((1,-1) if sym else(1,)):
            m=np.array(Euler((rot[0],rot[1]*sx,rot[2]*sx)).to_matrix()).T;s.p.append(('e',np.array(c,float)*np.array([sx,1,1]),np.array(r if hasattr(r,'__len__') else(r,)*3,float),m,None,hx(col),k,cut))
        return s
    def chain(s,pts,rs,col='#888888',k=None,sym=False):
        for i in range(len(pts)-1):s.cap(pts[i],pts[i+1],rs[i],rs[i+1],col if isinstance(col,str) else col[i],k,sym=sym)
        return s
    def _d(s,q,X):
        if q[0]=='c':
            a,b=q[1],q[2];d=b-a;L=max(1e-9,(d*d).sum());t=np.clip(((X-a)@d)/L,0,1);return np.linalg.norm(X-a-t[:,None]*d,axis=1)-(q[3]+(q[4]-q[3])*t)
        Y=(X-q[1])@q[3].T;r=q[2];k0=np.linalg.norm(Y/r,axis=1);k1=np.linalg.norm(Y/(r*r),axis=1)+1e-9;return k0*(k0-1)/k1
    def field(s,X):
        f=np.full(len(X),9.)
        for q in s.p:
            d=s._d(q,X);k=q[6] or s.k
            if q[7]:h=np.clip(.5-.5*(f+d)/k,0,1);f=f*(1-h)-d*h+k*h*(1-h)
            else:h=np.clip(.5+.5*(f-d)/k,0,1);f=f*(1-h)+d*h-k*h*(1-h)
        return f
    def mesh(s,faces=2600,res=110,m=None,jit=.05,name='body',smooth=False):
        lo=np.min([np.minimum(q[1],q[2])-max(q[3],q[4]) if q[0]=='c' else q[1]-q[2].max() for q in s.p if not q[7]],0)-.06;hi=np.max([np.maximum(q[1],q[2])+max(q[3],q[4]) if q[0]=='c' else q[1]+q[2].max() for q in s.p if not q[7]],0)+.06
        h=(hi-lo).max()/res;n=(np.ceil((hi-lo)/h/4).astype(int)+1)*4+1;ax=[lo[i]+h*np.arange(n[i]) for i in range(3)]
        G=lambda q:np.stack(np.meshgrid(*q,indexing='ij'),-1).reshape(-1,3)
        from scipy.ndimage import zoom
        co=s.field(G([a[::4] for a in ax])).reshape([(k-1)//4+1 for k in n]);out=zoom(co,[n[i]/co.shape[i] for i in range(3)],order=1,grid_mode=False).astype(np.float32);near=np.abs(out)<h*7;I=np.argwhere(near);out[near]=s.field(lo+I*h)
        v,f,_,_=marching_cubes(out,0.);o=obj(name,v*h+lo,f,m or mat('skin',sss=.12,rough=.55))
        bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);print(name,'vol',round(bm.calc_volume(signed=True),4));bm.free()
        d=o.modifiers.new('dec','DECIMATE');d.ratio=min(1,faces/len(f));apply(o);c=np.zeros(len(o.data.polygons)*3);o.data.polygons.foreach_get('center',c);c=c.reshape(-1,3);add=[q for q in s.p if not q[7]];w=np.argmin([s._d(q,c) for q in add],0);paint(o,[add[i][5] for i in w],jit)
        flat(o)
        if smooth:o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
        return o
INV=True
LIVE=None  # set to a list to keep cloth moving: every garment is recorded instead of frozen
# ---------- cloth ----------
def cloth(o,pin,collide,frames=45,mass=.3,stiff=12,bend=.6,wind=None,gravity=1,shrink=0,thick=.006,selfc=False,dist=.012,keep=False,air=1,quality=7):
    """o: a mesh of quads. pin: f(co)->weight 0..1. collide: list of objects. Settles the cloth and freezes the result."""
    s=bpy.context.scene;g=o.vertex_groups.new(name='pin')
    for v in o.data.vertices:
        w=pin(v.co)
        if w>0:g.add([v.index],w,'REPLACE')
    cols=[]
    for c in collide:
        if not any(m.type=='COLLISION' for m in c.modifiers):c.modifiers.new('col','COLLISION');cols.append(c)
        c.collision.thickness_outer=dist;c.collision.cloth_friction=8
    m=o.modifiers.new('cloth','CLOTH');t=m.settings;t.quality=quality;t.mass=mass;t.tension_stiffness=t.compression_stiffness=stiff;t.shear_stiffness=stiff*.6;t.bending_stiffness=bend;t.vertex_group_mass='pin';t.pin_stiffness=1;t.shrink_min=shrink;t.air_damping=air;t.effector_weights.gravity=gravity;m.collision_settings.distance_min=dist;m.collision_settings.collision_quality=3;m.collision_settings.use_self_collision=selfc;m.collision_settings.self_distance_min=.012;m.point_cache.frame_start=1;m.point_cache.frame_end=frames
    f=None
    if wind:
        bpy.ops.object.effector_add(type='WIND');f=bpy.context.object;f.rotation_euler=V((0,0,1)).rotation_difference(V(wind[0]).normalized()).to_euler();f.field.strength=wind[1];f.field.noise=wind[2] if len(wind)>2 else 2;f.field.flow=.3
    for i in range(1,frames+1):s.frame_set(i)
    if keep:return o
    apply(o);s.frame_set(1)
    if LIVE is not None:LIVE.append((o,stiff,bend,list(collide),thick,mass,dist))
    if f:bpy.data.objects.remove(f)
    for c in cols:c.modifiers.remove(c.modifiers['col'])
    flat(o)
    if thick and LIVE is None:q=o.modifiers.new('sol','SOLIDIFY');q.thickness=thick;q.offset=0
    return o
def tri(o,ratio=.55):
    "turn sheets into larger facets so cloth matches the low-poly bodies"
    if LIVE is not None:return o
    apply(o);me=o.data;a=me.color_attributes.get('Col');n=len(me.loops)
    c=np.zeros(n*4);a.data.foreach_get('color',c);c=c.reshape(-1,4)[:,:3];c/=np.linalg.norm(c,axis=1,keepdims=True)+1e-9;vi=np.zeros(n,int);me.loops.foreach_get('vertex_index',vi);lo=np.full((len(me.vertices),3),9.);hi=-lo;np.minimum.at(lo,vi,c);np.maximum.at(hi,vi,c);b=np.where((hi-lo).max(1)>.03)[0];g=o.vertex_groups.new(name='edge');cn=np.bincount(np.array([x for e in me.edges for x in e.vertices]) if 0 else vi,minlength=len(me.vertices));b=np.union1d(b,np.where(cn<=2)[0]);g.add([int(i) for i in b],1,'REPLACE')
    d=o.modifiers.new('d','DECIMATE');d.ratio=ratio;d.vertex_group='edge';d.vertex_group_factor=8;d.invert_vertex_group=INV;apply(o);flat(o);return o
def put(os,loc=(0,0,0),rot=0,sc=1,name='rig'):
    "parent everything to one empty and place it"
    e=link(bpy.data.objects.new(name,None))
    for o in os:
        if o.parent is None:o.parent=e
    e.location=loc;e.rotation_euler=(0,0,rot) if not hasattr(rot,'__len__') else rot;e.scale=(sc,)*3;return e
def clone(e,loc,rot=0,sc=None):
    n=link(bpy.data.objects.new(e.name+'c',None));n.location=loc;n.rotation_euler=(0,0,rot) if not hasattr(rot,'__len__') else rot;n.scale=(sc,)*3 if sc else e.scale
    def go(p,q):
        for c in p.children:
            d=link(c.copy());d.parent=q;d.matrix_parent_inverse=c.matrix_parent_inverse;go(c,d)
    go(e,n);return n
# ---------- light, camera, render ----------
def area(loc,at,size,power,col='#ffffff',spread=None,hide=True):
    l=bpy.data.lights.new('a','AREA');l.size=size;l.energy=power;l.color=hx(col);o=link(bpy.data.objects.new('a',l));o.location=loc;o.rotation_euler=(V(at)-V(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=not hide
    if spread:l.spread=spread
    return o
def spot(loc,at,power,col='#ffffff',ang=.8,blend=.5,r=.2):
    l=bpy.data.lights.new('s','SPOT');l.energy=power;l.color=hx(col);l.spot_size=ang;l.spot_blend=blend;l.shadow_soft_size=r;o=link(bpy.data.objects.new('s',l));o.location=loc;o.rotation_euler=(V(at)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
def point(loc,power,col='#ffffff',r=.1):l=bpy.data.lights.new('p','POINT');l.energy=power;l.color=hx(col);l.shadow_soft_size=r;o=link(bpy.data.objects.new('p',l));o.location=loc;return o
def sun(d,power,col='#ffffff',ang=.02):l=bpy.data.lights.new('sun','SUN');l.energy=power;l.color=hx(col);l.angle=ang;o=link(bpy.data.objects.new('sun',l));o.rotation_euler=V(d).to_track_quat('-Z','Y').to_euler();return o
def cam(loc,at,lens=50,focus=None,f=2.8,roll=0):
    c=bpy.data.cameras.new('c');c.lens=lens;c.clip_end=20000;o=link(bpy.data.objects.new('c',c));o.location=loc;q=(V(at)-V(loc)).to_track_quat('-Z','Y');o.rotation_euler=(q@Euler((0,0,roll)).to_quaternion()).to_euler();bpy.context.scene.camera=o
    if focus is not None:c.dof.use_dof=True;c.dof.focus_distance=(V(focus)-V(loc)).length;c.dof.aperture_fstop=f
    return o
def fog(size,loc,density,col='#ffffff',an=.3):
    m=bpy.data.materials.new('fog')
    try:m.use_nodes=True
    except Exception:pass
    t=m.node_tree;out=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0];v=t.nodes.new('ShaderNodeVolumeScatter');v.inputs['Color'].default_value=(*hx(col),1);v.inputs['Density'].default_value=density;v.inputs['Anisotropy'].default_value=an;t.links.new(v.outputs[0],out.inputs['Volume'])
    for n in list(t.nodes):
        if n.type=='BSDF_PRINCIPLED':t.nodes.remove(n)
    return box(*size,loc=loc,m=m,bev=0)
def stars(n=2500,r=900,seed=2,smin=.35,smax=1.5):
    g=random.Random(seed);V_=[];F=[];c=[]
    for i in range(n):
        d=V((g.gauss(0,1),g.gauss(0,1),g.gauss(0,1))).normalized();x=d.orthogonal().normalized();y=d.cross(x);s=lerp(smin,smax,g.random()**5);p=d*r;k=len(V_);V_+=[p+x*s,p+y*s,p-x*s,p-y*s];F.append((k,k+1,k+2,k+3));c.append(g.choice(['#ffffff','#ffffff','#bcd4ff','#ffdcb0']))
    m=mat('star',None,emit='#ffffff',es=1.0);t=m.node_tree;a=[q for q in t.nodes if q.type=='ATTRIBUTE'][0];b=[q for q in t.nodes if q.type=='BSDF_PRINCIPLED'][0];t.links.new(a.outputs['Color'],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=2.2;return obj('stars',V_,F,m,c,0)
def render(path,w=1920,h=1080,spp=64,exposure=0,look='AgX - Medium High Contrast',bloom=.5,thr=.85,vig=.25,bounces=5):
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=bounces;c.diffuse_bounces=3;c.glossy_bounces=3;c.transmission_bounces=6;c.transparent_max_bounces=12;c.sample_clamp_indirect=6;c.caustics_reflective=c.caustics_refractive=False
    s.render.resolution_x=w;s.render.resolution_y=h;s.view_settings.view_transform='AgX'
    try:s.view_settings.look=look
    except Exception:pass
    s.view_settings.exposure=exposure;s.render.use_persistent_data=True;s.render.image_settings.file_format='PNG';s.render.filepath=path;bpy.ops.render.render(write_still=True);post(path,bloom,thr,vig)
def post(path,bloom=.5,thr=.85,vig=.25):
    from PIL import Image;from scipy.ndimage import gaussian_filter
    a=np.asarray(Image.open(path).convert('RGB'),np.float32)/255;h,w,_=a.shape;l=a.max(2,keepdims=True);b=a*np.clip((l-thr)/(1-thr),0,1);g=sum(np.stack([gaussian_filter(b[...,i],s*w/1920) for i in range(3)],-1)*k for s,k in((6,.5),(22,.45),(70,.4)));a=1-(1-a)*(1-np.clip(g*bloom,0,1));y,x=np.mgrid[-1:1:h*1j,-1:1:w*1j];a*=(1-vig*np.clip((x*x+y*y*.8)-.35,0,1.4)*.8)[...,None];a+=np.random.default_rng(1).normal(0,.006,(h,w,1));Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).save(path)
LIB=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'lib')
def load(n,loc=(0,0,0),rot=0,sc=1):
    "bring in a saved figure; rot 0 faces -Y"
    with bpy.data.libraries.load(f"{LIB}/{n}.blend") as(a,b):b.objects=a.objects
    e=None
    for o in b.objects:
        link(o)
        if o.parent is None:e=o
    e.location=loc;e.rotation_euler=(0,0,rot) if not hasattr(rot,'__len__') else rot;e.scale=(sc,)*3;return e
