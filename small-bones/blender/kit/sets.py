"""sets.py - places, crowds, space and things that move, for the lifelike films."""
from film import *
from PIL import Image as _I
FL=['2d3f1308','7076e13f','40280435','a812fc8b','1154b39b','550ad9f5','01323e4b','9e04c192','b458af2e','29d68824','d68b2ed1','573d195d','3edb23ec','9a49e336','464baec8','35731363','e951d392','bf6525e0']
def rm(e):[bpy.data.objects.remove(o) for o in list(e.children_recursive)+[e]]
def proto(i,h,frame=None,**k):
    "library model as one plain mesh, base on the floor, facing -Y"
    if frame is not None:bpy.context.scene.frame_set(frame)
    e=glb(i,h,**k);bpy.context.view_layer.update();O=[realize(o) for o in kids(e)];rm(e);o=join(O,i) if len(O)>1 else O[0];o.name='P_'+i;return o
def inst(p,loc=(0,0,0),rot=0,s=1):
    o=link(p.copy());o.location=loc;o.rotation_euler=rot if hasattr(rot,'__len__') else (0,0,rot);o.scale=(s,)*3 if not hasattr(s,'__len__') else s;o.hide_render=False;return o
def park(p):p.location=(0,0,-9000);p.hide_render=True;return p
def pm(name,a,scale=.4,tint='#ffffff',val=1,sat=1,rough=None,bump=.02,metal=0,coat=0):
    "scanned surface on anything, no unwrapping"
    m,t,b=shader(name);L=t.links.new;tc=nd(t,'ShaderNodeTexCoord');P=tc.outputs['Object'];c=tex(t,PH+a+'/diffuse.jpg',scale,P,False);h=nd(t,'ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=sat;h.inputs['Value'].default_value=val;L(c,h.inputs['Color']);x=nd(t,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');x.inputs[0].default_value=1;L(h.outputs[0],x.inputs[6]);x.inputs[7].default_value=(*hx(tint),1);L(x.outputs[2],b.inputs['Base Color'])
    if rough is None:L(tex(t,PH+a+'/rough.jpg',scale,P),b.inputs['Roughness'])
    else:b.inputs['Roughness'].default_value=rough
    bp=nd(t,'ShaderNodeBump');bp.inputs['Distance'].default_value=bump;L(tex(t,PH+a+'/displacement.jpg',scale,P),bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal']);b.inputs['Metallic'].default_value=metal;b.inputs['Coat Weight'].default_value=coat;return m
def em(name,col,es):return mat(name,col,emit=col,es=es)
def live(name,col,es=1,alpha=True):
    "glow whose strength is each object's own colour alpha, so one material serves hundreds"
    m,t,b=shader(name);t.nodes.remove(b);o=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0];i=nd(t,'ShaderNodeObjectInfo');e=nd(t,'ShaderNodeEmission');e.inputs[0].default_value=(*hx(col),1);q=nd(t,'ShaderNodeMath',operation='MULTIPLY');q.inputs[1].default_value=es;t.links.new(i.outputs['Alpha'],q.inputs[0]);t.links.new(q.outputs[0],e.inputs[1])
    if alpha:a=nd(t,'ShaderNodeAddShader');tr=nd(t,'ShaderNodeBsdfTransparent');t.links.new(e.outputs[0],a.inputs[0]);t.links.new(tr.outputs[0],a.inputs[1]);t.links.new(a.outputs[0],o.inputs[0])
    else:t.links.new(e.outputs[0],o.inputs[0])
    return m
def alpha(o,v):o.color=(1,1,1,max(0,v))
# ---------- making still sculpts breathe, look about and walk
class Alive:
    "breathing, weight shift, head turns, by bending the mesh itself. look(t)->yaw is optional"
    def __init__(s,o,seed=0,amp=1,head=.80,twist=.35):
        s.o=o;o.data=o.data.copy();n=len(o.data.vertices);v=np.zeros(n*3);o.data.vertices.foreach_get('co',v);s.v=v.reshape(-1,3);z=s.v[:,2];lo,hi=np.percentile(z,[1,99]);s.u=np.clip((z-lo)/(hi-lo),0,1.1);s.h=hi-lo;s.p=seed*1.7;s.a=amp;s.w=ss(head-.12,head+.03,s.u);s.b=np.exp(-((s.u-.65)/.16)**2);s.tw=twist
    def __call__(s,t,look=None,nod=0):
        p=s.p;v=s.v.copy();h=s.h;br=1+.018*s.a*s.b*math.sin(t*1.5+p);v[:,:2]*=br[:,None];v[:,0]+=h*.012*s.a*np.sin(t*.7+p)*s.u**1.5;v[:,1]+=h*.008*s.a*np.sin(t*.9+p*2)*s.u**1.5
        y=look if look is not None else s.tw*s.a*(noise.noise(V((t*.35,p,0)))*1.6);a=y*s.w+.25*y*s.u*(1-s.w);c,q=np.cos(a),np.sin(a);x0,y0=v[:,0].copy(),v[:,1].copy();v[:,0]=x0*c-y0*q;v[:,1]=x0*q+y0*c
        n=(nod+.06*s.a*noise.noise(V((t*.5,p,7))))*s.w;v[:,1]-=n*h*.18;v[:,2]-=np.abs(n)*h*.03;s.o.data.vertices.foreach_set('co',v.ravel().astype(np.float32));s.o.data.update()
class Walk:
    "two or four legs. Bends a still sculpt at hip and knee; put it at loc(t) yourself"
    def __init__(s,o,hip=.52,knee=.27,legs=2,ymid=0,stride=.5,arms=.0,armx=None):
        s.o=o;o.data=o.data.copy();n=len(o.data.vertices);v=np.zeros(n*3);o.data.vertices.foreach_get('co',v);s.v=v.reshape(-1,3);H=np.percentile(s.v[:,2],99.5);s.H=H;s.hz,s.kz=hip*H,knee*H;x,y,z=s.v.T;s.st=stride;s.legs=legs;s.wh=1-ss(s.hz-.05*H,s.hz+.07*H,z);s.wk=1-ss(s.kz-.03*H,s.kz+.03*H,z);s.ph=np.where(x>0,0,PI)
        if legs==4:s.ph=np.where(y<ymid,s.ph,s.ph+PI*.92);s.yc=np.where(y<ymid,np.median(y[(y<ymid)&(z<.2*H)]),np.median(y[(y>=ymid)&(z<.2*H)]))
        else:s.yc=np.median(y[z<.25*H])
        s.arm=arms;s.wa=(np.abs(x)>(armx or .17*H))*ss(.80*H,.70*H,z)*(z>.38*H) if arms else None
    def __call__(s,ph,amp=1):
        v=s.v.copy();a=s.st*amp*np.sin(ph+s.ph);k=1.0*amp*np.clip(np.cos(ph+s.ph),0,1)*(.8 if s.legs==4 else .75)+.06
        def rot(w,pz,py,an):
            c,q=np.cos(an*w),np.sin(an*w);dy,dz=v[:,1]-py,v[:,2]-pz;v[:,1]=py+dy*c-dz*q;v[:,2]=pz+dy*q+dz*c
        rot(s.wk,s.kz,s.yc,k);rot(s.wh,s.hz,s.yc,-a)
        if s.arm:rot(s.wa*(1),.76*s.H,0,s.arm*np.sin(ph+np.where(s.v[:,0]>0,PI,0)))
        lo=np.percentile(v[s.wk>.5,2],.8);v[:,2]-=lo;tw=.05*amp*math.sin(ph)*(1-s.wh);c,q=np.cos(tw),np.sin(tw);x0=v[:,0].copy();v[:,0]=x0*c-v[:,1]*q;v[:,1]=x0*q+v[:,1]*c;s.o.data.vertices.foreach_set('co',v.ravel().astype(np.float32));s.o.data.update()
class Skarn:
    def __init__(s,seed=1,tint='#6a5650',loc=(0,0,0),rot=0):
        s.r=skarn(seed=seed,tint=tint);s.r.location=loc;s.r.rotation_euler=(0,0,rot);s.O=[o for o in s.r.children if o.type=='MESH' and o.name.startswith(('defaultMaterial','Object'))];s.h=max(s.O,key=lambda o:-min(v.co.z for v in o.data.vertices)*0+max(v.co.y for v in o.data.vertices));s.t=[o for o in s.O if o!=s.h][0];s.w=Walk(s.h,hip=.62,knee=.29,legs=4,ymid=.1,stride=.42);s.a=Alive(s.t,seed,1.6,.72,.30);s.furs=[o for o in s.r.children if o.type=='CURVES'];s.lo=[o for o in s.furs][-1]
    def walk(s,ph,t=0,amp=1):s.w(ph,amp);s.lo.hide_render=True;s.a(t);s.r.rotation_euler.x=.02*math.sin(ph*2)
    def still(s,t,**k):s.a(t,**k)
# ---------- people
def sit(H,z=.44,lean=.08):
    "on a chair whose seat is z high; the rig's origin is the point on the floor under the hips"
    k=H.h/1.75;d=z+.10-H.rig.data.bones['pelvis'].head_local.z;H.sitz=d
    for q,x in(('l',1),('r',-1)):H.foot(q,(x*.12*k,-.46*k,-d+.09))
    H.turn('spine_01',pitch=lean);return d
def seat(H,x,y,rot,z=.44):d=sit(H,z);H.rig.location=(x,y,d);H.rig.rotation_euler=(0,0,rot);return H
class Act:
    "small human things: breathing, blinking, shifting eyes and head, talking"
    def __init__(s,H,seed=0,base=None,yaw=0,pitch=0):s.H=H;s.p=seed*3.1;s.b=base or {};s.y=yaw;s.x=pitch
    def __call__(s,t,talk=0,yaw=None,pitch=None,**f):
        p=s.p;H=s.H;y=(s.y if yaw is None else yaw)+.06*noise.noise(V((t*.5,p,0)))+talk*.07*noise.noise(V((t*1.3,p,4)));x=(s.x if pitch is None else pitch)+.05*noise.noise(V((t*.45,p,3)))+talk*.07*noise.noise(V((t*1.6,p,8)));H.turn('neck_01',yaw=y*.4,pitch=x*.4);H.turn('head',yaw=y*.6,pitch=x*.6,roll=.04*noise.noise(V((t*.4,p,6))));q=dict(s.b);q.update(f);c=(t+p)%3.4;q['eyeBlink']=max(q.get('eyeBlink',0),max(0,1-abs(c-.25)/.16))
        if talk:j=abs(noise.noise(V((t*3.1,p,1))))*1.5+.25*max(0,math.sin(t*9+p));q['jawOpen']=q.get('jawOpen',0)+min(.55,j*.42)*talk;q['mouthFunnel']=max(0,noise.noise(V((t*2.7,p,2))))*.6*talk;q['mouthStretch']=max(0,-noise.noise(V((t*2.7,p,2))))*.5*talk
        for k in H.keys if hasattr(H,'keys') else ():pass
        H.face(**q)
# ---------- space
def starworld(st=1,neb='#1a2238',nb=.35):
    w=bpy.data.worlds.new('sp');bpy.context.scene.world=w;w.use_nodes=True;t=w.node_tree;b=[n for n in t.nodes if n.type=='BACKGROUND'][0];L=t.links.new;tc=nd(t,'ShaderNodeTexCoord');G=tc.outputs['Generated'];s=None
    for sc,th,pw in((190,.055,3.2),(75,.030,9)):
        v=nd(t,'ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=sc;L(G,v.inputs['Vector']);r=nd(t,'ShaderNodeMapRange');r.inputs[1].default_value=0;r.inputs[2].default_value=th*2.6;r.inputs[3].default_value=1;r.inputs[4].default_value=0;L(v.outputs['Distance'],r.inputs[0]);q=nd(t,'ShaderNodeMath',operation='POWER');L(r.outputs[0],q.inputs[0]);q.inputs[1].default_value=2;sp=nd(t,'ShaderNodeSeparateXYZ');L(v.outputs['Color'],sp.inputs[0]);k=nd(t,'ShaderNodeMath',operation='POWER');L(sp.outputs[0],k.inputs[0]);k.inputs[1].default_value=5;m=nd(t,'ShaderNodeMath',operation='MULTIPLY');L(q.outputs[0],m.inputs[0]);L(k.outputs[0],m.inputs[1]);m2=nd(t,'ShaderNodeMath',operation='MULTIPLY');L(m.outputs[0],m2.inputs[0]);m2.inputs[1].default_value=pw*st
        if s is None:s=m2.outputs[0]
        else:a=nd(t,'ShaderNodeMath',operation='ADD');L(s,a.inputs[0]);L(m2.outputs[0],a.inputs[1]);s=a.outputs[0]
    n=nd(t,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.2;n.inputs['Detail'].default_value=9;n.inputs['Distortion'].default_value=.6;L(G,n.inputs['Vector']);r=nd(t,'ShaderNodeMapRange');r.inputs[1].default_value=.5;r.inputs[2].default_value=.85;r.inputs[4].default_value=nb;L(n.outputs[0],r.inputs[0]);x=nd(t,'ShaderNodeMix',data_type='RGBA');x.inputs[6].default_value=(0,0,0,1);x.inputs[7].default_value=(*hx(neb),1);L(r.outputs[0],x.inputs[0]);ad=nd(t,'ShaderNodeMix',data_type='RGBA',blend_type='ADD');ad.inputs[0].default_value=1;L(x.outputs[2],ad.inputs[6]);cb=nd(t,'ShaderNodeCombineColor');[L(s,cb.inputs[i]) for i in range(3)];L(cb.outputs[0],ad.inputs[7]);L(ad.outputs[2],b.inputs[0]);b.inputs[1].default_value=1
def sphere(r,m,loc=(0,0,0),seg=128,name='sph'):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,radius=r,location=loc);o=bpy.context.object;o.name=name;o.data.shade_smooth();o.data.materials.append(m);return o
def atmo(r,col,loc=(0,0,0),es=1.6,k=3.2,sd=(1,0,0)):
    "the thin lit skin of air at a planet's edge, only on the sunny side"
    m,t,b=shader('atmo');t.nodes.remove(b);o=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0];L=t.links.new;w=nd(t,'ShaderNodeLayerWeight');w.inputs[0].default_value=.5;f=nd(t,'ShaderNodeMath',operation='SUBTRACT');f.inputs[0].default_value=1;L(w.outputs['Facing'],f.inputs[1]);ff=nd(t,'ShaderNodeMapRange');L(f.outputs[0],ff.inputs[0]);ff.inputs[1].default_value=0;ff.inputs[2].default_value=.34;p=nd(t,'ShaderNodeMath',operation='POWER');L(ff.outputs[0],p.inputs[0]);p.inputs[1].default_value=1.7
    iv=nd(t,'ShaderNodeMapRange');L(f.outputs[0],iv.inputs[0]);iv.inputs[1].default_value=.34;iv.inputs[2].default_value=1;iv.inputs[3].default_value=1;iv.inputs[4].default_value=.018;mu=nd(t,'ShaderNodeMath',operation='MULTIPLY');L(p.outputs[0],mu.inputs[0]);L(iv.outputs[0],mu.inputs[1]);g=nd(t,'ShaderNodeNewGeometry');d=nd(t,'ShaderNodeVectorMath',operation='DOT_PRODUCT');L(g.outputs['Normal'],d.inputs[0]);d.inputs[1].default_value=V(sd).normalized();s=nd(t,'ShaderNodeMapRange');L(d.outputs['Value'],s.inputs[0]);s.inputs[1].default_value=-.25;s.inputs[2].default_value=.45;m2=nd(t,'ShaderNodeMath',operation='MULTIPLY');L(mu.outputs[0],m2.inputs[0]);L(s.outputs[0],m2.inputs[1]);m3=nd(t,'ShaderNodeMath',operation='MULTIPLY');L(m2.outputs[0],m3.inputs[0]);m3.inputs[1].default_value=es;e=nd(t,'ShaderNodeEmission');e.inputs[0].default_value=(*hx(col),1);L(m3.outputs[0],e.inputs[1]);a=nd(t,'ShaderNodeAddShader');tr=nd(t,'ShaderNodeBsdfTransparent');L(e.outputs[0],a.inputs[0]);L(tr.outputs[0],a.inputs[1]);L(a.outputs[0],o.inputs[0]);q=sphere(r,m,loc,96,'atmo');q.visible_shadow=False;return q
def earth(r=10,loc=(0,0,0),sd=(1,-.4,.3),rot=0,lights=1,energy=5,clouds=True,tilt=.4):
    "Earth from NASA imagery: seas that shine, city lights on the dark side, cloud layer, air"
    D_=AS+'/earth/';sd=V(sd).normalized();m,t,b=shader('earth');L=t.links.new
    def T(f,c=True):n=nd(t,'ShaderNodeTexImage');n.image=bpy.data.images.load(D_+f,check_existing=True);n.image.colorspace_settings.name='sRGB' if c else 'Non-Color';n.interpolation='Cubic';return n.outputs[0]
    L(T('earth_atmos_2048.jpg'),b.inputs['Base Color']);sp=T('earth_specular_2048.jpg',False);r_=nd(t,'ShaderNodeMapRange');L(sp,r_.inputs[0]);r_.inputs[3].default_value=.9;r_.inputs[4].default_value=.33;L(r_.outputs[0],b.inputs['Roughness']);nm=nd(t,'ShaderNodeNormalMap');nm.inputs[0].default_value=1.6;L(T('earth_normal_2048.jpg',False),nm.inputs[1]);L(nm.outputs[0],b.inputs['Normal'])
    g=nd(t,'ShaderNodeNewGeometry');d=nd(t,'ShaderNodeVectorMath',operation='DOT_PRODUCT');L(g.outputs['Normal'],d.inputs[0]);d.inputs[1].default_value=sd;k=nd(t,'ShaderNodeMapRange');L(d.outputs['Value'],k.inputs[0]);k.inputs[1].default_value=.02;k.inputs[2].default_value=-.18;k.inputs[4].default_value=4*lights;c=nd(t,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');c.inputs[0].default_value=1;pw=nd(t,'ShaderNodeGamma');pw.inputs[1].default_value=1.7;L(T('earth_lights_2048.png'),pw.inputs[0]);L(pw.outputs[0],c.inputs[6]);c.inputs[7].default_value=(1,.72,.42,1);L(c.outputs[2],b.inputs['Emission Color']);L(k.outputs[0],b.inputs['Emission Strength']);root=link(bpy.data.objects.new('earth',None));root.location=loc;o=sphere(r,m,name='earth');o.parent=root;o.rotation_euler=(tilt,0,rot);root['l']=1;cl=None
    if clouds:
        m2,t2,b2=shader('clouds');n=nd(t2,'ShaderNodeTexImage');n.image=bpy.data.images.load(D_+'earth_clouds_1024.png');n.interpolation='Cubic';tx=nd(t2,'ShaderNodeTexCoord');nn=nd(t2,'ShaderNodeTexNoise');nn.inputs['Scale'].default_value=9/r*1.0;nn.inputs['Detail'].default_value=10;t2.links.new(tx.outputs['Object'],nn.inputs['Vector']);a=nd(t2,'ShaderNodeMath',operation='MULTIPLY');t2.links.new(n.outputs[1],a.inputs[0]);rr=nd(t2,'ShaderNodeMapRange');rr.inputs[1].default_value=.36;rr.inputs[2].default_value=.62;rr.inputs[3].default_value=.25;rr.inputs[4].default_value=1.25;t2.links.new(nn.outputs[0],rr.inputs[0]);t2.links.new(rr.outputs[0],a.inputs[1]);a.use_clamp=True;t2.links.new(a.outputs[0],b2.inputs['Alpha']);b2.inputs['Base Color'].default_value=(.95,.96,1,1);b2.inputs['Roughness'].default_value=1;cl=sphere(r*1.006,m2,name='clouds');cl.parent=root;cl.rotation_euler=(tilt,0,rot)
    A=atmo(r*1.022,'#5aa6ff',es=2.2*energy/5,sd=sd);A.parent=root;l=bpy.data.lights.new('sun','SUN');l.energy=energy;l.angle=.005;lo=link(bpy.data.objects.new('sun',l));lo.rotation_euler=sd.to_track_quat('Z','Y').to_euler();root['sd']=list(sd);return root,o,cl
def planetm(name,cols,bands=3,sc=1.5,rough=.8,turb=1,stretch=6):
    "gas giants and odd worlds: folded bands"
    m,t,b=shader(name);L=t.links.new;tc=nd(t,'ShaderNodeTexCoord');mp=nd(t,'ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,stretch);L(tc.outputs['Normal'],mp.inputs[0]);n=nd(t,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=12;n.inputs['Distortion'].default_value=turb;L(mp.outputs[0],n.inputs['Vector']);r=nd(t,'ShaderNodeValToRGB');E=r.color_ramp;k=len(cols)
    for i,c in enumerate(cols):
        e=E.elements[i] if i<2 else E.elements.new(.5);e.position=.28+.44*i/(k-1);e.color=(*hx(c),1)
    L(n.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough;return m
def rocks(n,spread,s=(.1,1),seed=1,kind='namaqualand_boulder_05',tint='#8a8078'):
    p=gltf(kind,1);[regrade_m(m,sat=.4,val=1,tint=tint,rough=.95) for m in p.data.materials];park(p);g=np.random.default_rng(seed);O=[]
    for i in range(n):O.append((inst(p,tuple(g.normal(0,1,3)*spread),tuple(g.uniform(0,6,3)),float(g.uniform(*s)**1.5)),V(g.normal(0,1,3)*.3)))
    return O
class Booms:
    "explosions: a cluster of soft billows that flash white, burn orange, cool to dark smoke, plus sparks. fire(t,loc,r) schedules one"
    N=30
    def __init__(s,seed=1):
        s.L=[];s.g=np.random.default_rng(seed);m,t,b=shader('fire');t.nodes.remove(b);L=t.links.new;o=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0]
        def M(op,a,b=None,c=None,cl=False):
            n=nd(t,'ShaderNodeMath',operation=op);n.use_clamp=cl
            for k,q in enumerate((a,b,c)):
                if q is None:continue
                if isinstance(q,(int,float)):n.inputs[k].default_value=q
                else:L(q,n.inputs[k])
            return n.outputs[0]
        tc=nd(t,'ShaderNodeTexCoord');oi=nd(t,'ShaderNodeObjectInfo');n=nd(t,'ShaderNodeTexNoise');n.noise_dimensions='4D';n.inputs['Scale'].default_value=1.7;n.inputs['Detail'].default_value=8;n.inputs['Roughness'].default_value=.62;n.inputs['Distortion'].default_value=.6;L(tc.outputs['Object'],n.inputs['Vector'])
        sp=nd(t,'ShaderNodeSeparateColor');L(oi.outputs['Color'],sp.inputs[0]);age=sp.outputs[0];L(M('MULTIPLY_ADD',age,.7,M('MULTIPLY',oi.outputs['Random'],40)),n.inputs['W'])
        g=nd(t,'ShaderNodeNewGeometry');dt=nd(t,'ShaderNodeVectorMath',operation='DOT_PRODUCT');L(g.outputs['Normal'],dt.inputs[0]);L(g.outputs['Incoming'],dt.inputs[1]);core=M('ABSOLUTE',dt.outputs['Value']);nz_=M('SUBTRACT',n.outputs[0],.5)
        temp=M('SUBTRACT',M('ADD',M('MULTIPLY',core,.42),M('MULTIPLY_ADD',nz_,2.0,.42)),M('MULTIPLY',age,.78))
        r=nd(t,'ShaderNodeValToRGB');E=r.color_ramp;E.elements[0].position=.10;E.elements[0].color=(.012,.008,.007,1);E.elements[1].position=1;E.elements[1].color=(1,.62,.22,1)
        for p,c in((.30,(.10,.014,.003,1)),(.50,(.75,.085,.006,1)),(.74,(1,.27,.03,1))):E.elements.new(p).color=c
        L(temp,r.inputs[0]);e=nd(t,'ShaderNodeEmission');L(r.outputs[0],e.inputs[0]);L(M('MULTIPLY',oi.outputs['Alpha'],1.0),e.inputs[1])
        al=M('MULTIPLY',M('SUBTRACT',M('ADD',M('POWER',core,1.5),M('MULTIPLY',nz_,2.3)),M('MULTIPLY_ADD',sp.outputs[1],1.25,.10)),1.35,cl=True);al=M('MULTIPLY',al,M('SUBTRACT',1,g.outputs['Backfacing']))
        mx=nd(t,'ShaderNodeMixShader');L(al,mx.inputs[0]);L(nd(t,'ShaderNodeBsdfTransparent').outputs[0],mx.inputs[1]);L(e.outputs[0],mx.inputs[2]);L(mx.outputs[0],o.inputs[0]);s.m=m
        bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=4,radius=1);me=bpy.data.meshes.new('boom');bm.to_mesh(me);bm.free();me.shade_smooth();me.materials.append(m);s.me=me;s.sm=live('spark','#ff9a40',16);bm=bmesh.new()
        for i in range(90):
            d=V(s.g.normal(0,1,3)).normalized()*float(s.g.uniform(.3,1));w=d.orthogonal().normalized()*.004;f=[bm.verts.new(q) for q in(d*.93+w,d*.93-w,d)];bm.faces.new(f)
        s.sp=bpy.data.meshes.new('sp');bm.to_mesh(s.sp);bm.free();s.sp.materials.append(s.sm)
    def fire(s,t,loc,r,life=1.6,vel=(0,0,0)):
        q=link(bpy.data.objects.new('sp',s.sp));q.rotation_euler=tuple(s.g.uniform(0,6,3));q.visible_shadow=False;K=[]
        for i in range(s.N):
            o=link(bpy.data.objects.new('boom',s.me));o.visible_shadow=False;o.rotation_euler=tuple(s.g.uniform(0,6,3));d=V(s.g.normal(0,1,3)).normalized();a=(i/s.N)**.6;K.append((o,d*a*float(s.g.uniform(.6,1.45)),float(s.g.uniform(.26,.62))*(1.1-.55*a),float(s.g.uniform(0,.12))+.10*a))
        s.L.append((t,V(loc),r,life*1.25,K,q,V(vel)));return s
    def __call__(s,t):
        for t0,p,r,L,K,q,v in s.L:
            u=(t-t0)/L;h=bool(u<0 or u>1);q.hide_render=h
            for o,*_ in K:o.hide_render=h
            if h:continue
            k=1-(1-u)**4;c=p+v*(t-t0);q.location=c;q.scale=(max(.01,r*2.8*(1-(1-u)**2)),)*3;q.color=(1,1,1,(1-u)**2);fl=2.2*math.exp(-u*9)+2.3*(1-u)**1.2
            for o,d,z,dl in K:w=min(1,u*1.05+dl*min(1,u*6));o.location=c+d*(r*k*.82);o.scale=(max(.01,r*z*(.30+.70*k)*(1+.35*u)),)*3;o.color=(w,ss(.25,1,w),0,fl)
def ray(name,col,es=22):
    "a beam: call b(a,b,r,strength)"
    m=live(name,col,es);t=m.node_tree;L=t.links.new;e=[n for n in t.nodes if n.type=='EMISSION'][0];src=e.inputs[1].links[0].from_socket
    g=nd(t,'ShaderNodeNewGeometry');dt=nd(t,'ShaderNodeVectorMath',operation='DOT_PRODUCT');cr=nd(t,'ShaderNodeVectorMath',operation='CROSS_PRODUCT');tr=nd(t,'ShaderNodeVectorTransform',vector_type='VECTOR',convert_from='OBJECT',convert_to='WORLD');tr.inputs[0].default_value=(0,0,1);L(g.outputs['Incoming'],cr.inputs[0]);L(tr.outputs[0],cr.inputs[1]);nm=nd(t,'ShaderNodeVectorMath',operation='NORMALIZE');L(cr.outputs[0],nm.inputs[0]);L(g.outputs['Normal'],dt.inputs[0]);L(nm.outputs[0],dt.inputs[1])
    def M(op,a,b,c=None):
        n=nd(t,'ShaderNodeMath',operation=op)
        for k,q in enumerate((a,b,c)):
            if q is None:continue
            if isinstance(q,(int,float)):n.inputs[k].default_value=q
            else:L(q,n.inputs[k])
        return n.outputs[0]
    x2=M('MULTIPLY',dt.outputs['Value'],dt.outputs['Value']);w=M('ADD',M('MULTIPLY',M('POWER',M('SUBTRACT',1,x2),2),.022),M('POWER',2.718,M('MULTIPLY',x2,-26)));L(M('MULTIPLY',src,w),e.inputs[1])
    bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=2.6,depth=1,end_fill_type='NOTHING');o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(m);o.visible_shadow=False
    def f(a,b,r,st,k=o):
        a,b=V(a),V(b);d=b-a;k.hide_render=bool(st<=.004);k.location=(a+b)/2;k.rotation_mode='QUATERNION';k.rotation_quaternion=d.to_track_quat('Z','Y');k.scale=(r,r,max(d.length,.01));alpha(k,st)
    f.o=o;return f
def eng(col='#ff5a28',es=25):return live('eng'+col[1:],col,es)
# ---------- crowds of ships
def swarm(p,n,fn,seed=1,s=1):
    g=np.random.default_rng(seed);O=[(inst(p,(0,0,0),0,s),g.random(6)) for _ in range(n)]
    def up(t):
        for o,k in O:
            a,b=fn(t,k),fn(t+.05,k)
            if a is None or b is None:o.hide_render=True;continue
            o.hide_render=False;o.location=a;d=V(b)-V(a);o.rotation_euler=(-d).to_track_quat('Y','Z').to_euler() if d.length>1e-6 else o.rotation_euler
    up.O=O;return up
# ---------- the fossil
def bonemat(tint='#b08a62',glow_=True):
    m,t,b=shader('fossil');L=t.links.new;tc=nd(t,'ShaderNodeTexCoord');n=nd(t,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=9;n.inputs['Detail'].default_value=12;L(tc.outputs['Object'],n.inputs['Vector']);r=nd(t,'ShaderNodeValToRGB');r.color_ramp.elements[0].position=.34;r.color_ramp.elements[0].color=(*hx('#5a3820'),1);r.color_ramp.elements[1].position=.62;r.color_ramp.elements[1].color=(*hx(tint),1);L(n.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.62;bp=nd(t,'ShaderNodeBump');bp.inputs['Distance'].default_value=.006;bp.inputs['Strength'].default_value=.7;n2=nd(t,'ShaderNodeTexNoise');n2.inputs['Scale'].default_value=40;n2.inputs['Detail'].default_value=8;L(tc.outputs['Object'],n2.inputs['Vector']);L(n2.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
    if glow_:
        i=nd(t,'ShaderNodeObjectInfo');v=nd(t,'ShaderNodeTexNoise');v.inputs['Scale'].default_value=26;v.inputs['Distortion'].default_value=2.5;L(tc.outputs['Object'],v.inputs['Vector']);w=nd(t,'ShaderNodeMapRange');w.inputs[1].default_value=.56;w.inputs[2].default_value=.64;L(v.outputs[0],w.inputs[0]);q=nd(t,'ShaderNodeMath',operation='MULTIPLY');L(w.outputs[0],q.inputs[0]);L(i.outputs['Alpha'],q.inputs[1]);q2=nd(t,'ShaderNodeMath',operation='MULTIPLY');L(q.outputs[0],q2.inputs[0]);q2.inputs[1].default_value=9;b.inputs['Emission Color'].default_value=(.10,.50,1,1);L(q2.outputs[0],b.inputs['Emission Strength'])
    return m
def fossil(L_=1.0):
    "a six-legged animal nobody has ever seen: a scanned skeleton with an extra pair of legs and the wrong skull"
    o=proto('a5d0bb8f',1);d=o.modifiers.new('d','DECIMATE');d.ratio=.35;q=realize(o);bpy.data.objects.remove(o);o=q;X=np.zeros(len(o.data.vertices)*3);o.data.vertices.foreach_get('co',X);X=X.reshape(-1,3);lo,hi=X.min(0),X.max(0);k=L_/(hi[1]-lo[1]);o.data.transform(Matrix.Scale(k,4)@Matrix.Translation((0,-(lo[1]+hi[1])/2,0)));H=(hi[2]-lo[2])*k;Q=X.copy();Q[:,1]-=(lo[1]+hi[1])/2;Q=Q*k;F=Q[Q[:,2]<.07*H];yf,yh=np.median(F[F[:,1]<np.median(F[:,1])+.0,1]),np.median(F[F[:,1]>F[:,1].mean(),1]);c=link(o.copy());c.data=o.data.copy();trim(c,lambda p:abs(p.y-yf-.02*L_)<.12*L_ and p.z<.66*H and abs(p.x)>.02*L_);c.data.transform(Matrix.Translation((0,(yh-yf)*.46,0)));o=join([o,c],'fossil');o.data.materials.clear();o.data.materials.append(bonemat());alpha(o,0);o['H']=H;return o
def lying(o,loc,rot=0,sink=.05):
    "on its side, half in the ground"
    o.rotation_euler=(0,PI/2*.96,rot);bpy.context.view_layer.update();P=points([o]);o.location=V(loc)-V((P[:,0].mean(),P[:,1].mean(),P[:,2].min()+sink));return o
# ---------- rooms
PP=dict(
 tunde=('chair',dict(age=.40,weight=.30,muscle=.42,height=.46,prop=.9,skin_='young_african_male',tint=(1.10,1.06,1.05),details={'nose-scale-horiz':-.15,'l+r-eye-scale':.25,'l+r-cheek-bones':.25,'chin-width':-.15,'head-fat':-.15},wear=[('elvs_crude_t-shirt_male',dict(tint='#c8963c',val=1.1)),('toigo_wool_pants',dict(tint='#4a5468',push=.014,smooth=8,rough=.9)),('toigo_flats',dict(tint='#5a3a22'))],S=[dict(n=34000,length=.011,col='#0b0807',lift=1,comb=(0,0,0),wild=.45,curl=.0022,front=.825,fade=.8)])),
 ilse=('minister',dict(age=.74,weight=.20,muscle=.40,height=.60,skin_='middleage_caucasian_female',tint=(.98,.90,.84),details={'nose-hump':.4,'nose-scale-horiz':-.2,'l+r-cheek-bones':.6,'head-fat':-.6,'mouth-scale-horiz':-.15},hair=('toigo_inverted_bob',dict(val=.9)),haircol='#5a4a40',browcol='#2c211b',wear=[('elvs_male_shirt_untucked_bd1',dict(tint='#a8b4c0',sat=0,val=5)),('cortu_cargo_pants',dict(tint='#8a8468',sat=0,val=4)),('toigo_ankle_boots_female',dict(tint='#2e2620'))],S=[])),
 general=('reyes',dict(wear=[('toigo_fisherman_sweater',dict(push=.018,tint='#7c8456',sat=0,val=1.6)),('toigo_wool_pants',dict(push=.007,smooth=5,tint='#8a8c66',sat=0,val=3)),('toigo_ankle_boots_male',dict(tint='#40342a'))])),
 worker=('aide',dict(age=.62,race=dict(caucasian=.6,african=.4),skin_='middleage_caucasian_male',tint=(.82,.68,.58),wear=[('toigo_fisherman_sweater',dict(push=.018,tint='#6a7484')),('toigo_wool_pants',dict(push=.007,smooth=5,tint='#4a4a42')),('toigo_ankle_boots_male',dict(tint='#40342a'))])),
 worker2=('wanjiru',dict(age=.55,skin_='young_african_female',wear=[('mindfront_knitted_sweater_01',dict(tint='#7a5a3a')),('toigo_wool_pants',dict(tint='#3a4048')),('shoes03',dict(tint='#3a3230'))])),
 worker3=('reyes',dict(age=.7,height=.5,race=dict(asian=1),skin_='middleage_asian_male',tint=(1,1,1),wear=[('elvs_hooded_sweat_jacket1',{}),('toigo_wool_pants',dict(tint='#3a4454')),('toigo_ankle_boots_male',dict(tint='#40342a'))])),
 girl=('minister',dict(age=.36,height=.42,race=dict(caucasian=.7,asian=.3),skin_='young_caucasian_female',tint=(.86,.72,.62),hair=('elvs_double_mh_braid',{}),haircol='#4a342a',browcol='#2a1c14',wear=[('mindfront_knitted_sweater_02',dict(tint='#9a5a4a')),('toigo_wool_pants',dict(tint='#3a4454')),('shoes03',dict(tint='#6a5a4a'))])))
def who(n):
    if n in PP:b,k=PP[n];return person(b,**k)
    return person(n)
def council(light=1):
    "the meeting that never happened: bare concrete, one long table, one row of light"
    W=pm('conc','concrete_wall_008',.32,'#8a8a90',.62,.3);F=pm('cfloor','concrete_floor_worn_001',.4,'#6a6a70',.55,.3);T=pm('ctable','dark_wood',.6,'#8a6a58',.55,.8,rough=.28,coat=.5)
    box(12,16,.2,'#333',(0,0,-.1),m=F,bev=0);[box(.3,16,5,'#444',(x,0,2.4),m=W,bev=0) for x in(-5,5)];[box(12,.3,5,'#444',(0,y,2.4),m=W,bev=0) for y in(-7,7)];box(12,16,.3,'#222',(0,0,4.2),m=W,bev=0)
    box(1.7,6.4,.09,'#432',(0,0,.735),m=T,bev=.012);[box(1.1,.12,.69,'#222',(0,y,.345),m=pbr('leg','#1a1b1e',.4,.8),bev=.01) for y in(-2.4,0,2.4)]
    L=em('strip','#fff2dc',7*light);[box(.10,5.4,.03,'#fff',(x,0,2.75),m=L,bev=0) for x in(-.35,.35)];box(1.0,5.7,.06,'#111',(0,0,2.80),m=pbr('lampb','#141518',.35,.8),bev=.01);A=area((0,0,2.7),(0,0,0),1.2,430*light,'#fff0d8');A.data.shape='RECTANGLE';A.data.size_y=5.4
    c=gltf('modern_arm_chair_01',.86);park(c);O=[];area((0,-6.6,2.2),(0,0,1.2),4,60*light,'#a8c4ff');area((4.6,0,2.4),(-1,0,1.2),4,45*light,'#ffdcb0');area((-4.6,0,2.4),(1,0,1.2),4,45*light,'#a8c4ff')
    for i,y in enumerate((-2.2,-.75,.75,2.2)):
        for sd in(1,-1):O.append(inst(c,(sd*1.28,y,0),sd*PI/2+0))
    O.append(inst(c,(0,3.75,0),0));return O
def lab(level=1):
    "a real corridor-lab model with the lights of a place that is never shut"
    e=glb('88143cff');regrade(e,val=.75);k=area((0,-2,5.2),(0,-2,0),5,520*level,'#dfeaff');k2=area((0,7,5.2),(0,7,0),4,320*level,'#dfeaff');return e,(k,k2)
def hall(n=6,R0=9,dr=3.0,dz=1.35,seg=64):
    "where the races meet: rings of seats around a floor, a dome open to space"
    S_=pm('hstone','concrete_wall_008',.12,'#8a93a8',.55,.3,rough=.38,coat=.25);G=pbr('hgold','#8a6430',.3,1,.4,'#ffd890',scale=2);F=pm('hfloor','metal_plate_02',.18,'#5a6274',.6,.25,rough=.22,metal=.7);L=em('hl','#9fd4ff',4.5);W=em('hw','#ffcf90',3.5);gap=.32
    A=np.linspace(-PI/2+gap,1.5*PI-gap,seg);cyl((0,0,-.3),(0,0,0),R0,None,96,'#555',F);cyl((0,0,0),(0,0,.02),2.6,None,64,'#fff',G)
    for i in range(n):
        r,z=R0+i*dr,(i+1)*dz;P=[[(q*C(a),q*S(a),h) for a in A] for q,h in((r,z-dz),(r,z),(r+dr,z),(r+dr,z-dz-.4),(r,z-dz-.4))];v=[];f=[]
        for j,row in enumerate(P):v+=row
        m_=seg
        for j in range(4):f+=[(j*m_+k,j*m_+k+1,(j+1)*m_+k+1,(j+1)*m_+k) for k in range(m_-1)]
        o=obj('tier',v,f+[tuple(j*m_ for j in range(5)),tuple(j*m_+m_-1 for j in range(4,-1,-1))],S_,None,0);tube([(r-.02,0,0)]*0+[((r-.03)*C(a),(r-.03)*S(a),z-.06) for a in A],.035,6,'#fff',L if i%2==0 else W)
        rail=[((r+.12)*C(a),(r+.12)*S(a),z+.55) for a in A];tube(rail,.03,6,'#a80',G)
    R=R0+n*dr;zt=n*dz;[beam((R*C(a),R*S(a),zt-1),(R*.62*C(a),R*.62*S(a),zt+20),1.1,1.5,'#556',S_,.05) for a in np.linspace(0,2*PI,20,endpoint=False)+.08];[tube([(q*C(a),q*S(a),zt+h) for a in np.linspace(0,2*PI,97)],.35,8,'#a80',G) for q,h in((R*.62,20),(R*.81,10))]
    ringw=[[(R*C(a),R*S(a),z) for a in A] for z in(-1,zt+3.4)];obj('wall',ringw[0]+ringw[1],[(k,k+1,seg+k+1,seg+k) for k in range(seg-1)],S_,None,0)
    area((0,0,zt+17),(0,0,0),9,15000,'#dce8ff');[area((26*C(a),26*S(a),zt+9),(0,0,2),5,9000,c) for a,c in((.6,'#ffc890'),(2.5,'#8fc4ff'),(4.2,'#ffd8a8'))];return dict(R0=R0,dr=dr,dz=dz,n=n,gap=gap)
SZ={'e951d392':1.7,'b458af2e':1.7,'464baec8':1.4,'35731363':1.6,'01323e4b':2.0,'7076e13f':2.6,'bf6525e0':1.6,'40280435':2.2,'a812fc8b':2.4,'3edb23ec':2.2,'9a49e336':2.3,'29d68824':2.0}
def capw(p,w):
    "no body wider than w"
    P=points([p]);d=P.max(0)-P.min(0);k=min(1,w/max(d[0],d[1]*.8))
    if k<1:p.data.transform(Matrix.Scale(k,4))
    return p
def audience(H,ids=FL,n=70,seed=3,tiers=None,extra=()):
    "fill the tiers with every species; returns update(t)"
    P=[(capw(proto(k,SZ.get(k,2.1),frame=12),2.2),k) for k in ids];[park(p) for p,_ in P];P+=[(p,'x') for p in extra];g=np.random.default_rng(seed);A=[];D=[]
    for i in range(n):
        p,k=P[i%len(P)];ti=int(g.integers(*(tiers or (0,H['n']))));r=H['R0']+ti*H['dr']+1.4;a=g.uniform(-PI/2+H['gap']+.1,1.5*PI-H['gap']-.1)
        for _ in range(30):
            if all(abs(a-b)*r>1.9 or t2!=ti for b,t2 in D):break
            a=g.uniform(-PI/2+H['gap']+.1,1.5*PI-H['gap']-.1);ti=int(g.integers(*(tiers or (0,H['n']))));r=H['R0']+ti*H['dr']+1.4
        D.append((a,ti));o=inst(p,(r*C(a),r*S(a),(ti+1)*H['dz']),a-PI/2,g.uniform(1.15,1.4));A.append((o,g.random(),a-PI/2))
    def up(t,cheer=0):
        for o,q,r in A:o.rotation_euler=(.03*math.sin(t*(1+q)+q*9)*(1+3*cheer),.03*math.sin(t*.8+q*20)*(1+2*cheer),r+.18*noise.noise(V((t*.4,q*30,0))));o.location.z+=0
    up.A=A;return up
def dusty(n=140,box_=(6,6,3),c=(0,0,1.5),seed=1,r=.006,col='#ffe8c8',es=2):
    "motes in the light"
    g=np.random.default_rng(seed);m=em('mote',col,es);bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=1,radius=r);me=bpy.data.meshes.new('mote');bm.to_mesh(me);bm.free();me.materials.append(m);O=[(link(bpy.data.objects.new('mote',me)),V(c)+V(g.uniform(-.5,.5,3)*box_),g.random(3)) for _ in range(n)]
    def up(t):
        for o,p,q in O:o.location=p+V((math.sin(t*.3+q[0]*9)*.25,math.sin(t*.23+q[1]*9)*.25,math.sin(t*.2+q[2]*9)*.2))
    return up
def sparks(loc,n=60,seed=2,g_=9.8,sp=3.5,col='#ffb050',r=.008,dirn=(0,-1,.6)):
    g=np.random.default_rng(seed);m=em('spk',col,40);me=bpy.data.meshes.new('spk');me.from_pydata([(0,0,-2.2),(1,0,0),(-.5,.87,0),(-.5,-.87,0),(0,0,7)],[],[(0,1,2),(0,2,3),(0,3,1),(4,2,1),(4,3,2),(4,1,3)]);me.materials.append(m);O=[(link(bpy.data.objects.new('spk',me)),g.random(2),V(dirn).normalized()*sp*g.uniform(.4,1.2)+V(g.normal(0,1,3))*sp*.32) for _ in range(n)];l=point(loc,0,col,.05)
    def up(t,on=1):
        for o,q,v in O:
            L_=.5+.7*q[1];a=((t+q[0]*L_*3)%L_);p=V(loc)+v*a+V((0,0,-.5*g_*a*a));w=v+V((0,0,-g_*a));o.location=p;o.rotation_euler=w.to_track_quat('Z','Y').to_euler();o.scale=(r*(1-a/L_),)*3;o.hide_render=not on or p.z<.01
        l.data.energy=on*140*(.5+abs(noise.noise(V((t*13,seed,0))))*1.6)
    return up
def dust(col='#c89a74',n=10,seed=1,lum=.42,thick=.38):
    "soft puffs that rise from the ground. up(list of (pos,age 0..1,size))"
    m,t,b=shader('puff');t.nodes.remove(b);o=[q for q in t.nodes if q.type=='OUTPUT_MATERIAL'][0];L=t.links.new;d=nd(t,'ShaderNodeEmission');d.inputs[0].default_value=(*hx(col),1);d.inputs[1].default_value=lum;lw=nd(t,'ShaderNodeLayerWeight');a=nd(t,'ShaderNodeMath',operation='SUBTRACT');a.inputs[0].default_value=1;L(lw.outputs['Facing'],a.inputs[1]);p=nd(t,'ShaderNodeMath',operation='POWER');L(a.outputs[0],p.inputs[0]);p.inputs[1].default_value=3.2;tc=nd(t,'ShaderNodeTexCoord');n1=nd(t,'ShaderNodeTexNoise');n1.inputs['Scale'].default_value=1.7;n1.inputs['Detail'].default_value=8;L(tc.outputs['Object'],n1.inputs['Vector']);r=nd(t,'ShaderNodeMapRange');r.inputs[1].default_value=.36;r.inputs[2].default_value=.80;L(n1.outputs[0],r.inputs[0]);k=nd(t,'ShaderNodeMath',operation='MULTIPLY');L(p.outputs[0],k.inputs[0]);L(r.outputs[0],k.inputs[1]);oi=nd(t,'ShaderNodeObjectInfo');k2=nd(t,'ShaderNodeMath',operation='MULTIPLY');L(k.outputs[0],k2.inputs[0]);L(oi.outputs['Alpha'],k2.inputs[1]);x=nd(t,'ShaderNodeMixShader');L(k2.outputs[0],x.inputs[0]);L(nd(t,'ShaderNodeBsdfTransparent').outputs[0],x.inputs[1]);L(d.outputs[0],x.inputs[2]);L(x.outputs[0],o.inputs[0]);base=sphere(1,m,(0,0,-9000),32,'puff');O=[link(base.copy()) for _ in range(n)]
    for o_ in O:o_.visible_shadow=False
    def up(P):
        for i,o_ in enumerate(O):
            if i<len(P) and 0<=P[i][1]<=1:q,u,s=P[i];o_.hide_render=False;o_.location=q;o_.scale=(s*(.3+u),)*2+(s*(.25+.7*u),);o_.rotation_euler=(0,0,i*2.1+u);alpha(o_,thick*2*(1-u)**1.3*min(1,u*8))
            else:o_.hide_render=True
    return up
# ---------- things that aim
class Gun:
    "the great cannon with a working turret: aim(point) swings and tilts it, tips() gives every barrel mouth in the world"
    P={}
    @classmethod
    def parts(c,i,h,fix=None):
        e=glb(i,h);bpy.context.view_layer.update();O=[realize(o) for o in kids(e)];rm(e);G=[[],[],[]]
        for o in O:z=points([o])[:,2].min()/h;G[2 if z>.63 else 1 if z>.42 else 0].append(o)
        c.P=[park(join(g,'gun%d'%k) if len(g)>1 else g[0]) for k,g in enumerate(G)];c.h=h
        if fix:[fix(m) for m in {m for p in c.P for m in p.data.materials if m}]
        v=np.zeros(len(c.P[2].data.vertices)*3);c.P[2].data.vertices.foreach_get('co',v);v=v.reshape(-1,3)+np.array(c.P[2].matrix_world.translation if 0 else (0,0,0));c.piv=V((0,.12*h,.77*h));f=v[v[:,1]<v[:,1].min()+.035*h];c.tip=[]
        for sx in(-1,1):
            a=f[f[:,0]*sx>0];zm=(a[:,2].min()+a[:,2].max())/2
            for q in(a[a[:,2]>zm],a[a[:,2]<=zm]):c.tip.append(V(((q[:,0].min()+q[:,0].max())/2,v[:,1].min(),(q[:,2].min()+q[:,2].max())/2)))
    def __init__(s,loc=(0,0,0),k=1,rot=0):
        s.o=[inst(p) for p in s.P];s.k=k;s.rot=rot;s.loc=V(loc);s.y=s.p=0;s.set(0,0)
    def set(s,yaw,pitch):
        s.y,s.p=yaw,pitch;B=Matrix.Translation(s.loc)@Matrix.Rotation(s.rot,4,'Z')@Matrix.Scale(s.k,4);Y=B@Matrix.Rotation(yaw,4,'Z');s.M=Y@Matrix.Translation(s.piv)@Matrix.Rotation(-pitch,4,'X')@Matrix.Translation(-s.piv)
        for o,m in zip(s.o,(B,Y,s.M)):o.matrix_world=m
    def angles(s,at):
        d=Matrix.Rotation(-s.rot,3,'Z')@(V(at)-(s.loc+s.piv.z*s.k*V((0,0,1))));return math.atan2(d.x,-d.y),math.atan2(d.z,math.hypot(d.x,d.y))
    def aim(s,at,u=1,frm=(0,0)):
        y,p=s.angles(at);s.set(frm[0]+(y-frm[0])*u,frm[1]+(p-frm[1])*u)
    def tips(s):return [s.M@q for q in s.tip]
def volley(R,tips,at,r,k):
    "every barrel onto one point: R holds one ray per barrel"
    for b,a in zip(R,tips):b(a,at,r,k)
def face(o,at,roll=0):
    "turn a ship so its nose points at a place"
    d=(V(at)-V(o.location)).normalized();o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('-Y','Z')@Matrix.Rotation(roll,3,'Y').to_quaternion()
