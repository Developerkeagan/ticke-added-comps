"""worlds3.py - Earth (the same land map as Episode 1), the machine and its hangar."""
from sb import *
import base64,re
def n3(X,oct_=1):return np.array([noise.noise(V(x))*.5+.5 for x in X])
def _land():
    s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../video/kit/earthmap.js')).read();b=np.unpackbits(np.frombuffer(base64.b64decode(re.search(r'EARTHMASK="([^"]+)"',s).group(1)),np.uint8)).reshape(256,512)
    return lambda lo,la:b[np.clip(np.floor((90-la)/180*256).astype(int),0,255),np.floor((lo+180)/360*512).astype(int)%512]
def _field():
    "the same map, softened so the coast can be cut as a clean line"
    from scipy.ndimage import gaussian_filter,map_coordinates
    s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../video/kit/earthmap.js')).read();b=np.unpackbits(np.frombuffer(base64.b64decode(re.search(r'EARTHMASK="([^"]+)"',s).group(1)),np.uint8)).reshape(256,512).astype(float);b=np.pad(gaussian_filter(b,.75,mode=('nearest','wrap')),((1,1),(4,4)),mode='wrap');b[0]=b[1];b[-1]=b[-2]
    return lambda lo,la:map_coordinates(b,[(90-la)/180*256-.5+1,((lo+180)%360)/360*512-.5+4],order=1,mode='nearest')
def split(X,F,v,sph=True):
    """cut triangles along v=0. returns points, inside polygons, outside polygons, source face of each, cut segments"""
    P=[V(x) for x in X];cut={};ins=[];out=[];si=[];so=[];segs=[]
    def mid(a,b):
        k=(min(a,b),max(a,b))
        if k not in cut:t=v[k[0]]/(v[k[0]]-v[k[1]]);t=min(.93,max(.07,t));q=P[k[0]].lerp(P[k[1]],t);P.append(q.normalized() if sph else q);cut[k]=len(P)-1
        return cut[k]
    for fi,f in enumerate(F):
        w=[v[i]>0 for i in f]
        if all(w):ins.append(tuple(f));si.append(fi)
        elif not any(w):out.append(tuple(f));so.append(fi)
        else:
            a=[];b=[];m=[]
            for i in range(3):
                p,q=f[i],f[(i+1)%3];(a if v[p]>0 else b).append(p)
                if(v[p]>0)!=(v[q]>0):c=mid(p,q);a.append(c);b.append(c);m.append((c,v[p]>0))
            ins.append(tuple(a));si.append(fi);out.append(tuple(b));so.append(fi);u=[c for c,d in m if d][0];w_=[c for c,d in m if not d][0];segs.append((u,w_,fi))
    return np.array([p[:] for p in P]),ins,out,si,so,segs
def ll(X):u=X/np.linalg.norm(X,axis=1,keepdims=True);return np.degrees(np.arctan2(u[:,1],u[:,0])),np.degrees(np.arcsin(np.clip(u[:,2],-1,1)))
def earth(night=True):
    """Radius 1, north is +Z, longitude 0 faces +X."""
    L=_land();P=[];bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=7,radius=1);bm.verts.ensure_lookup_table();X=np.array([v.co[:] for v in bm.verts]);F=np.array([[v.index for v in f.verts] for f in bm.faces]);bm.free();lx,lt=ll(X);v=_field()(lx,lt)-.5;v[np.abs(v)<1e-4]=1e-4;X,ins,out_,si,so,segs=split(X,F,v);F=ins+out_;src=np.array(si+so);nl=len(ins);c=np.array([X[list(f)].mean(0) for f in F]);lo,la=ll(c);land=np.arange(len(F))<nl
    n=n3(c*6+5);m=n3(c*14+30);al=np.abs(la)+n*8-4;co=np.zeros((len(F),3));H=lambda q:np.array(hx(q));rg=np.clip((n3(X*5+9)-.52)*5,0,1)*np.clip(n3(X*15+2)*1.4,0,1)
    mts=[(-110,45,7,18),(-120,50,6,12),(-72,-20,5,30),(86,31,15,5),(98,33,10,6),(10,46,6,2.5),(60,58,2.5,10),(37,5,6,12),(47,33,8,4),(147,-33,3,9),(8,62,4,6),(-5,32,6,2.5)];lx,lt=ll(X);ex=np.zeros(len(X))
    for a,b,p,q in mts:ex=np.maximum(ex,np.exp(-(((lx-a+180)%360-180)/p)**2-((lt-b)/q)**2))
    el=.006+.010*rg+.026*ex*(.45+1.0*n3(X*21+7));fe=np.array([ex[list(f)].mean() for f in F])
    for i in range(len(F)):
        a,o,q=la[i],lo[i],n[i]
        if land[i]:
            if a<-62 or al[i]>74 or(-56<o<-20 and a>60):k='#e9f1f8'
            elif fe[i]>.62 and m[i]>.47:k='#e3e9ee' if a>25 or fe[i]>.86 else '#7c6a56'
            elif fe[i]>.35:k='#7d6c4c' if m[i]>.5 else '#5f6b3c'
            elif(13<a<33 and -18<o<62)or(-31<a<-18 and 116<o<145)or(36<a<46 and 58<o<108)or(24<a<38 and -118<o<-103)or(-28<a<-16 and 13<o<24):k='#cfa053' if q>.5 else '#b98740'
            elif al[i]>56:k='#46614a' if q>.5 else '#66775a'
            elif al[i]<14:k='#175c27' if q>.45 else '#237a30'
            else:k='#77773a' if q>.60 else '#3f8038' if q>.42 else '#2f6a2c'
        else:k='#cfe2ec' if al[i]>79 else '#0a3a73' if q>.55 else '#08305f' if q>.4 else '#06264d'
        co[i]=H(k)
    # shallow water next to the coasts
    cv=np.zeros(len(X));cv[len(v):]=1
    for f in out_:
        if any(cv[i]==1 for i in f):
            for i in f:cv[i]=max(cv[i],.5)
    sh=np.array([(not land[i]) and al[i]<76 and max(cv[list(f)])>0 for i,f in enumerate(F)]);dp=np.array([cv[list(f)].mean() for f in F]);co[sh]=co[sh]*(1-dp[sh,None]*.8)+H('#1f9fc0')*dp[sh,None]*.8
    P.append(obj('ocean',X,out_,mat('ocean',None,rough=.25,coat=.5,ior=1.33),co[nl:],.10));K=len(X);cs=[tuple(q) for q in co[:nl]];inv={f:i for i,f in enumerate(si)};me=list(ins)
    for a,b,fi in segs:me.append((a,K+a,K+b,b));cs.append(tuple(co[inv[fi]]*.6))
    P.append(obj('land',np.concatenate([X*(1+el)[:,None],X*.998]),me,mat('land',None,rough=.8),cs,.09))
    # clouds: chunky, lifted, with real thickness and shadows
    bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=6,radius=1);bm.verts.ensure_lookup_table();X=np.array([v.co[:] for v in bm.verts]);F=np.array([[v.index for v in f.verts] for f in bm.faces]);bm.free();sw=1.1*(n3(X*1.6+40)-.5);w=np.column_stack([X[:,0]*np.cos(sw)+X[:,1]*np.sin(sw),X[:,1]*np.cos(sw)-X[:,0]*np.sin(sw),X[:,2]+.25*(n3(X*3+70)-.5)]);d=.50*n3(w*np.array([3.8,3.8,7.5])+20)+.32*n3(w*np.array([8,8,13])+3)+.18*n3(w*19+8);v=d-np.quantile(d,.775);v[np.abs(v)<1e-4]=1e-4;X,ins,_,_,_,segs=split(X,F,v);h=np.concatenate([np.clip(v*.16,0,.016),np.zeros(len(X)-len(v))])+.0035;K=len(X)
    me=list(ins)+[tuple(q+K for q in f[::-1]) for f in ins]+[(a,a+K,b+K,b) for a,b,_ in segs];P.append(obj('clouds',np.concatenate([X*(1.024+h)[:,None],X*1.024]),me,mat('cloud','#ffffff',rough=.95)))
    if night:
        g=random.Random(5);vs=[];fs=[]
        # Real population belts, weighted by hand, plus a thin scatter everywhere on land
        hot=[(-80,38,9,7,5),(-118,35,4,5,1),(-99,20,5,3,1.4),(-47,-22,6,5,1.6),(-58,-34,3,2,.5),(6,49,12,6,6),(35,55,12,5,1.5),(31,29,2,3,1),(7,7,8,4,2),(37,0,5,5,.8),(28,-27,4,3,.7),(78,21,8,8,5.5),(90,24,3,2,1.2),(114,32,8,7,6),(138,36,3,3,1.8),(127,37,2,2,1),(107,-7,5,2,1.4),(101,14,4,4,1.2),(147,-36,4,3,.7),(48,28,5,4,.8),(121,14,2,4,.8)]
        W=[q[4] for q in hot];N=0
        while N<5200:
            if g.random()<.86:q=g.choices(hot,W)[0];lo,la=g.gauss(q[0],q[2]),g.gauss(q[1],q[3])
            else:lo,la=g.uniform(-180,180),math.degrees(math.asin(g.uniform(-.7,.86)))
            if abs(la)>66 or not L(np.array([lo]),np.array([la]))[0]:continue
            a,b=math.radians(lo),math.radians(la);p=V((C(b)*C(a),C(b)*S(a),S(b)));x=p.orthogonal().normalized();y=p.cross(x);r=.0011+.0024*g.random()**4;k=len(vs);p=p*1.0215;vs+=[p+x*r,p+y*r,p-x*r,p-y*r];fs.append((k,k+1,k+2,k+3));N+=1
        m=bpy.data.materials.new('city')
        try:m.use_nodes=True
        except Exception:pass
        t=m.node_tree;b=[n_ for n_ in t.nodes if n_.type=='BSDF_PRINCIPLED'][0];ou=[n_ for n_ in t.nodes if n_.type=='OUTPUT_MATERIAL'][0];t.nodes.remove(b);e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*hx('#ffa53a'),1);N_=t.nodes.new;g_=N_('ShaderNodeNewGeometry');pc=N_('ShaderNodeObjectInfo');sb_=N_('ShaderNodeVectorMath');sb_.operation='SUBTRACT';tn=N_('ShaderNodeVectorMath');tn.operation='NORMALIZE';cn=N_('ShaderNodeCombineXYZ');cn.name='sun';cn.inputs[0].default_value=1;sd=N_('ShaderNodeVectorMath');sd.operation='DOT_PRODUCT';dr=N_('ShaderNodeMapRange');dr.inputs[1].default_value=.05;dr.inputs[2].default_value=-.16;dr.inputs[4].default_value=1;t.links.new(g_.outputs['Position'],sb_.inputs[0]);t.links.new(pc.outputs['Location'],sb_.inputs[1]);t.links.new(sb_.outputs[0],tn.inputs[0]);t.links.new(tn.outputs[0],sd.inputs[0]);t.links.new(cn.outputs[0],sd.inputs[1]);t.links.new(sd.outputs['Value'],dr.inputs[0]);mx=N_('ShaderNodeMixShader');tr=N_('ShaderNodeBsdfTransparent');e.inputs[1].default_value=6;t.links.new(dr.outputs[0],mx.inputs[0]);t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(e.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],ou.inputs[0]);P.append(obj('city',vs,fs,m))
    # air: a thin blue shell, brightest at the rim
    for R_,pw,st,col in((1.045,2.6,1.0,'#3f95ff'),(1.10,4.2,.45,'#2a78ff')):
        a=ico(R_,6,col,None,smooth=True);m=bpy.data.materials.new('air')
        try:m.use_nodes=True
        except Exception:pass
        t=m.node_tree;b=[n_ for n_ in t.nodes if n_.type=='BSDF_PRINCIPLED'][0];ou=[n_ for n_ in t.nodes if n_.type=='OUTPUT_MATERIAL'][0];t.nodes.remove(b);N_=t.nodes.new;g_=N_('ShaderNodeNewGeometry');tc=N_('ShaderNodeVectorMath');tc.operation='DOT_PRODUCT';ab=N_('ShaderNodeMath');ab.operation='ABSOLUTE';t.links.new(g_.outputs['Incoming'],tc.inputs[0]);t.links.new(g_.outputs['Normal'],tc.inputs[1]);t.links.new(tc.outputs['Value'],ab.inputs[0])
        mr=N_('ShaderNodeMapRange');edge=math.sqrt(1-(1/R_)**2);mr.inputs[1].default_value=0;mr.inputs[2].default_value=edge;t.links.new(ab.outputs[0],mr.inputs[0]);po=N_('ShaderNodeMath');po.operation='POWER';po.inputs[1].default_value=pw*.7;t.links.new(mr.outputs[0],po.inputs[0])
        ins=N_('ShaderNodeMapRange');ins.inputs[1].default_value=edge;ins.inputs[2].default_value=min(.98,edge+.36);ins.inputs[3].default_value=1;ins.inputs[4].default_value=0;t.links.new(ab.outputs[0],ins.inputs[0]);mu=N_('ShaderNodeMath');mu.operation='MULTIPLY';t.links.new(po.outputs[0],mu.inputs[0]);t.links.new(ins.outputs[0],mu.inputs[1])
        sd=N_('ShaderNodeVectorMath');sd.operation='DOT_PRODUCT';cn=N_('ShaderNodeCombineXYZ');cn.name='sun';cn.inputs[0].default_value=1;tn=N_('ShaderNodeVectorMath');tn.operation='NORMALIZE';pc=N_('ShaderNodeObjectInfo');sb_=N_('ShaderNodeVectorMath');sb_.operation='SUBTRACT';t.links.new(g_.outputs['Position'],sb_.inputs[0]);t.links.new(pc.outputs['Location'],sb_.inputs[1]);t.links.new(sb_.outputs[0],tn.inputs[0]);t.links.new(tn.outputs[0],sd.inputs[0]);t.links.new(cn.outputs[0],sd.inputs[1]);dr=N_('ShaderNodeMapRange');dr.inputs[1].default_value=-.25;dr.inputs[2].default_value=.45;t.links.new(sd.outputs['Value'],dr.inputs[0]);m2=N_('ShaderNodeMath');m2.operation='MULTIPLY';t.links.new(mu.outputs[0],m2.inputs[0]);t.links.new(dr.outputs[0],m2.inputs[1])
        e=N_('ShaderNodeEmission');e.inputs[0].default_value=(*hx(col),1);m3=N_('ShaderNodeMath');m3.operation='MULTIPLY';m3.inputs[1].default_value=st;t.links.new(m2.outputs[0],m3.inputs[0]);t.links.new(m3.outputs[0],e.inputs[1]);tr=N_('ShaderNodeBsdfTransparent');ad=N_('ShaderNodeAddShader');t.links.new(e.outputs[0],ad.inputs[0]);t.links.new(tr.outputs[0],ad.inputs[1]);bf=N_('ShaderNodeMixShader');t.links.new(g_.outputs['Backfacing'],bf.inputs[0]);t.links.new(ad.outputs[0],bf.inputs[1]);t.links.new(tr.outputs[0],bf.inputs[2]);t.links.new(bf.outputs[0],ou.inputs[0]);a.data.materials.clear();a.data.materials.append(m);a.visible_shadow=False;P.append(a)
    return P
def sunat(d):
    "tell the air where the sun is (direction from the planet to the sun)"
    d=V(d).normalized()
    for m in bpy.data.materials:
        if m.name.startswith(('air','city')):n=m.node_tree.nodes['sun'];n.inputs[0].default_value,n.inputs[1].default_value,n.inputs[2].default_value=d
WHT='#c9d0da';GRY='#5f6876';BLK='#23282f';ORG='#d8661c'
def machine(on=.35):
    """The machine. Local Z is the barrel; put() tilts it. Same numbers as Episode 1: 88 long, sphere in rings behind, claws in front."""
    W=mat('panel',None,rough=.38,metal=.25,coat=.25,vary=.05,wear=.15);K=mat('steel2',None,rough=.35,metal=.9,vary=.08);O=mat('safety',None,rough=.4,coat=.3);BL=glow('#6fd0ff',3+8*on);P=[];oc=lambda z,r,n=16:circ(z,r,n,a0=PI/n)
    P.append(loft([oc(-14,2.4),oc(-10,3.6),oc(4,3.6),oc(60,2.7),oc(64,2.7)],lambda i,j:BLK if j%2 else '#343b46',K))
    for i in range(9):
        z=-6+i*7.6;r=5.4-i*.2;P.append(loft([oc(z-1.0,r-1.1),oc(z-.6,r),oc(z+.6,r),oc(z+1.0,r-1.1)],lambda a,j:ORG if a==1 and j%4==0 else WHT if a==1 else GRY,W,cap=False,bev=.06));P.append(_tor(z+3.8,4.35-i*.16,.20,BL))
        for j in range(8):a=j*PI/4+PI/8;c=V((S(a),C(a),0));P.append(beam(c*(r+.1)+V((0,0,z-1.4)),c*(r+.1)+V((0,0,z+1.4)),1.0,1.2,BLK,K,.06,up=c));P.append(cyl(c*(r+.75)+V((0,0,z-1.1)),c*(r+.75)+V((0,0,z+1.1)),.32,None,8,WHT if j%2 else ORG,W,bev=.05))
        for j in range(16):a=j*PI/8;c=V((S(a)*3.75,C(a)*3.75,0));P.append(tube([c+V((0,0,z+1)),c*1.10+V((0,0,z+3.6)),c+V((0,0,z+6.6))],.11,5,[ORG,BLK,'#3f6b8a',BLK][j%4],mat('hose',None,rough=.6)))
    # floating armour, unfinished toward the front
    g=random.Random(3)
    for i in range(8):
        for j in range(6):
            if i>4 and g.random()>.5 or(i==7 and j%2):continue
            a=j/6*2*PI+PI/6;z=-2+i*7.6;r=6.1-i*.2;c=V((S(a),C(a),0));t=V((C(a),-S(a),0));w=1.95-.05*i
            P.append(hull([c*(r+h)+t*(x*w*q)+V((0,0,z+y*2.75*q)) for x in(-1,1) for y in(-1,1) for h,q in((0,1),(.42,.90))]+[c*(r+.42)+t*(x*w*.55)+V((0,0,z+y*2.75)) for x in(-1,1) for y in(-1,1)],WHT if(i+j)%3 else '#8f9aa8',W,.07));P.append(hull([c*(r+h)+t*(x*.62*q)+V((0,0,z+y*1.8*q)) for x in(-1,1) for y in(-1,1) for h,q in((.40,1),(.72,.8))],ORG if(i*j)%4==0 else '#e6ebf0',O,.05))
            for x in(-1,1):P.append(cyl(c*(r-1.2)+t*x*1.2+V((0,0,z)),c*(r+.1)+t*x*1.2+V((0,0,z)),.16,None,7,'#aab2bc',K));P.append(cyl(c*(r+.36)+t*x*1.25+V((0,0,z+2.0)),c*(r+.52)+t*x*1.25+V((0,0,z+2.0)),.17,None,6,BLK,K))
    for s in(1,-1):
        P.append(beam((s*2.2,7,-10),(s*1.7,5.6,56),.9,1.1,'#343b46',K,.05));P.append(beam((s*2.2,7.8,-8),(s*1.7,6.4,50),.35,.3,ORG,O,.03))
        for k in range(14):P.append(beam((2.1,6.95-.10*k,-8+4.6*k),(-2.1,6.95-.10*k,-5.6+4.6*k),.28,.28,GRY,K,.02))
    # crown of claws, each with two joints
    for i in range(8):
        a=i/8*2*PI;c=V((S(a),C(a),0));q=lambda r,z:c*r+V((0,0,z));P.append(beam(q(4.3,57.5),q(6.0,64.5),1.5,1.7,WHT,W,.10,up=c,tip=.9));P.append(ico(1.02,2,BLK,K,q(6.0,64.8)));P.append(cyl(q(6.0,64.8)-V((c.y,-c.x,0))*1.05,q(6.0,64.8)+V((c.y,-c.x,0))*1.05,.55,None,10,ORG,O,bev=.05));P.append(beam(q(6.0,65),q(4.9,72.5),1.15,1.35,GRY if i%2 else WHT,W,.08,up=c,tip=.8));P.append(tube([q(4.9,72.4),q(4.2,75),q(2.7,77.4)],.70,6,ORG,O,taper=lambda t:1-.93*t));P.append(tube([q(5.3,58.5),q(7.0,62.5),q(5.9,68)],.16,6,'#c4ccd6',K))
    P.append(loft([oc(62.4,4.3),oc(63.1,5.6),oc(65.3,5.6),oc(66,4.5)],lambda a,j:GRY if j%3 else WHT,W,cap=False,bev=.06));P[-1].modifiers.new('s','SOLIDIFY').thickness=.4
    for k in range(5):P.append(_tor(64.2+.9*k,3.5-.28*k,.12,BL))
    P.append(ico(1.55+1.2*on,3,'#dff6ff',glow('#a8e6ff',9+30*on),(0,0,67.5),smooth=True));P.append(cyl((0,0,63.8),(0,0,64.2),3.2,None,20,'#a8e6ff',BL))
    # the sphere in its gimbal
    ball=ico(7.6,2,WHT,W,(0,0,-20));o=[]
    for p in ball.data.polygons:o.append('#a7b1bd' if noise.noise(p.center*.7)>.1 else WHT)
    paint(ball,o,.05);bm=bmesh.new();bm.from_mesh(ball.data);r=bmesh.ops.inset_individual(bm,faces=bm.faces[:],thickness=.22,depth=.22);
    for f in r['faces']:
        for l in f.loops:l[bm.loops.layers.float_color['Col']]=(.02,.10,.16,1)
    bm.to_mesh(ball.data);bm.free();P.append(ball);P.append(ico(7.55,3,'#6fd0ff',glow('#58c4ff',1.2+3*on),(0,0,-20)))
    P.append(loft([oc(-9,3.6),oc(-12,6.4),oc(-14.2,6.4),oc(-14.6,5)],lambda i,j:ORG if i==1 and j%4==0 else GRY,W,cap=False,bev=.05))
    for i in range(3):
        R_=10.4+i*1.6;n=36;rg=[[(( R_+x)*C(a),(R_+x)*S(a),y) for x,y in((-.55,-.65),(.35,-.8),(.55,-.5),(.55,.5),(.35,.8),(-.55,.65))] for a in np.linspace(0,2*PI,n+1)];t=loft(rg,lambda k,j,i=i:ORG if k%6==0 else GRY if i%2 else WHT,W,cap=False,bev=.05);gg=_tor(0,R_-.58,.10,BL);o=[t,gg]
        for k in range(12):a=k*PI/6;o.append(box(1.3,.9,1.9,BLK,loc=(R_*C(a),R_*S(a),0),rot=(0,0,a),m=K,bev=.06))
        e=put(o,(0,0,-20),((.0,0,0),(1.15,.35,0),(.35,1.25,.4))[i]);P.append(e)
    return P
def _tor(z,R_,r,m,n=40,k=6):return loft([[((R_+r*C(2*PI*j/k))*C(a),(R_+r*C(2*PI*j/k))*S(a),z+r*S(2*PI*j/k)) for j in range(k)] for a in np.linspace(0,2*PI,n+1)],'#6fd0ff',m,cap=False)
def scaffold(w,d,h,step=3.2,seed=1):
    M=mat('yellow',None,rough=.45,metal=.3);P=[];nx,ny,nz=[max(1,int(round(q/step))) for q in(w,d,h)];vs=[];fs=[];co=[]
    def pole(a,b,r=.10,c='#d99a1a'):
        a,b=V(a),V(b);q=(b-a).normalized();x=q.orthogonal().normalized();y=q.cross(x);k=len(vs)
        for p in(a,b):vs.extend([p+x*r,p+y*r,p-x*r,p-y*r])
        for j in range(4):fs.append((k+j,k+(j+1)%4,k+4+(j+1)%4,k+4+j));co.append(c)
    X=lambda i:(i/nx-.5)*w;Y=lambda i:(i/ny-.5)*d;Z=lambda i:i/nz*h
    for i in range(nx+1):
        for j in range(ny+1):pole((X(i),Y(j),0),(X(i),Y(j),h+1.1),.12)
    for k in range(1,nz+1):
        for i in range(nx+1):pole((X(i),Y(0),Z(k)),(X(i),Y(ny),Z(k)))
        for j in range(ny+1):
            pole((X(0),Y(j),Z(k)),(X(nx),Y(j),Z(k)))
            if j in(0,ny):pole((X(0),Y(j),Z(k)+1.0),(X(nx),Y(j),Z(k)+1.0),.07)
        P.append(box(w,d,.12,'#6a5338',loc=(0,0,Z(k)+.12),m=mat('plank',None,rough=.8),bev=0))
        for i in range(nx):
            if(i+k)%2:pole((X(i),Y(0),Z(k-1)),(X(i+1),Y(0),Z(k)),.07)
    P.append(obj('sc',vs,fs,M,co,.06));return P
def worker(i=0,pose=None):
    g=random.Random(i);sk=g.choice(['#8a5a40','#c98d68','#5a3522','#d9a98a']);v=['#e0601a','#e0601a','#b8c420'][i%3];hat=['#f2b01e','#e8e4da','#3f7fb8'][i%3];b=Clay(.03);a=g.uniform(-.5,.5)
    b.cap((0,0,1.0),(0,0,1.36),.145,.165,v).ell((0,0,1.42),(.20,.11,.08),v).cap((0,0,1.45),(0,-.01,1.60),.055,.05,sk).ell((0,-.02,1.68),(.082,.098,.115),sk).ell((0,-.01,1.755),(.108,.128,.065),hat,k=.012).ell((0,-.10,1.735),(.075,.05,.014),hat,k=.01)
    for s in(1,-1):
        t=.13*s*(1 if i%2 else .3);b.chain([(s*.085,0,.95),(s*.095,-t*.6,.52),(s*.095,-t*.2+.0,.09)],[.085,.062,.05],'#243047').cap((s*.095,-t*.2,.05),(s*.10,-t*.2-.14,.045),.05,.045,'#5a4028')
        up=.75 if(pose=='point' and s>0) else a*.3 if s>0 else -.1;b.chain([(s*.20,0,1.40),(s*.27,.0-.10*(up>.5),1.14+.25*(up>.5)),(s*.24,-.22-.12*(up>.5),1.05+up*.6)],[.055,.045,.034],v if 0 else '#28323f').ell((s*.24,-.25-.12*(up>.5),1.04+up*.6),(.04,.05,.04),'#c9a56a')
    m=mat('worker',None,rough=.7);o=b.mesh(900,90,m,name='worker');c=[];
    me=o.data;a_=me.color_attributes['Col']
    for p in me.polygons:
        z=p.center.z;x=abs(p.center.x)
        if(1.08<z<1.14 or 1.24<z<1.29 )and x<.19:
            for l in p.loop_indices:a_.data[l].color=(.9,.92,.95,1)
    return [o]
BUILD=('earth','machine')
