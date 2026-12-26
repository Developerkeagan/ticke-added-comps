"""cast.py - who is in the film. PEOPLE holds the recipe for each human; person(name) builds one."""
from mh import *
SUIT=('male_elegantsuit01',dict(rough=.75))
PEOPLE={
'wanjiru':dict(gender=0,age=.60,weight=.34,muscle=.45,height=.55,prop=.95,race=dict(african=1),skin_='middleage_african_female',tint=(1.12,1.10,1.12),details={'nose-scale-horiz':-.25,'mouth-scale-horiz':.05,'l+r-cheek-bones':.35,'chin-width':-.25,'l+r-eye-scale':.12,'head-fat':-.3},brows='mindfront_eyebrows_07',browcol='#16100e',wear=['toigo_female_suit',('shoes03',dict(tint='#3a3230'))],S=[dict(n=42000,length=.030,col='#0d0908',gray=.03,lift=1.0,comb=(0,.05,.1),wild=.55,curl=.0035,front=.80,fade=.45,rad=.00006)]),
'reyes':dict(gender=1,age=.80,weight=.42,muscle=.75,height=.62,prop=.9,race=dict(caucasian=.7,asian=.3),skin_='old_caucasian_male',tint=(.80,.66,.56),details={'nose-hump':.4,'chin-width':.35,'chin-prominent':.35,'l+r-cheek-bones':.3,'head-fat':-.35,'eyebrows-trans':-.25},brows='mindfront_eyebrows_08',browcol='#4a4642',wear=[('male_elegantsuit01',dict(rough=.8,tint='#7c8a5c',val=1.0)),'shoes01'],S=[dict(n=30000,length=.017,col='#15100d',gray=.22,lift=.7,comb=(.1,-.25,0),wild=.16,fade=.65,front=.79),dict(n=14000,length=.0018,col='#2a221c',gray=.5,zone='beard',lift=.6,comb=(0,-.1,-.6),wild=.2,rad=.00005)]),
'dolores':dict(gender=0,age=.97,weight=.45,muscle=.35,height=.12,prop=.75,race=dict(caucasian=.8,african=.2),skin_='old_caucasian_female',tint=(.90,.78,.68),details={'mouth-laugh-lines':.4,'head-fat':.15},brows='mindfront_eyebrows_05',browcol='#a8a298',wear=['toigo_basic_tucked_t-shirt','mindfront_cardigan_long_open_front','toigo_wool_pants','toigo_flats'],S=[dict(n=30000,length=.045,col='#c8c4bc',gray=.5,lift=.45,comb=(0,.5,-.45),wild=.26,curl=.0045,front=.795,fade=.3,rad=.00006)]),
'chair':dict(gender=1,age=.78,weight=.5,muscle=.5,height=.6,prop=.85,race=dict(african=1),skin_='middleage_african_male',tint=(1.05,1.03,1.03),details={'nose-scale-horiz':-.1},brows='mindfront_eyebrows_08',browcol='#2a2624',wear=[SUIT,'shoes01'],S=[dict(n=20000,length=.006,col='#0e0b0a',gray=.4,lift=1,comb=(0,0,0),wild=.35,curl=.0016,front=.835,fade=.7),dict(n=11000,length=.006,col='#0e0b0a',gray=.6,zone='beard',lift=.7,comb=(0,-.1,-.4),wild=.4,curl=.001)]),
'minister':dict(gender=0,age=.66,weight=.36,muscle=.4,height=.5,prop=.95,race=dict(caucasian=1),skin_='middleage_caucasian_female',details={'nose-scale-horiz':-.2,'l+r-cheek-bones':.2},brows='mindfront_eyebrows_05',browcol='#4a3224',hair=('toigo_inverted_bob',dict(val=.75)),haircol='#33211a',wear=[('toigo_female_double-breasted_suit',{}),'toigo_ankle_boots_female']),
'aide':dict(gender=1,age=.52,weight=.35,muscle=.5,height=.58,prop=.95,race=dict(asian=1),skin_='young_asian_male',brows='mindfront_eyebrows_08',browcol='#14100e',wear=[('toigo_male_suit_3',{}),'shoes01'],S=[dict(n=20000,length=.045,col='#0c0908',lift=.55,comb=(.45,-.35,-.25),wild=.16,front=.815,fade=.72)]),
'soldier':dict(gender=1,age=.52,weight=.42,muscle=.85,height=.68,prop=.95,race=dict(caucasian=1),skin_='young_caucasian_male',tint=(.93,.84,.78),details={'chin-width':.3,'l+r-cheek-bones':.25,'head-fat':-.25},brows='mindfront_eyebrows_08',browcol='#3a2618',wear=[('joachip_cyborg_suit',dict(kind='armor'))],S=[dict(n=17000,length=.012,col='#2a1a10',lift=.8,comb=(0,-.3,0),wild=.18,fade=.75,front=.82)]),
}
def person(n,**k):
    q={**PEOPLE[n],**k};S=q.pop('S',[]);H=human(name=n,**q)
    for i,s in enumerate(S):strands(H,seed=i+1,**s)
    return H
def glb(i,h=None,rot=0,loc=(0,0,0),drop=(),keep=None):
    "bring in a library model by its short id: scaled to height h, standing on the floor, facing -Y"
    n0=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f'{AS}/glb/{i}/{i}.glb');N=[o for o in bpy.data.objects if o not in n0];bpy.context.view_layer.update()
    for o in list(N):
        if o.type=='MESH' and(o.name.startswith('Icosphere') or any(d in o.name for d in drop) or(keep and not any(d in o.name for d in keep))):N.remove(o);bpy.data.objects.remove(o)
        elif o.type in('LIGHT','CAMERA'):N.remove(o);bpy.data.objects.remove(o)
    P=points(N);lo,hi=np.percentile(P,.05,0),np.percentile(P,99.95,0);s=h/(hi[2]-lo[2]) if h else 1;e=link(bpy.data.objects.new(i,None));
    for o in N:
        if o.parent is None:mw=o.matrix_world.copy();o.parent=e
    c=V(((lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]));R=Matrix.Rotation(rot,4,'Z');e.matrix_world=Matrix.Scale(s,4)@Matrix.Translation(-c);r=link(bpy.data.objects.new(i+'_root',None));e.parent=r;r.location=loc;r.rotation_euler=(0,0,rot);r['s']=s;return r
def points(N):
    dg=bpy.context.evaluated_depsgraph_get();P=[]
    for o in N:
        if o.type=='MESH':m=o.evaluated_get(dg).data;a=np.zeros(len(m.vertices)*3);m.vertices.foreach_get('co',a);a=a.reshape(-1,3);M=np.array(o.matrix_world);P.append(a@M[:3,:3].T+M[:3,3])
    return np.concatenate(P)
def kids(e):return[o for o in e.children_recursive if o.type=='MESH']

def pbr(name,col,rough=.4,metal=0,wear=0,edge='#b8bcc4',coat=0,noise_=.25,scale=6,bump=.12,emit=None,es=0):
    "painted metal that looks used: grime in the hollows, bright metal on the edges"
    m,t,b=shader(name);L=t.links.new;g=nd(t,'ShaderNodeNewGeometry');n=nd(t,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=9;tc=nd(t,'ShaderNodeTexCoord');L(tc.outputs['Object'],n.inputs['Vector'])
    r=nd(t,'ShaderNodeMapRange');r.inputs[1].default_value=.51;r.inputs[2].default_value=.56;L(g.outputs['Pointiness'],r.inputs[0]);w=nd(t,'ShaderNodeMath',operation='MULTIPLY');L(r.outputs[0],w.inputs[0]);w.inputs[1].default_value=wear;mx=nd(t,'ShaderNodeMix',data_type='RGBA');c=np.array(hx(col));k=nd(t,'ShaderNodeValToRGB');k.color_ramp.elements[0].color=(*(c*(1-noise_)),1);k.color_ramp.elements[1].color=(*np.clip(c*(1+noise_),0,1),1);k.color_ramp.elements[0].position=.35;k.color_ramp.elements[1].position=.65;L(n.outputs[0],k.inputs[0]);L(w.outputs[0],mx.inputs[0]);L(k.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(*hx(edge),1);L(mx.outputs[2],b.inputs['Base Color']);mm=nd(t,'ShaderNodeMath',operation='MAXIMUM');L(w.outputs[0],mm.inputs[0]);mm.inputs[1].default_value=metal;L(mm.outputs[0],b.inputs['Metallic'])
    q=nd(t,'ShaderNodeMapRange');L(n.outputs[0],q.inputs[0]);q.inputs[1].default_value=.3;q.inputs[2].default_value=.7;q.inputs[3].default_value=rough-.1;q.inputs[4].default_value=rough+.14;L(q.outputs[0],b.inputs['Roughness']);b.inputs['Coat Weight'].default_value=coat;bp=nd(t,'ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.004;L(n.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
    if emit:b.inputs['Emission Color'].default_value=(*hx(emit),1);b.inputs['Emission Strength'].default_value=es
    return m
def regrade(e,hue=.5,sat=1,val=1,tint=None,rough=None,gamma=1):
    "recolour a library model without touching its texture detail"
    for m in {m for o in kids(e) for m in o.data.materials if m}:
        t=m.node_tree
        for b in [n for n in t.nodes if n.type=='BSDF_PRINCIPLED']:
            i=b.inputs['Base Color']
            if not i.links:continue
            s=i.links[0].from_socket;h=nd(t,'ShaderNodeHueSaturation');h.inputs['Hue'].default_value=hue;h.inputs['Saturation'].default_value=sat;h.inputs['Value'].default_value=val;t.links.new(s,h.inputs['Color']);o=h.outputs[0]
            if gamma!=1:g=nd(t,'ShaderNodeGamma');g.inputs[1].default_value=gamma;t.links.new(o,g.inputs[0]);o=g.outputs[0]
            if tint:mx=nd(t,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');mx.inputs[0].default_value=1;mx.inputs[7].default_value=(*hx(tint),1);t.links.new(o,mx.inputs[6]);o=mx.outputs[2]
            t.links.new(o,i)
            if rough is not None:
                for l in list(b.inputs['Roughness'].links):t.links.remove(l)
                b.inputs['Roughness'].default_value=rough
    return e
def fur(o,n,length,col,where,d=(0,0,-1),gray=0,rad=.00035,wild=.25,lift=.5,seed=1,S_=6,clump=.6):
    "strands on any mesh, in world space. where(p)->0..1 density"
    g=np.random.default_rng(seed);dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg);me=e.to_mesh();me.calc_loop_triangles();v=np.zeros(len(me.vertices)*3);me.vertices.foreach_get('co',v);M=np.array(o.matrix_world);v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3];T=np.array([t.vertices[:] for t in me.loop_triangles]);a,b,c=v[T[:,0]],v[T[:,1]],v[T[:,2]];nr=np.cross(b-a,c-a);ar=np.linalg.norm(nr,axis=1);w=ar*np.array([where(q) for q in (a+b+c)/3]);k=g.choice(len(T),n,p=w/w.sum());u=g.random((n,2));f=u.sum(1)>1;u[f]=1-u[f];p=a[k]+u[:,:1]*(b-a)[k]+u[:,1:]*(c-a)[k];nr=nr[k]/ar[k][:,None];e.to_mesh_clear()
    fl=np.array([[noise.noise(V(q*9)),noise.noise(V(q*9+9)),noise.noise(V(q*9+19))] for q in p]);P=np.zeros((n,S_,3));cur=p.copy();P[:,0]=p;L=length*g.uniform(.55,1.1,n)
    for s in range(1,S_):t_=s/(S_-1);dd=nr*lift*(1-t_)+np.array(d)*(.25+t_)+fl*clump+g.normal(0,wild*.4,(n,3));dd/=np.linalg.norm(dd,axis=1,keepdims=True);cur=cur+dd*(L/(S_-1))[:,None];P[:,s]=cur
    hc=bpy.data.hair_curves.new('fur');hc.add_curves([S_]*n);hc.attributes['position'].data.foreach_set('vector',P.ravel());ra=hc.attributes.get('radius') or hc.attributes.new('radius','FLOAT','POINT');ra.data.foreach_set('value',np.tile(rad*(1-.7*np.linspace(0,1,S_)),n));hc.materials.append(_hm(col,gray));return link(bpy.data.objects.new('fur',hc))
import mh;_hm=mh._hairmat
def trim(o,keep):
    "delete the part of a mesh that keep(world point) rejects"
    M=o.matrix_world.copy();bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if not keep(M@v.co)],context='VERTS');bm.to_mesh(o.data);bm.free();return o
# ---------- the watchers
def _oorin(V_,G):
    b=np.array(G['body']);top=V_[b,1].max();hd=V_[:,1]>top-2.45;y=(V_[:,1]-(top-2.45))/2.45
    k=np.clip((y-.42)/.58,0,1)*hd;V_[:,1]+=k**1.25*1.15;V_[:,2]-=k**1.6*.95;V_[:,0]*=1+.20*np.sin(np.pi*np.clip(k,0,1))*hd-.10*np.clip(1-y/.35,0,1)*hd*(y>0)
    n=(V_[:,1]>top-3.6)&(V_[:,1]<=top-2.0);nk=np.clip((V_[:,1]-(top-3.5))/1.0,0,1);V_[:,1]+=nk*.75
def watcher(robe='#2b3350',skin_t=(.62,.74,.92),**k):
    def sk(p):
        m=skinmat(p,skin_t,rough=.40,sss=.2,pores=.3,gray=.88);return m
    def ey():m,t,b=shader('oeye');b.inputs['Base Color'].default_value=(.004,.006,.012,1);b.inputs['Roughness'].default_value=.05;b.inputs['Coat Weight'].default_value=1;b.inputs['Specular IOR Level'].default_value=.8;return m
    H=human(**{**dict(name='watcher',gender=.4,age=.72,weight=.12,muscle=.2,height=.95,prop=.6,race=dict(asian=1),skin_='old_asian_male',warp=_oorin,skinf=sk,eyef=ey,brows=None,lashes=None,details={'l+r-eye-scale':1,'l+r-eye-height2':.9,'nose-scale-depth':-1,'nose-volume':-1,'nose-scale-horiz':-1,'nose-scale-vert':-.6,'mouth-scale-horiz':-.7,'mouth-upperlip-volume':-1,'mouth-lowerlip-volume':-1,'chin-width':-.9,'l+r-ear-scale':-1,'l+r-ear-wing':-1,'l+r-cheek-bones':1,'head-fat':-1,'measure-neck-circ':-.8,'head-invertedtriangular':1},wear=[('donitz_monk_robe',dict(tint=robe,sat=0,val=2.2,rough=.85))]),**k});return H
# ---------- the Skarn: horse below, something much worse above
def realize(o):
    "freeze a posed, parented mesh into plain world-space geometry"
    dg=bpy.context.evaluated_depsgraph_get();m=bpy.data.meshes.new_from_object(o.evaluated_get(dg),depsgraph=dg);m.transform(o.matrix_world);n=link(bpy.data.objects.new(o.name+'_r',m));return n
def skarn(tint='#6a5650',mane='#120c0a',armour=True,seed=1,plate='#3a2420'):
    e=glb('98c3f1c4',2.05,keep=['.008']);h=realize(kids(e)[0]);[bpy.data.objects.remove(o) for o in list(e.children_recursive)+[e]]
    trim(h,lambda p:not(p.z>1.20 and p.y<-.42) and not(p.y<-.42 and p.z>1.20+.9*(p.y+.42)*0+.0));T=glb('9975d04c',2.45);bpy.context.view_layer.update();t=realize(kids(T)[0]);[bpy.data.objects.remove(o) for o in list(T.children_recursive)+[T]]
    trim(t,lambda p:p.z>1.02 or(abs(p.x)>.42 and p.z>.62));t.data.transform(Matrix.Translation((0,-.50,.02)));root=link(bpy.data.objects.new('skarn',None))
    for m in h.data.materials:regrade_m(m,sat=.35,val=.55,tint=tint,rough=.55)
    for m in t.data.materials:regrade_m(m,sat=.8,val=.9,rough=.42)
    O=[h,t]
    O.append(fur(h,16000,.16,mane,lambda p:float(p[2]>1.02 and -.72<p[1]<-.12)*(1 if p[2]>1.12 else .5),(0,.25,-1),wild=.3,rad=.0005,seed=seed))
    O.append(fur(h,5000,.75,mane,lambda p:float(p[1]>.93 and 1.15<p[2]<1.62 and abs(p[0])<.09),(0,.18,-1),wild=.10,rad=.0008,lift=.7,S_=9,clump=.18,seed=seed+3))
    O.append(fur(h,7000,.09,mane,lambda p:float(p[2]<.30 and p[2]>.12),(0,0,-1),wild=.25,rad=.0005,seed=seed+5))
    if armour:O+=barding(h,t,plate)
    for o in O:o.parent=root
    return root
def regrade_m(m,sat=1,val=1,tint=None,rough=None):
    t=m.node_tree
    for b in [n for n in t.nodes if n.type=='BSDF_PRINCIPLED']:
        i=b.inputs['Base Color']
        if i.links:
            h=nd(t,'ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=sat;h.inputs['Value'].default_value=val;t.links.new(i.links[0].from_socket,h.inputs['Color']);o=h.outputs[0]
            if tint:mx=nd(t,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');mx.inputs[0].default_value=1;mx.inputs[7].default_value=(*hx(tint),1);t.links.new(o,mx.inputs[6]);o=mx.outputs[2]
            t.links.new(o,i)
        if rough is not None:
            for l in list(b.inputs['Roughness'].links):t.links.remove(l)
            b.inputs['Roughness'].default_value=rough
def barding(h,t,col='#3a2420'):
    "plates cut from the animal's own surface, so they fit it, lifted off and given thickness; war paint, gold rims"
    A=pbr('barding','#1d1a1c',.36,.9,.8,'#8a7a68',noise_=.4,scale=9,bump=.3);G=pbr('trimgold','#8a5a22',.35,1,.6,'#ffd890',scale=12);O=[]
    def shell(src,f,lift,th,m,rim=True,sub=1):
        o=link(src.copy());o.data=src.data.copy();o.name='plate';trim(o,f)
        if not len(o.data.polygons):bpy.data.objects.remove(o);return
        o.data.materials.clear();o.data.materials.append(m);bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0015)
        for _ in range(4):bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if not v.is_boundary],factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
        bm.normal_update()
        for v in bm.verts:v.co+=v.normal*lift
        B=[e for e in bm.edges if e.is_boundary];E_=[(e.verts[0].co.copy(),e.verts[1].co.copy()) for e in B];bm.to_mesh(o.data);bm.free();q=o.modifiers.new('s','SOLIDIFY');q.thickness=th;q.offset=1;q=o.modifiers.new('b','BEVEL');q.width=.004;q.segments=2;O.append(o)
        if rim and E_:
            c=bpy.data.curves.new('rim','CURVE');c.dimensions='3D';c.bevel_depth=.009;c.bevel_resolution=2
            for a,b in E_:s=c.splines.new('POLY');s.points.add(1);s.points[0].co=(*a,1);s.points[1].co=(*b,1)
            c.materials.append(G);O.append(link(bpy.data.objects.new('rim',c)))
    # overlapping bands along the flanks and rump
    for k,(y0,y1) in enumerate(((-.30,-.02),(-.06,.24),(.20,.52),(.48,.92))):shell(h,lambda p,y0=y0,y1=y1:y0<p.y<y1 and p.z>1.16-.10*math.cos((p.y-(y0+y1)/2)*9),.022+.010*(3-k),.012,A)
    shell(h,lambda p:p.y<-.30 and .86<p.z<1.20 and p.y<-.40+.35*abs(p.x),.030,.014,A)
    return O

def exo(h=1.92):
    "the powered exoskeleton trooper, split into cloth, frame, plates, visor by the creases of the sculpt"
    f=AS+'/glb/aa46909c/split.blend'
    if not os.path.exists(f):
        from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components as cc
        e=glb('aa46909c',h);O=[realize(o) for o in kids(e)];[bpy.data.objects.remove(o) for o in list(e.children_recursive)+[e]];o=join(O,'exo') if len(O)>1 else O[0];bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=2e-5);bm.normal_update();bm.faces.ensure_lookup_table();N=len(bm.faces);A=[(q.link_faces[0].index,q.link_faces[1].index) for q in bm.edges if len(q.link_faces)==2 and q.calc_face_angle(3)<.42];A=np.array(A);k,l=cc(coo_matrix((np.ones(len(A)),(A[:,0],A[:,1])),shape=(N,N)),directed=False)
        ar=np.array([q.calc_area() for q in bm.faces]);C_=np.array([q.calc_center_median() for q in bm.faces]);S_=np.bincount(l,ar);cz=np.stack([np.bincount(l,ar*C_[:,i])/np.maximum(S_,1e-12) for i in range(3)],1);g=np.random.default_rng(4);mi=np.zeros(k,int);big=S_>.030;mi[:]=1;mi[big]=0;sm=(S_>.0006)&(S_<.02);mi[sm&(g.random(k)<.16)]=2;mi[(cz[:,2]>1.66)]=1
        mi[big&(np.abs(cz[:,0])>.17)&(cz[:,2]<1.12)&(cz[:,2]>.2)&(S_<.16)]=1;mi[big&(np.abs(cz[:,0])>.15)&(cz[:,2]>1.42)&(cz[:,2]<1.62)]=1;vis=np.argmax(np.where((cz[:,2]>1.68)&(cz[:,1]<-.05),S_,0));mi[vis]=3;m=mi[l]
        for q,j in zip(bm.faces,m):q.material_index=int(j);q.smooth=True
        print('exo segments',k,[(int(i),round(float(S_[i]),4),np.round(cz[i],2).tolist()) for i in np.argsort(-S_)[:14]]);o.data.materials.clear();[o.data.materials.append(bpy.data.materials.new(f'slot{i}')) for i in range(4)];bm.to_mesh(o.data);bm.free();d=o.modifiers.new('d','DECIMATE');d.ratio=.45;q=realize(o);bpy.data.libraries.write(f,{q},compress=True);bpy.data.objects.remove(o)
    else:
        with bpy.data.libraries.load(f) as(a,b):b.objects=a.objects
        q=link(b.objects[0])
    M=[clothm('exocloth','#2c3026'),pbr('exoframe','#2a2d31',.38,.9,.9,'#b0b6bd',scale=14),pbr('exoorange','#a8501a',.45,.1,.8,'#c8ccd0',coat=.2,scale=10),None];v,t,b=shader('visor');b.inputs['Base Color'].default_value=(.004,.010,.014,1);b.inputs['Roughness'].default_value=.04;b.inputs['Metallic'].default_value=.6;b.inputs['Coat Weight'].default_value=1;M[3]=v
    for i,m in enumerate(M):q.data.materials[i]=m
    return q
def clothm(n,c):
    m,t,b=shader(n);b.inputs['Base Color'].default_value=(*hx(c),1);b.inputs['Roughness'].default_value=.85;b.inputs['Sheen Weight'].default_value=.3;w=nd(t,'ShaderNodeTexNoise');w.inputs['Scale'].default_value=500;tc=nd(t,'ShaderNodeTexCoord');t.links.new(tc.outputs['Object'],w.inputs['Vector']);bp=nd(t,'ShaderNodeBump');bp.inputs['Strength'].default_value=.3;bp.inputs['Distance'].default_value=.002;t.links.new(w.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],b.inputs['Normal']);return m
