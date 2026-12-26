import sys;sys.path.insert(0,'/home/user/ticke-added-comps/small-bones/blender/kit')
from act import *
import film
reset('#000',0);s=bpy.context.scene;box(60,60,.1,'#4a4f58',(0,0,-.05),bev=0);sun((-.4,.7,-1),3);sun((.3,-.7,-1),2);w=s.world.node_tree.nodes['Background'];w.inputs[0].default_value=(.45,.5,.55,1);w.inputs[1].default_value=.8
film.setup(4,0,420,420,1);cam((0,-2,.9),(0,0,.9),40,(0,0,1),16);o=s.camera
N=['tunde','general','worker'];H=[who(n) for n in N];i=0
for h in H:h.rig.location=(50,0,0)
def snap(p,q):
    global i;o.location=p;look(o,q);s.render.filepath=f'{sys.argv[1]}/bk{i}.jpg';bpy.ops.render.render(write_still=True);i+=1
for n,h in zip(N,H):
    if n=='tunde':
        drive(h,load('41_10'),5.2);bpy.context.view_layer.update();h.PM={};c=V(h.rig.location)+h.rig.rotation_euler.to_matrix()@h._pm('head').translation if 0 else V(h.rig.location)+h._pm('head').translation
        snap(c+V((0,.9,.1)),c+V((0,0,.05)));snap(c+V((0,-.9,.1)),c+V((0,0,.05)));
        continue
    for t in(1.0,2.2):
        drive(h,load('18_08'),t);h.PM={};c=V(h.rig.location)+h._pm('pelvis').translation;snap(c+V((1.0,-1.1,.15)),c+V((0,0,.08)));snap(c+V((-.7,1.2,.15)),c+V((0,0,.08)))
    h.rig.location=(50,0,0)
