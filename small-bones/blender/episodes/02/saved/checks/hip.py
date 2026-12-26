import sys;sys.path.insert(0,'/home/user/ticke-added-comps/small-bones/blender/kit')
from act import *
import film
reset('#000',0);s=bpy.context.scene;box(60,60,.1,'#4a4f58',(0,0,-.05),bev=0);sun((-.4,.7,-1),3);w=s.world.node_tree.nodes['Background'];w.inputs[0].default_value=(.45,.5,.55,1);w.inputs[1].default_value=.8
A=who('tunde');c=climb(3);film.setup(4,0,520,520,1);cam((0,-2,.9),(0,0,.9),40,(0,0,1),16);o=s.camera
for i,(clip,t,a) in enumerate(((c,.3,.4),(c,.7,2.4),(load('113_07'),1.0,1.2),(load('113_07'),1.3,3.6))):
    drive(A,clip,t);A.PM={};q=V(A.rig.location)+A._pm('pelvis').translation;o.location=q+V((1.3*C(a),1.3*S(a),.1));look(o,q+V((0,0,-.1)));s.render.filepath=f'{sys.argv[1]}/hip{i}.jpg';bpy.ops.render.render(write_still=True)
