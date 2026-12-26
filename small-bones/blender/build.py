"""build.py <name> - builds one figure or prop once and saves it as lib/<name>.blend so scenes load it instantly."""
import sys,os,time;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+"/kit")
import races,sb,bpy
try:import ships
except ImportError:ships=None
try:import worlds3 as worlds
except ImportError:worlds=None
V={'watcher':lambda:races.oorin('tablet'),'watcher2':lambda:races.oorin('stand',skin='#5f7a94',robe='#4a2350',mantle='#241230',lining='#1f6a78',lens=False),'odrun':lambda:races.oorin('stand',skin='#77728f',robe='#4a2f1c',mantle='#2c1a10',lining='#a8481c'),
 'skarn':races.skarn,'skarn2':lambda:races.skarn(plate='#4a1c18',cloak='#1c1c26',trim='#b8b2a4',skin='#4a2c18',cape=False),'skarnlord':lambda:races.skarn(weapon=False,plate='#1c1a22',cloak='#7a0f12',trim='#e0a83a')}
for m in(races,ships,worlds):
    for n in getattr(m,'BUILD',()) if m else():V[n]=getattr(m,n)
races.BUILD=('bruul','orn','teth','hask','tessim','vael')
for n in races.BUILD:V[n]=getattr(races,n)
os.makedirs(H+"/lib",exist_ok=True)
for n in sys.argv[1:]:
    t=time.time();sb.reset();P=V[n]();
    if isinstance(P,(list,tuple)):e=sb.put(P,name=n)
    else:e=P;e.name=n
    sb.apply([o for o in bpy.data.objects if o.type=='MESH'])
    for o in list(bpy.data.objects):
        if o.parent is None and o is not e:bpy.data.objects.remove(o)
    f=H+"/lib/"+n+".blend";objs=[e]+list(e.children_recursive);bpy.data.libraries.write(f,set(objs),compress=True);print("BUILT",n,"faces",sum(len(o.data.polygons) for o in objs if o.type=='MESH'),"sec",round(time.time()-t),"KB",os.path.getsize(f)//1024,flush=True)
