"""cloth_test.py <outdir> [frames] [scale] [spp] - the watcher turns in a draught; every garment is simulated live."""
import sys,os,time;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+"/kit");sys.path.insert(0,H)
import sb,races,scenes;from sb import *
out,N,q,spp=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]);os.makedirs(out,exist_ok=True);t0=time.time()
scenes.observatory();s=bpy.context.scene;s.render.fps=24
sb.LIVE=[];P=races.oorin('stand',lens=False);live=sb.LIVE;sb.LIVE=None;mv=put(P,name='mv');PRE=16
s.frame_start=1;s.frame_end=N+PRE
key=[(1,(0,0,0),0),(PRE,(0,0,0),0),(PRE+N*.42,(.10,-.30,0),-.95),(PRE+N*.55,(.12,-.36,0),-1.0),(PRE+N*.92,(-.05,-.1,0),.55)]
for f,l,a in key:mv.location=l;mv.rotation_euler=(0,0,a);mv.keyframe_insert('location',frame=f);mv.keyframe_insert('rotation_euler',frame=f)
seen={c for l in live for c in l[3]}
for c in seen:c.modifiers.new('col','COLLISION');c.collision.thickness_outer=.014;c.collision.cloth_friction=6
for o,st,be,col,th,ma,di in live:
    m=o.modifiers.new('cloth','CLOTH');k=m.settings;k.quality=7;k.mass=ma;k.tension_stiffness=k.compression_stiffness=st;k.shear_stiffness=st*.6;k.bending_stiffness=be;k.vertex_group_mass='pin';k.air_damping=1.2;m.collision_settings.distance_min=di;m.collision_settings.collision_quality=3;m.point_cache.frame_start=1;m.point_cache.frame_end=N+PRE;z=o.modifiers.new('sol','SOLIDIFY');z.thickness=th or .008;z.offset=1 if th else 0
bpy.ops.object.effector_add(type='WIND');w=bpy.context.object;w.rotation_euler=V((0,0,1)).rotation_difference(V((.8,.5,.05)).normalized()).to_euler();w.field.noise=3
for f,v in((1,0),(PRE,40),(PRE+N*.3,150),(PRE+N*.6,60),(PRE+N*.8,190),(PRE+N,120)):w.field.strength=v;w.field.keyframe_insert('strength',frame=int(f))
EYE_=scenes.EYE;d=(-.55,-.75,.35);scenes.planet((3.2,16,3.6),5.2,(15,12,12),d);sun(-V(d),4,'#fff0dc');stars(1500,2400,smin=.6,smax=2.4)
area((-3.6,-3.4,3.8),(0,0,1.4),1.6,380,'#ffd9ae');area((3.2,2.2,3.4),(0,.1,1.4),1.8,460,'#5a9cff');area((-3.2,2.6,3.4),(0,.1,1.6),1.2,280,'#8ac0ff');cam((.5,-5.0,1.45),(.35,0,1.18),36,(0,-.2,1.6),4)
print("setup",round(time.time()-t0),"live",len(live),flush=True);T=[]
for f in range(1,N+PRE+1):
    t=time.time();s.frame_set(f);a=time.time()-t
    if f>PRE:render(f"{out}/{f-PRE:04d}.png",int(1920*q),int(1080*q),spp,exposure=.1);T.append((a,time.time()-t-a))
    if f%12==0:print("frame",f,"sim",round(a,1),"total",round(time.time()-t,1),flush=True)
print("AVG sim",round(np.mean([x[0] for x in T]),2),"render",round(np.mean([x[1] for x in T]),2))
