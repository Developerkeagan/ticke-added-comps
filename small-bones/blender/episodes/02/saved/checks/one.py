import sys,os;sys.path.insert(0,'/home/user/ticke-added-comps/small-bones/blender/kit')
import film,bpy
P=film.load_ep('/home/user/ticke-added-comps/small-bones/blender/episodes/02/shots.py');out=sys.argv[1]
for n in sys.argv[2:]:
    a,T,S=[p for p in P if p[2]['name']==n][0];film.reset('#000',0);[bpy.data.objects.remove(o,do_unlink=True) for o in list(bpy.data.objects)];up=S['f'](T);film.setup(4,S['exp'],800,450,1)
    for u in(.1,.9):up(u*T,T);bpy.context.scene.render.filepath=f'{out}/{n}_{u}.jpg';bpy.ops.render.render(write_still=True)
