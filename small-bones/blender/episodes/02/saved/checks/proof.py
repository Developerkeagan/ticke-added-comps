import sys,os,time;sys.path.insert(0,'/home/user/ticke-added-comps/small-bones/blender/kit')
import film,bpy
P=film.load_ep('/home/user/ticke-added-comps/small-bones/blender/episodes/02/shots.py');n,out=sys.argv[1:3];a,T,S=[p for p in P if p[2]['name']==n][0];[bpy.data.objects.remove(o,do_unlink=True) for o in list(bpy.data.objects)];up=S['f'](T);s=bpy.context.scene;film.setup(2,0,480,270,1);s.cycles.denoising_prefilter='NONE';os.makedirs(f'{out}/{n}',exist_ok=True)
for i in range(0,int(T*12),2):up(i/12,T);s.render.filepath=f'{out}/{n}/{i:03d}.jpg';bpy.ops.render.render(write_still=True)
print('OK',n)
