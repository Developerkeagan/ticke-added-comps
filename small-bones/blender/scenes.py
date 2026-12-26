"""scenes.py <shot> [out.png] [samples] [scale] - staged shots with real light."""
import sys,os,time;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+"/kit")
from sb import *
import worlds3 as W
def space(d=(.8,-.6,.3),p=5,c='#fff0dc',amb='#0a1230',a=.5,st=3000):reset(amb,a);sun(-V(d),p,c,.01);stars(st,2500,smin=.7,smax=3.4)
def planet(loc,r,rot,d):
    "rot = (longitude, latitude, roll) that should face the camera at `eye`"
    lo,la,ro=[math.radians(q) for q in rot];f=(V(EYE[0])-V(loc)).normalized();q=(V((0,-1,0)).rotation_difference(V((f.x,f.y,0)).normalized())).to_matrix();tl=math.asin(f.z);R_=q@Euler((-tl,0,0)).to_matrix()@Euler((0,ro,0)).to_matrix()@Euler((la,0,0)).to_matrix()@Euler((0,0,-PI/2-lo)).to_matrix();e=load('earth',loc,R_.to_euler(),r);W.sunat(d);return e
EYE=[(0,-30,0)]
def column(x,y,h,r,col='#3a3550',glowc=None,trim='#b98b3a'):
    m=mat('stone',None,rough=.55,bump=.1,bscale=3);g=mat('gold',None,rough=.32,metal=1);o=[loft([circ(z,q,10,cx=x,cy=y) for z,q in((0,r*1.5),(.25,r*1.5),(.4,r*1.1),(h*.5,r*.95),(h-.5,r*1.05),(h-.2,r*1.5),(h,r*1.6))],col,m,bev=.02)]
    for z in(.45,h-.62):o.append(loft([circ(z+d,r*q,10,cx=x,cy=y) for d,q in((0,1.12),(.05,1.2),(.13,1.2),(.18,1.12))],trim,g,cap=False))
    if glowc:
        s=-1 if x>0 else 1;o.append(box(.05,.16,h*.62,loc=(x+s*r*1.0,y,h*.5),m=glow(glowc,5),bev=0))
    return o
def tiles(w,d,s,cols,m,y0=0,gap=.03,seed=1):
    g=random.Random(seed);vs=[];fs=[];cs=[]
    for i in range(int(w/s)):
        for j in range(int(d/s)):
            x,y=(i+.5)*s-w/2,(j+.5)*s-d/2+y0;z=g.uniform(-.012,.012);k=len(vs);q=s/2-gap;b=gap*.8;vs+=[(x+a*q,y+c*q,z) for a,c in((-1,-1),(1,-1),(1,1),(-1,1))]+[(x+a*(q+b),y+c*(q+b),z-.05) for a,c in((-1,-1),(1,-1),(1,1),(-1,1))];fs+=[(k,k+1,k+2,k+3)]+[(k+4+e,k+4+(e+1)%4,k+(e+1)%4,k+e) for e in range(4)];cs+=[g.choice(cols)]*5
    return obj('floor',vs,fs,m,cs,.12)
def observatory():
    "the watchers' gallery: a ribbed window looking down at Earth"
    reset('#0a1024',.5);tiles(24,24,1.2,['#1d2036','#232844','#1a1c30'],mat('floor',None,rough=.22,coat=.4),2)
    g=mat('gold',None,rough=.32,metal=1);m=mat('rib',None,rough=.45,metal=.35)
    for k in range(9):
        a=(k-4)*.32;x,y=7.4*S(a),1.2+6.2*C(a);b=[V((x*q,1.2+(y-1.2)*q,z)) for q,z in((1.05,0),(1.08,2.6),(.93,5.2),(.55,7.2),(.1,8.0))];P=curve(b,5)
        for i in range(len(P)-1):beam(P[i],P[i+1],.30,.42,'#2a2f4a',m,.02,up=(S(a),C(a),0))
        tube([p*1+V((-S(a)*.24,-C(a)*.24,0)) for p in P],.025,5,'#c79a4a',g)
    for z,q in((.55,1.045),(3.4,1.05)):
        for k in range(8):a,b=(k-4)*.32,(k-3)*.32;beam((7.4*S(a)*q,1.2+6.2*C(a)*q,z),(7.4*S(b)*q,1.2+6.2*C(b)*q,z),.16,.22,'#2a2f4a',m,.02)
    for s in(1,-1):
        o=[box(1.1,.7,.95,'#262b45',m=m,bev=.05,loc=(s*3.1,2.6,.47)),box(1.25,.85,.08,'#c79a4a',m=g,bev=.01,loc=(s*3.1,2.6,.98))]
        for i in range(3):cyl((s*3.1,2.6,1.05),(s*3.1,2.6,1.06),.3-.08*i,None,20,m=glow('#4fd0ff',2+i))
def council(c1='#ffcf90',c2='#5a7cff'):
    reset('#0d1026',.45);tiles(30,26,1.0,['#2b2540','#332c4c','#241f38'],mat('floor',None,rough=.25,coat=.35),4)
    for i in range(6):
        for s in(1,-1):column(s*(1.9+i*2.0),15.0-i*i*.36,9,.5,'#3b3358','#ffb060' if i%2 else '#6a8cff')
    for k in range(4):loft([circ(z,r,48,cy=1) for z,r in((k*.5,10.6+k*1.1),(k*.5+.5,10.6+k*1.1),(k*.5+.5,11.7+k*1.1))],lambda i,j:'#4a3f70' if i else '#2f2850',mat('stone',None,rough=.6),cap=False)
    for k in range(4):loft([circ(k*.5+z,10.58+k*1.1,48,cy=1) for z in(.42,.49)],'#ffc070',glow('#ffb060',1.6),cap=False)
    for k in range(9):a=(k-4)*.24;box(1.7,.06,6.4,loc=(16*S(a),1+16*C(a),5.6),rot=(0,0,-a),m=glow(['#2a48c8','#4a2ac0'][k%2],.9),bev=0)
S_={}
def shot(f):S_[f.__name__]=f;return f
@shot
def watcher(**k):
    observatory();load('watcher',(-.75,.1,0),.18);d=(.75,.35,.45);planet((1.9,16,4.0),5.6,(15,12,12),(-.55,-.75,.35));sun((.55,.75,-.35),4,'#fff0dc');stars(1500,2400,smin=.6,smax=2.4)
    area((-3.6,-3.4,3.8),(-.7,0,1.6),1.6,330,'#ffd9ae');area((3.2,2.2,3.4),(-.7,.1,1.6),1.8,420,'#5a9cff');area((-3.2,2.6,3.4),(-.7,.1,1.7),1.2,240,'#8ac0ff');point((-.72,-.72,1.52),7,'#7fe8ff',.12)
    cam((.55,-4.35,1.52),(-.02,.2,1.36),38,(-.75,-.1,1.9),2.8);return dict(exposure=.1)
@shot
def watcher_face(**k):
    observatory();load('watcher',(0,0,0),.10);planet((2.6,16,3.4),4.6,(15,12,12),(-.55,-.75,.35));sun((.55,.75,-.35),4,'#fff0dc');stars(1500,2400,smin=.6,smax=2.4)
    area((-1.8,-2.6,3.1),(0,0,2.05),1.0,120,'#ffdcb4');area((2.0,.9,2.6),(0,0,2.05),1.0,150,'#5a9cff');area((-1.6,1.6,2.8),(0,.1,2.1),.8,90,'#9ac8ff');point((.06,-.62,1.55),4,'#7fe8ff',.1)
    cam((.62,-2.05,2.06),(.15,-.02,2.045),54,(.05,-.13,2.13),2.4);return dict(exposure=.05)
@shot
def skarn(**k):
    reset('#1c0a0c',.5);tiles(40,60,1.6,['#2a1a1c','#331e20','#231518'],mat('floor',None,rough=.2,coat=.5),18)
    m=mat('iron',None,rough=.5,metal=.5,wear=.15);g=mat('gold',None,rough=.32,metal=1)
    for i in range(10):
        for s in(1,-1):
            y=-3+i*4.4;P=curve([(s*9.2,y,0),(s*8.6,y,4),(s*6.4,y,8.2),(0,y,10.6)],5)
            for a,b in zip(P,P[1:]):beam(a,b,.7,.9,'#3a2022',m,.05)
            tube([(s*8.4,y,3.0),(s*7.3,y-.2,3.7),(s*7.1,y-.5,4.9)],.16,6,'#c07a24',g,taper=lambda t:1-.9*t);box(.08,.22,2.6,loc=(s*8.35,y,1.9),m=glow('#ff5a18',7),bev=0)
        # hanging war banners
        for s in(1,-1):
            if i%2==0:q=loft([[(s*5.0+(u-.5)*1.7,y+2+.10*S(u*9+i)*v,8.6-4.8*v+(-.55 if abs(u-.5)<.2 and v==1 else 0)) for u in np.linspace(0,1,14)] for v in np.linspace(0,1,8)],lambda a,b:'#c07a24' if b in(0,12) else '#6a1418',mat('cloth',None,rough=.85,sheen=.35),cap=False,close=False)
    box(3.4,.1,5.6,loc=(0,43,2.8),m=glow('#ff7a2a',5),bev=0)
    a=load('skarn',(0,0,0),.20);b=load('skarn2',(-2.7,2.0,0),.28);c=load('skarn2',(2.8,2.2,0),-.05);l=[a,b,c]
    g_=random.Random(3)
    for r in range(1,7):
        for q in range(-3,4):
            if r==1 and abs(q)<2:continue
            clone(l[(r+q)%2 if r>1 else 1],(q*2.8+g_.uniform(-.1,.1),1.8+r*3.1,0),g_.uniform(-.08,.08))
    area((-5,-5.5,5.5),(0,0,1.8),2.2,2300,'#ffd9b0');area((5.5,-1,4.5),(0,0,1.8),1.6,420,'#ff5a2a');area((-3.5,5,6),(0,0,2),2,800,'#ff8a4a');area((3,4.5,6),(0,0,2.2),1.6,520,'#7a8cff');[area((0,10+9*i,9.6),(0,10+9*i,0),6,1500,'#ff7a3a') for i in range(3)]
    cam((-1.55,-6.1,1.25),(.12,.6,1.95),32,(0,-.4,2.2),4);return dict(exposure=.1)
@shot
def skarn_face(**k):
    reset('#1c0a0c',.5);[box(.12,.3,5,loc=(x,9,2.5),m=glow('#ff5a18',5),bev=0) for x in(-6,-3.6,3.0,5.6)];[box(1.2,1.2,9,'#3a2022',loc=(x,9.4,4),m=mat('iron',None,rough=.5,metal=.4),bev=.05) for x in(-7,-4.6,-2.4,2,4.2,6.6)]
    load('skarn',(0,0,0),.35);area((-3.4,-3.6,4.4),(0,-.4,2.3),1.3,820,'#ffe0bc');area((3.2,.2,3.2),(0,-.3,2.2),1.2,170,'#ff5a2a');area((-2,3,4),(0,0,2.4),1.2,330,'#7a94ff')
    cam((-.55,-3.25,2.28),(.10,-.15,2.33),48,(.13,-.55,2.45),3.2);return dict(exposure=.1)
def _ship(n,loc,rot,sc=1):return load(n,loc,rot,sc)
def _shiplight(c,k,key='#ffe4c4',rim='#6a9cff',d=(-7,-6,8)):
    c=V(c);area(c+V(d)*k,c,4*k,1500*k*k,key);area(c+V((8*k,3*k,2*k)),c,4*k,1500*k*k,rim);area(c+V((-3*k,9*k,3*k)),c,3*k,900*k*k,'#ff9a5a')
@shot
def ship_closedhand(**k):
    d=(-.7,-.35,.45);space(d,4.5);planet((105,190,-62),78,(-60,15,10),d);a=_ship('closedhand',(0,0,0),(.05,-.05,.62));g=random.Random(5)
    for i in range(16):clone(a,(-34+g.uniform(-14,16)-i*4.4,44+i*15+g.uniform(-6,6),g.uniform(-14,24)),(.05,g.uniform(-.1,.1),.62),1)
    t=load('talon',(9,-14,-3.2),(.0,.35,.75),.30);[clone(t,(9+2.0*i+g.uniform(-.4,.4),-14+3.2*i,-3.2+1.0*i+(i%2)*1.2),(0,.35,.75),.30) for i in range(1,7)]
    _shiplight((0,-3,0),2.0);cam((-10.5,-27,5.2),(2.8,-1.5,.9),40);return dict(exposure=.1)
@shot
def ship_talon(**k):
    d=(-.6,-.4,.6);space(d,4.5);planet((-70,150,-85),84,(130,20,0),d);a=_ship('talon',(0,0,0),(.10,-.42,.55));clone(a,(6.4,9.5,1.6),(.10,-.30,.55),1);clone(a,(-8.2,13,2.8),(.10,-.5,.55),1);clone(a,(12,24,5),(.1,-.4,.55),1);clone(a,(-3,30,6.8),(.1,-.4,.55),1)
    _shiplight((0,-1,0),.75);cam((-3.8,-9.9,2.6),(.45,-.4,.0),34,(0,-1,0),6);return dict(exposure=.1)
@shot
def ship_hornbreaker(**k):
    d=(-.7,-.35,.5);space(d,4.5,amb='#1a0c1c');planet((-120,210,40),30,(0,20,0),d);a=_ship('hornbreaker',(0,0,0),(-.05,.10,.16));point(V((-1.0*0,0,0))+Euler((-.05,.10,.16)).to_matrix()@V((0,-15,0)),5000,'#ff6a2a',.6);h=load('closedhand',(66,92,2),(.05,0,.3),1.4)
    _shiplight((0,-2,0),2.1);cam((-15.5,-25,6.2),(-.6,-3.2,-.2),36);return dict(exposure=.1)
@shot
def ship_broodbarge(**k):
    reset('#6a4038',.8);import worlds3
    g=mat('mars',None,rough=.95);n=90;vs=[];hf=lambda x,y:1.2*noise.noise(V((x*.06,y*.06,3)))+.3*noise.noise(V((x*.25,y*.25,8)))+max(0,(math.hypot(x,y)-45))*.16*max(0,noise.noise(V((x*.018,y*.018,1)))+.35);k_=lambda x,y:max(0,1-math.hypot(x,y)/9)
    X=np.linspace(-1,1,n);f=lambda t:t*28+t**3*130
    vs=[(f(a),f(b)+30,lerp(hf(f(a),f(b)+30),-.02,min(1,1.6*k_(f(a),f(b)+30)))) for b in X for a in X];fs=[];cs=[];rg=random.Random(2)
    for j in range(n-1):
        for i in range(n-1):a=j*n+i;q=[(a,a+1,a+n+1),(a,a+n+1,a+n)] if(i+j)%2 else[(a,a+1,a+n),(a+1,a+n+1,a+n)];fs+=q;cs+=[rg.choice(['#8a4326','#9a4c2a','#7c3a20']) for _ in q]
    obj('ground',vs,fs,g,cs,.10)
    for i in range(70):x,y=rg.uniform(-40,40),rg.uniform(-4,70);r=rg.uniform(.15,1.0)*(1+.02*y);(math.hypot(x,y)>8.5) and ico(r,1,'#7a3a22',g,(x,y,hf(x,y)+r*.2),(1,.9,.7),noise_=.5,seed=i)
    b=load('broodbarge',(0,0,3.05),-.22);clone(b,(-26,48,15),(.08,.05,.6),1);clone(b,(20,66,24),(.08,.05,.5),1);a=load('skarn',(-5.6,-8.2,0),.05,1);e=load('skarn2',(1.9,-9.3,0),-.15,1);clone(e,(4.6,-8.0,0),-.1,1)
    sun((.75,.25,-.42),4.2,'#ffc890',.02);area((-9,-9,8),(0,-1,2.5),5,2600,'#ffc890');area((9,2,6),(0,0,3),5,2200,'#6a8cff');fog((300,260,60),(0,80,29),.0018,'#d8a080')
    cam((-9.5,-20.5,1.7),(.2,-.6,3.3),32);return dict(exposure=.0,spp=1.6)
@shot
def earth(**k):
    d=(-.72,-.42,.42);space(d,4.6,amb='#02040c',a=.25,st=4000);planet((0,0,0),10,(18,22,14),d);cam((1.6,-30,3.0),(1.0,0,0),26.5);return dict(exposure=.05)
@shot
def earth_night(**k):
    EYE[0]=(5,-25,4);d=(-.86,.38,.34);space(d,5.5,amb='#02040c',a=.25,st=4000);planet((0,0,0),10,(28,30,14),d);sun((-.3,1,-.2),.10,'#7fa8ff');cam((5,-25,4),(.6,0,.2),23);return dict(exposure=.5)
def lights(ps,m):
    for p in ps:box(*p[1],loc=p[0],m=m,bev=0)
@shot
def machine(on=.35,**k):
    reset('#1a2438',.55);import worlds3 as w;tiles(150,240,6,['#3a4250','#424b5a','#353c49'],mat('conc',None,rough=.38,coat=.2),30,.06)
    st=mat('frame',None,rough=.5,metal=.4);wl=mat('wall',None,rough=.8)
    for i in range(13):
        y=-70+i*18
        for s in(1,-1):beam((s*62,y,0),(s*50,y,52),2.0,3.0,'#56637a',st,.1);beam((s*50,y,52),(0,y,78),1.8,2.6,'#56637a',st,.1);beam((s*56,y,26),(s*26,y,64),.8,1.0,'#46526a',st,.05);[beam((s*lerp(50,0,t),y,lerp(52,78,t)),(s*lerp(50,0,t+.12),y,lerp(52,78,t+.12)-4),.4,.4,'#3a465c',st,0) for t in(.15,.4,.65)]
        for x in(-34,0,34):
            if i%2==0:box(8,1.6,.5,loc=(x,y,63 if x else 73),m=glow('#dcecff',9),bev=0)
    for s in(1,-1):box(1,260,66,'#2c3648',loc=(s*65,40,30),m=wl,bev=0);[box(.6,14,3,loc=(s*63.6,-60+j*18,40),m=glow('#8ab8ff',1.2),bev=0) for j in range(12)]
    box(132,1,90,'#26303f',loc=(0,160,40),m=wl,bev=0);[beam((s*42,-80,56),(s*42,160,56),1.4,2.4,'#d99a1a',mat('crane',None,rough=.4,metal=.2),.1) for s in(1,-1)]
    for y in(34,96):beam((-43,y,58.5),(43,y,58.5),3,3.6,'#d99a1a',mat('crane',None,rough=.4,metal=.2),.15);box(6,5,3.4,'#39424f',loc=(-14,y,56),m=st,bev=.1);tube([(-14,y,56),(-14,y,44)],.12,5,'#222');box(2,2,1.6,'#d99a1a',loc=(-14,y,43.4),m=st,bev=.1)
    M=load('machine',(0,26,26),(PI/2-.38,0,0))
    # pylons
    pw=mat('panel',None,rough=.38,metal=.25,coat=.25)
    for y,h in((26,25),(2,34)):
        for s in(1,-1):beam((s*13,y+2,0),(s*6.2,y,h),5.0,6.5,'#c9d0da',pw,.25,tip=.62);beam((s*15.8,y+2,.6),(s*7.9,y,h-3),.9,1.6,'#d8661c',pw,.05);box(9,11,1.6,'#5f6876',loc=(s*13.4,y+2,.8),m=st,bev=.2);cyl((s*4.6,y,h),(s*8.8,y,h),2.7,None,16,'#5f6876',st,bev=.2);cyl((s*8.6,y,h),(s*9.2,y,h),1.8,None,16,'#d8661c',pw,bev=.1);tube(curve([(s*17,y+8,.4),(s*24,y+3,.4),(s*30,y+14,.4),(s*55,y+16,.4)],8),.45,7,'#1c2027',mat('hose',None,rough=.6))
    for i,(x,y,a,b,h) in enumerate(((-25,-8,8,16,36),(25,-14,8,18,43),(-27,44,9,20,20),(27,42,9,22,16),(0,56,20,7,7))):P=w.scaffold(a,b,h,4,i);put(P,(x,y,0))
    base=[w.worker(i,'point' if i in(1,4) else None)[0] for i in range(7)];g=random.Random(4)
    for o in base:o.location=(500,0,0)
    def wk(i,p,r):q=link(base[i%7].copy());q.location=p;q.rotation_euler=(0,0,r)
    for i in range(80):
        x,y=g.uniform(-46,46),g.uniform(-52,70)
        if abs(abs(x)-13)<7 and 0<y<34:continue
        if -34<x<-20 and y<-40:continue
        wk(g.randrange(7),(x,y,0),g.random()*6.28)
    for i,(x,y,a,b,h) in enumerate(((-25,-8,8,16,36),(25,-14,8,18,43),(-27,44,9,20,20),(27,42,9,22,16),(0,56,20,7,7))):
        for j in range(12):wk(g.randrange(7),(x+g.uniform(-.4,.4)*a,y+g.uniform(-.4,.4)*b,round(h/4)*0+g.randint(1,max(1,round(h/4)))*(h/round(h/4))+.18),g.random()*6.28)
    for i,(x,y,r) in enumerate(((-9.2,-60.5,3.3),(-7.9,-60.2,2.8),(-6.6,-59.2,3.0),(9.4,-57,3.5))):wk([1,2,3,5][i],(x,y,0),r)
    # trucks and crates
    for x,y,c,r in((-40,-22,'#c99a1a',.2),(42,-30,'#2f6f9a',-.3),(38,8,'#b4442a',.1)):o=[box(5,11,4.6,c,(0,1.5,3.6),m=pw,bev=.2),box(4.8,3.6,4.2,'#e0e4ea',(0,-6.2,3.0),m=pw,bev=.35),box(4.2,.1,1.5,'#0e1620',(0,-8.03,3.9),m=mat('glass',None,rough=.05,coat=1),bev=0)]+[cyl((s*2.6,yy,1.1),(s*2.0,yy,1.1),1.1,None,14,'#14161a',mat('tyre',None,rough=.8),bev=.06) for s in(1,-1) for yy in(-6,2,5)]+[cyl((s*1.7,-8.02,1.9),(s*1.7,-8.1,1.9),.38,None,12,m=glow('#fff0c8',14)) for s in(1,-1)];put(o,(x,y,0),r)
    for i in range(26):s=g.choice((1,-1));box(5,5,g.uniform(3,5),g.choice(['#8a3a2a','#2f5f7a','#7a6a3a','#4a5464']),(s*g.uniform(48,57),g.uniform(-40,120),2.2),(0,0,g.uniform(-.1,.1)),pw,.15)
    # sparks and welders
    for p in((-21,-6,24.6),(21.4,-12,34.6),(-3,57,8.2),(17,-20,26)):ico(.35,1,m=glow('#dff0ff',120),loc=p);point(p,9000,'#9ad0ff',.3);[box(.05,.05,g.uniform(.4,1.5),loc=V(p)+V((g.gauss(0,1.0),g.gauss(0,1.0),-abs(g.gauss(0,2.2)))),rot=(g.gauss(0,.4),g.gauss(0,.4),0),m=glow('#ffb050',30),bev=0) for _ in range(26)]
    for x,y in((-34,0),(34,20),(0,-30),(-34,70),(34,90)):spot((x,y,70),(x*.55,y+2,0),260000,'#d4e6ff',.62,.6,1.5)
    area((-46,-62,40),(0,-10,34),20,60000,'#ffd9ae');area((46,40,50),(0,10,40),20,60000,'#6fa4ff');point(Euler((PI/2-.38,0,0)).to_matrix()@V((0,0,70))+V((0,26,26)),16000,'#a8e0ff',2)
    fog((128,250,80),(0,38,39.5),.0032,'#c4d8f4',.35);cam((-30,-88,3.2),(3,-4,34),21.5);return dict(exposure=.0,spp=1.5)
@shot
def machine_muzzle(**k):
    r=machine();c=Euler((PI/2-.38,0,0)).to_matrix()@V((0,0,66))+V((0,26,26));cam(c+V((-19,-25,-11)),c+V((2.5,3,-1.5)),30,c+V((-3,-5,0)),2.8);return r
@shot
def races(**k):
    council();[load(n,(x,y,0),r) for n,x,y,r in(('bruul',2.75,1.5,-.32),('teth',-3.3,1.6,.25),('orn',-1.85,.15,.30),('vael',.45,1.7,0),('hask',1.45,-.25,-.18),('tessim',-.45,-.55,.12))]
    area((-5,-6,5.5),(0,0,1.4),2.5,1700,'#ffdcb0');area((6.5,-1.5,4.5),(0,0,1.5),2.5,760,'#7a9cff');area((-4,6,6),(0,0,1.8),2.4,900,'#ff9ad0');area((4,6,6),(0,0,1.8),2.4,900,'#8ab4ff')
    cam((-.15,-8.4,1.55),(-.15,0,1.55),39,(0,0,1.3),5);return dict(exposure=.1)
def solo(n,h,z,look=0,x=0,lens=52,k1='#ffdcb0',k2='#7a9cff'):
    council();load(n,(0,0,0),look);k=h/2;area((-2.6*k,-3.4*k,h*1.35),(0,0,h*.62),1.4*k,520*k*k,k1);area((3.2*k,-.4,h),(0,0,h*.6),1.4*k,270*k*k,k2);area((-1.6*k,3*k,h*1.3),(0,0,h*.7),1.2*k,420*k*k,'#ffb0d0');area((2.4*k,3*k,h*1.3),(0,0,h*.7),1.2*k,260*k*k,k2);cam((.35*k,-3.7*k,h*.66),(x,0,z),lens,(0,-.25,z),3.2);return dict(exposure=.1)
for n,h,z,l in(('bruul',2.55,1.62,.12),('orn',2.1,1.45,.35),('teth',3.3,2.35,.25),('hask',2.05,1.32,.12),('tessim',1.42,.92,.15),('vael',2.35,1.35,0)):S_['race_'+n]=lambda n=n,h=h,z=z,l=l,**k:solo(n,h,z,l)
if __name__=='__main__':
    n=sys.argv[1];out=sys.argv[2] if len(sys.argv)>2 else f"{H}/shots/{n}.png";spp=int(sys.argv[3]) if len(sys.argv)>3 else 64;q=float(sys.argv[4]) if len(sys.argv)>4 else 1;t=time.time();r=S_[n]() or {};b=time.time()-t;m=r.pop('spp',1);os.makedirs(os.path.dirname(out),exist_ok=True);wh=(1440,1620) if n.startswith('race_') else (1920,1080);render(out,int(wh[0]*q),int(wh[1]*q),int(spp*m),**r);print("SHOT",n,"build",round(b),"render",round(time.time()-t-b),flush=True)
