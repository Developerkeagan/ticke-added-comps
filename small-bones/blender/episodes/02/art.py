"""draws the pictures that appear inside the film: the cannon drawing on the laptop, the sheet of paper. python art.py"""
import sys,os;D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D+'/../../kit')
from sets import *
from PIL import Image,ImageDraw,ImageFilter
D=os.path.dirname(os.path.abspath(__file__));reset('#000',0);bpy.ops.preferences.addon_enable(module='io_scene_gltf2');p=proto('fe59a306',1);P=points([p]);E=np.zeros(len(p.data.edges)*2,int);p.data.edges.foreach_get('vertices',E);E=E.reshape(-1,2);g=np.random.default_rng(1)
im=Image.new('RGB',(1600,1000),'#0b2a4a');d=ImageDraw.Draw(im)
for i in range(0,1600,40):d.line((i,0,i,1000),fill='#12365a' if i%200 else '#1d4a74')
for i in range(0,1000,40):d.line((0,i,1600,i),fill='#12365a' if i%200 else '#1d4a74')
def view(ax,ay,cx,cy,k,n):
    c=(P.min(0)+P.max(0))/2;Q=[(cx+(q[ax]-c[ax])*k,cy-(q[2]-c[2])*k) if ay==2 else (cx+(q[ax]-c[ax])*k,cy-(q[ay]-c[ay])*k) for q in P]
    for a,b in E[g.permutation(len(E))[:n]]:d.line((*Q[a],*Q[b]),fill='#7fb8e8',width=1)
view(0,2,390,520,590,90000);view(1,2,1010,360,430,60000);view(0,1,1010,790,330,60000)
W='#d8ecff'
def dim(x0,y0,x1,y1):
    d.line((x0,y0,x1,y1),fill=W,width=2);v=abs(x1-x0)<abs(y1-y0)
    for x,y in((x0,y0),(x1,y1)):d.line((x-8,y,x+8,y) if v else (x,y-8,x,y+8),fill=W,width=2)
dim(90,200,90,830);dim(150,860,630,860);dim(800,120,1220,120);dim(800,960,1220,960)
def scrib(x,y,w,n):
    for i in range(n):
        q=x
        while q<x+w*(.6+.4*g.random()):l=g.integers(6,26);d.line((q,y+i*17,q+l,y+i*17),fill='#a8cdf0',width=3);q+=l+7
scrib(1300,110,240,14);scrib(1300,420,240,9);scrib(1300,800,240,7)
cx,cy=1410,665
for r in(92,70,34):d.ellipse((cx-r,cy-r*.42,cx+r,cy+r*.42),outline=W,width=2)
for a in np.linspace(0,2*PI,6,endpoint=False):d.line((cx+92*C(a),cy+39*S(a),cx+34*C(a),cy-60+15*S(a)),fill=W,width=2)
d.line((cx-26,cy-66,cx+30,cy-54),fill='#ffd890',width=6);d.line((540,410,cx-100,cy-20),fill='#ffd890',width=2);d.rectangle((1290,90,1575,970),outline='#5a90c0',width=2);im.save(D+'/art/blueprint.png')
im=Image.new('RGB',(1400,990),'#f0eada');a=np.array(im).astype(float)+g.normal(0,3,(990,1400,1));im=Image.fromarray(np.clip(a,0,255).astype('uint8'));d=ImageDraw.Draw(im)
for y in range(90,960,42):d.line((0,y,1400,y),fill='#b8c8dc',width=2)
d.line((110,0,110,990),fill='#e09a9a',width=2)
def hand(x,y,w,n):
    for i in range(n):
        q=x
        while q<x+w*(.7+.3*g.random()):
            l=int(g.integers(2,6));pts=[(q+j*7,y+i*42-14+g.uniform(-9,9)) for j in range(l*2)];d.line(pts,fill='#26356a',width=3,joint='curve');q+=l*14+16
hand(150,130,330,5);hand(1000,640,300,6);im.save(D+'/art/page.png')
