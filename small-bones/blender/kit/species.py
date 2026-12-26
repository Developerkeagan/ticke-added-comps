"""species.py - sixteen peoples of the Federation. None of them is built like us, and none of them is trying to be liked."""
from races import *
from races import _ring
import sb
WET=lambda b=.12:mat('wet',None,rough=.24,coat=.5,sss=.12,bump=b,bscale=26)
DRY=lambda b=.25:mat('dry',None,rough=.8,bump=b,bscale=30)
CHI=lambda:mat('chitin',None,rough=.22,coat=.7,metal=.15)
STEEL=lambda:mat('fsteel',None,rough=.3,metal=1,wear=.2)
def orb(c,r,col='#050505',g=None,sc=(1,1,1)):
    return ico(r,3,col,glow(g[0],g[1]) if g else mat('eye',None,rough=.04,coat=1),c,sc,jit=0,smooth=True)
def bent(P,pts,rs,col,m,n=8,step=6,**k):
    c=curve(pts,step);L=len(c);x=np.linspace(0,1,len(rs));o=tube(c,1,n,col,m,taper=lambda t:float(np.interp(t,x,rs)),**k);P.append(o);return c
def bruul():
    "No head. A dome of living rock on three pillars, with a ring of eyes and one vertical mouth."
    P=[];c1,c2='#4b4640','#2a2622';b=Clay(.14);b.ell((0,0,1.35),(.78,.70,.62),c1).ell((0,0,1.72),(.52,.46,.40),c1)
    for i in range(3):a=-PI/2+PI/3+i*2*PI/3;b.cap((C(a)*.42,S(a)*.38,1.0),(C(a)*.68,S(a)*.62,.12),.30,.25,c2,k=.12)
    b.ell((0,-.66,1.42),(.045,.20,.34),c2,cut=True,k=.05)
    for s in(1,-1):b.chain([(s*.62,-.12,1.62),(s*1.12,-.30,1.72),(s*1.02,-.82,1.12)],[.20,.14,.11],c1,k=.10)
    P.append(b.mesh(1700,120,DRY(.5)))
    for i in range(9):s=1 if i%2 else -1;z=1.18+.055*i;P.append(tube([(s*.075,-.66,z),(s*.012,-.70,z-.015)],.020,5,'#cfc4a8',taper=lambda t:1-.85*t))
    for i in range(11):a=-PI/2+(i-5)*.36;P.append(orb((C(a)*.47,S(a)*.42,1.86),.036,g=('#ffae30',2.2)))
    g=random.Random(3)
    for i in range(34):
        a=g.uniform(0,2*PI);t=g.uniform(.15,1.2);n=V((C(a)*S(t),S(a)*S(t),C(t)))
        if n.y<-.45 and n.z<.75:continue
        p=V((n.x*.74,n.y*.66,1.38+n.z*.70));q=V((0,0,1)).rotation_difference(n).to_euler();P.append(hull([(g.uniform(-.16,.16),g.uniform(-.16,.16),z) for z in(0,0,0,.09,.09,.13)],g.choice(['#6b645a','#57514a','#7a7266']),DRY(.5),.012,loc=p,rot=q))
    for s in(1,-1):
        w=V((s*1.02,-.82,1.12))
        for k in range(3):a=k*2.1+.5;bent(P,[w,w+V((C(a)*.14,-.10+S(a)*.12,-.20)),w+V((C(a)*.07,-.12+S(a)*.05,-.42))],[.075,.06,.012],c2,DRY(.5),6,4)
    P.append(_ring((0,0,1.04),.80,.055,(0,0,0),'#8a6a2e',STEEL(),n=24));P.append(cyl((0,-.80,1.04),(0,-.90,1.04),.12,.10,6,'#8a6a2e',STEEL(),bev=.01));P.append(orb((0,-.90,1.04),.055,g=('#a060ff',4)));return P
def hask():
    "Mostly water, held up by a frame. No face: only organs, drifting."
    P=[];J=mat('sea','#16404c',rough=.05,trans=.9,ior=1.16,coat=.4,emit='#04222c',es=.3);b=Clay(.12);b.ell((0,0,1.9),(.42,.40,.36),'#fff').cap((0,0,1.8),(0,0,1.1),.30,.20,'#fff').ell((.10,-.05,1.45),(.30,.28,.22),'#fff')
    for i in range(6):a=i*PI/3;b.ell((C(a)*.34,S(a)*.32,1.72),(.14,.14,.26),'#fff',k=.05)
    P.append(b.mesh(1500,120,J))
    for i in range(18):
        a=i*2*PI/18;r=.10+.10*((i*7)%3)/2;L=1.05+.1*((i*5)%4);bent(P,[(C(a)*r,S(a)*r,1.05),(C(a)*(r+.10),S(a)*(r+.08),.75),(C(a+.5)*(r+.04),S(a+.5)*r,.45),(C(a+.9)*(r+.25),S(a+.9)*(r+.2),.05)],[.026,.018,.012,.004],'#5b2f4a' if i%3 else '#b8506a',WET(),5,5)
    for p,r,c in(((0,.02,1.62),.13,'#7a1f3a'),((.10,-.10,1.86),.085,'#a85a2a'),((-.12,-.06,1.78),.07,'#5a2a6a')):P.append(ico(r,2,c,WET(),p,(1,.8,1.4),noise_=.4))
    for i in range(12):a=i*.9;P.append(orb((C(a)*.22,S(a)*.2,1.40+.055*i),.016,g=('#5fffe0',5)))
    B=GOLD();c='#7d5a28'
    for z,r in((2.12,.36),(1.52,.40),(1.08,.27)):P.append(_ring((0,0,z),r,.022,(0,0,0),c,B))
    for i in range(3):a=PI/2+i*2*PI/3;bent(P,[(C(a)*.36,S(a)*.36,2.12),(C(a)*.47,S(a)*.47,1.6),(C(a)*.30,S(a)*.30,1.08),(C(a)*.62,S(a)*.62,.5),(C(a)*.70,S(a)*.70,0)],[.03,.028,.03,.024,.03],c,B,6);P.append(cyl((C(a)*.70,S(a)*.70,.05),(C(a)*.70,S(a)*.70,0),.07,.10,8,c,B))
    return P
def orn():
    "The fishers. A blade for a skull, no eyes, wings folded into blades around a hollow chest."
    P=[];c1,c2='#23282b','#6d6558';b=Clay(.06);b.ell((0,.10,1.55),(.20,.24,.42),c1,rot=(.25,0,0)).chain([(0,.02,1.9),(0,.22,2.2),(0,.05,2.5)],[.10,.07,.06],c1).ell((0,-.12,1.50),(.10,.16,.24),c1,cut=True,k=.06)
    for s in(1,-1):b.chain([(s*.13,.12,1.25),(s*.24,-.20,.86),(s*.20,.22,.42),(s*.22,.02,.04)],[.10,.05,.036,.022],c1)
    P.append(b.mesh(1500,140,WET(.05)))
    P.append(hull([(0,.34,2.62),(.055,.10,2.52),(-.055,.10,2.52),(.05,.08,2.62),(-.05,.08,2.62),(0,-.30,2.42),(0,-.95,2.02),(0,-.28,2.34),(.03,-.3,2.40),(-.03,-.3,2.40),(0,.12,2.80)],'#c2b79c',mat('boneb',None,rough=.4,coat=.3),.006))
    P.append(hull([(.035,.05,2.46),(-.035,.05,2.46),(0,-.30,2.26),(0,-.70,1.98),(0,-.05,2.38)],'#a3987f',mat('boneb',None,rough=.4,coat=.3),.005))
    for i in range(9):P.append(tube([(0,-.28-.065*i,2.335-.045*i),(0,-.30-.065*i,2.27-.045*i)],.010,4,'#efe6cc',taper=lambda t:1-.9*t))
    for s in(1,-1):
        for i in range(8):
            r=V((s*.17,.06,1.92-.02*i));t=V((s*(.34+.05*i),.10+.13*i,.62+.10*i-.02*i*i));m=r.lerp(t,.45)+V((s*.20,-.08+.03*i,.10));P.append(hull([r+V((0,.02,0)),r-V((0,.02,0)),m+V((s*.012,.055,0)),m+V((0,-.055,0)),t,m.lerp(t,.6)+V((0,.045,0)),m.lerp(t,.6)-V((0,.03,0))],['#2e3a3c','#1d2426','#5a3a2a'][i%3],WET(.05),.003,0))
        bent(P,[(s*.12,-.08,1.75),(s*.34,-.30,1.50),(s*.22,-.62,1.62)],[.035,.026,.016],c1,WET(.05),6)
        for k in range(3):bent(P,[(s*.22,-.62,1.62),(s*(.16+.06*k),-.74,1.66-.03*k),(s*(.18+.05*k),-.86,1.56-.05*k)],[.014,.011,.003],c2,WET(.05),5,4)
    P.append(orb((0,-.04,1.52),.075,g=('#ff5a2a',3)));P.append(_ring((0,.03,1.98),.135,.018,(.3,0,0),'#8a6a2e',GOLD()));P.append(cyl((.40,-.72,0),(.24,-.70,2.9),.014,.012,6,'#3a3028'));P.append(tube(curve([(.24,-.70,2.9),(.22,-.92,3.05),(.20,-1.02,2.80),(.22,-.88,2.70)],5),.014,6,'#b8bec6',STEEL(),taper=lambda t:1-.8*t));return P
def pall():
    "A walking colony. Under the cap there is no body, only a curtain of lit gills."
    P=[];b=Clay(.10);b.chain([(0,0,.10),(.04,.02,.7),(-.03,0,1.4),(0,0,1.95)],[.20,.11,.09,.16],'#6e5a4c')
    for i in range(7):a=i*2*PI/7;b.cap((0,0,.22),(C(a)*.52,S(a)*.52,.02),.09,.018,'#4a3a32',k=.07)
    P.append(b.mesh(800,110,DRY()));n=36;R_=[]
    for r,z in((.03,2.42),(.24,2.38),(.52,2.22),(.74,1.98),(.80,1.86),(.70,1.90),(.40,2.02),(.12,2.05)):R_.append([(r*(1+.07*S(3*a)+.04*S(7*a+1))*C(a),r*(1+.07*S(3*a)+.04*S(7*a+1))*S(a),z+.03*S(5*a)*(r/.8)) for a in np.linspace(0,2*PI,n,endpoint=False)])
    P.append(loft(R_,lambda i,j:['#1d2028','#242832','#2c303c','#39404c','#5a5a5e','#15161c','#101014'][i],WET(.2),cap=False));vs=[];fs=[]
    for i in range(54):
        a=i*2*PI/54;k=len(vs);L=.30+.24*abs(S(i*2.3));vs+=[(C(a)*.16,S(a)*.16,2.04),(C(a)*.68,S(a)*.68,1.90),(C(a)*.62,S(a)*.62,1.90-L),(C(a)*.18,S(a)*.18,1.92-L*.5)];fs.append((k,k+1,k+2,k+3))
    P.append(obj('gill',vs,fs,mat('gill','#5a3a7a',rough=.6,trans=.2,emit='#7a3aff',es=.8)));P.append(point((0,0,1.7),8,'#8a5aff',.2))
    for i in range(26):a=i*2.4;r=.72*math.sqrt(((i*37)%26)/26);z=np.interp(r,[0,.24,.52,.74],[2.43,2.39,2.23,1.99]);P.append(spk((C(a)*r,S(a)*r,z-.02),(C(a)*(r+.05),S(a)*(r+.05),z+.10+.05*(i%4)),.022,'#4a4a50',DRY()))
    for i in range(4):a=-PI/2+(i-1.5)*.7;bent(P,[(0,0,1.45),(C(a)*.34,S(a)*.34,1.30),(C(a)*.50,S(a)*.56,1.02+.1*i),(C(a)*.44,S(a)*.70,.92+.12*i)],[.035,.026,.016,.005],'#8a6e5a',DRY(),6)
    P.append(_ring((0,0,1.05),.15,.03,(.1,0,0),'#46525c',STEEL()));return P
def morrow():
    "Eight thin limbs, a shell like a closed hood, and a face that is only a row of slits."
    P=[];c='#1b1a22';b=Clay(.05);b.ell((0,.05,1.30),(.20,.26,.32),c,rot=(-.4,0,0)).ell((0,.42,1.05),(.24,.44,.22),'#2a2230',rot=(.35,0,0)).cap((0,-.05,1.55),(0,-.20,1.85),.10,.08,c).ell((0,-.27,1.90),(.10,.17,.13),'#3a3440')
    for i in range(5):b.ell((0,-.42,1.84+.035*i),(.075-.007*i,.05,.006),c,cut=True,k=.006)
    P.append(b.mesh(1700,130,CHI()));J=CHI()
    for s in(1,-1):
        for i,y in enumerate((-.02,.18,.40,.62)):f=(-.75,-.15,.45,1.0)[i];bent(P,[(s*.16,y,1.15),(s*(.62+.06*i),y+f*.4,1.72-.10*i),(s*(.80+.05*i),y+f*.8,.75),(s*(.86+.08*i),y+f,.0)],[.045,.030,.024,.008],'#241f2c' if i%2 else c,J,6,5)
        bent(P,[(s*.13,-.05,1.48),(s*.38,-.42,1.70),(s*.30,-.72,1.28),(s*.16,-.82,1.42)],[.05,.045,.03,.006],'#4a2430',J,6,5)
        rg=[[V((s*(.06+.24*S(t)*w),.36+.30*(1-C(t))-.42*w,1.25+.95*w-.40*t*(1-w)*.6)) for t in np.linspace(0,1.5,9)] for w in np.linspace(0,1,8)];o=loft(rg,lambda i,j:'#3a1f2c' if (i+j)%3 else '#52303a',J,cap=False,close=False);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.018;P.append(o)
    for i in range(5):P.append(box(.10-.012*i,.02,.004,loc=(0,-.415,1.84+.035*i),m=glow('#d8ff5a',5),bev=0))
    P.append(tube(curve([(-.20,-.16,1.52),(0,-.30,1.44),(.20,-.16,1.52)],6),.016,6,'#a8762c',GOLD()));P.append(orb((0,-.31,1.42),.032,g=('#d8ff5a',4)));return P
def annul():
    "A ring that hangs in the air. Everything it is faces inward."
    P=[];n=26;rg=[]
    for i in range(n+1):
        a=2*PI*i/n;r=.62+.03*S(3*a);w=.15+.045*S(5*a+1);rg.append([V(((r+w*C(t))*C(a),w*1.25*S(t),1.45+(r+w*C(t))*S(a))) for t in np.linspace(0,2*PI,10,endpoint=False)])
    P.append(loft(rg,lambda i,j:'#26343c' if j in(4,5,6) else '#3f5058' if (i+j)%2 else '#566a70',WET(.3),cap=False))
    for i in range(18):a=2*PI*i/18;q=V((C(a),0,S(a)));p=V((0,0,1.45))+q*.47;P.append(orb(p,.05+.012*(i%3),'#0a0608'));P.append(ico(.022,2,'#ff4a5a',glow('#ff3040',2.5),p-q*.040-V((0,.022,0))))
    for i in range(12):a=2*PI*i/12+.12;q=V((C(a),0,S(a)));p=V((0,0,1.45))+q*.78;bent(P,[p,p+q*.16+V((0,-.10,0)),p+q*.22+V((0,-.30,-.06)),p+q*.10+V((0,-.42,-.10))],[.03,.022,.015,.004],'#7a5a58',WET(),5,4)
    for i in range(6):a=2*PI*i/6;P.append(beam(V((C(a)*.60,.20,1.45+S(a)*.60)),V((C(a)*.80,.20,1.45+S(a)*.80)),.10,.05,'#9a7a3a',GOLD(),.008))
    P.append(ico(.055,1,'#ffd0d4',glow('#ff5060',9),(0,0,1.45)));P.append(_ring((0,0,1.45),.16,.007,(.6,.4,0),'#9a7a3a'));return P
def yoke():
    "Two bodies that grew one head between them. They never disagree."
    P=[];c='#8f8574';d='#4a4238';b=Clay(.05)
    for s in(1,-1):
        b.chain([(s*.42,.05,.92),(s*.46,.02,1.40),(s*.34,.0,1.90),(s*.12,-.04,2.18),(0,-.05,2.22)],[.13,.10,.085,.085,.10],c)
        for q in(1,-1):b.chain([(s*.42+q*.07,.05,.95),(s*.44+q*.15,-.12,.52),(s*.44+q*.13,.06,.04)],[.07,.045,.03],d)
        b.chain([(s*.50,.0,1.52),(s*.74,-.14,1.20),(s*.58,-.50,1.12)],[.05,.036,.022],c).chain([(s*.40,-.05,1.55),(s*.26,-.28,1.30),(s*.12,-.46,1.42)],[.045,.034,.02],c)
    b.ell((0,-.10,2.20),(.27,.13,.11),c);b.ell((0,-.225,2.14),(.17,.05,.010),d,cut=True,k=.012);P.append(b.mesh(2300,140,WET(.2)))
    for i in range(6):x=(i-2.5)*.078;P.append(orb((x,-.215+.02*abs(i-2.5)*.6,2.235),.026,'#0a0a10'));P.append(ico(.006,1,'#fff',glow('#ffffff',2),(x+.007,-.240+.02*abs(i-2.5)*.6,2.243)))
    for s in(1,-1):P.append(drape([(1.62,.115,.115,.01),(1.5,.17,.16,.01),(1.1,.22,.21,.03),(.62,.30,.28,.04)],lambda i,j:'#a8762c' if i>=28 else '#3a1418' if (j//5)%2 else '#521c20',[P[0]],lambda c_:1 if c_.z>1.56 else 0,40,32,22) if 0 else loft([[(s*.43+r*C(a)*(1+.10*S(7*a)*k),.02+.03*k+r*S(a)*(1+.10*S(7*a)*k),z) for a in np.linspace(0,2*PI,28,endpoint=False)] for z,r,k in((1.66,.105,0),(1.55,.15,.2),(1.2,.19,.6),(.85,.24,1),(.60,.29,1.3))],lambda i,j:'#521c20' if (j//4)%2 else '#3a1418',CLOTH(),cap=False))
    P.append(tube(curve([(-.42,-.10,1.62),(0,-.24,1.50),(.42,-.10,1.62)],7),.018,6,'#a8762c',GOLD()));return P
def sprawl():
    "Low, armoured and patient. It stands on its hands and speaks with the thing in the middle."
    P=[];c='#5a2f24';d='#2b1512'
    for i in range(7):
        a=-PI/2+i*2*PI/7+PI/7;q=V((C(a),S(a),0));pts=[q*.18+V((0,0,.62)),q*.60+V((0,0,.86)),q*1.02+V((0,0,.50)),q*1.18+V((0,0,.0))];cc=bent(P,pts,[.17,.13,.09,.03],lambda ii,j:c if ii%2 else d,CHI(),8,5)
        for k in(3,6,9):P.append(spk(cc[k]+V((0,0,.10)),cc[k]+q*.10+V((0,0,.28)),.035,'#b89a6a'))
    b=Clay(.08);b.ell((0,0,.62),(.36,.36,.20),d).cap((0,0,.7),(0,0,1.12),.20,.13,c);P.append(b.mesh(700,80,CHI()))
    for i in range(16):a=i*2.4;r=.03+.095*(i/16)**.5;L=.35+.30*(1-i/16);bent(P,[(C(a)*r,S(a)*r,1.10),(C(a)*(r+.05),S(a)*(r+.05),1.10+L*.5),(C(a+.6)*(r+.14),S(a+.6)*(r+.14)-.05,1.10+L)],[.030,.022,.009],'#b06a58' if i%2 else '#7d3a34',WET(),5,4);P.append(orb((C(a+.6)*(r+.14),S(a+.6)*(r+.14)-.05,1.10+L),.021,'#1a0c04' if i%3 else '#e8d8a0'))
    P.append(_ring((0,0,.92),.20,.026,(0,0,0),'#8d949c',STEEL()));return P
def spk(a,b,r,col='#c9b48a',m=None):return tube([a,V(a).lerp(V(b),.5),b],r,6,col,m or mat('boneb',None,rough=.4,coat=.3),taper=lambda t:1-.94*t)
def vigil():
    "Four stilts and a hanging lamp. Three metres up, something small is thinking."
    P=[];c='#23211e';M=CHI()
    for i in range(4):
        a=PI/4+i*PI/2;q=V((C(a),S(a),0));bent(P,[q*.07+V((0,0,2.55)),q*.52+V((0,0,3.05)),q*.62+V((0,0,1.7)),q*.40+V((0,0,.85)),q*.72],[.038,.026,.020,.018,.006],c,M,6,7)
        for z,r in((3.0,.52),(1.68,.62)):P.append(ico(.045,1,'#6d5a34',GOLD(),q*r+V((0,0,z))))
    b=Clay(.05);b.ell((0,0,2.55),(.17,.17,.13),c).cap((0,0,2.48),(0,0,2.25),.08,.05,c);P.append(b.mesh(400,60,M));P.append(ico(.23,2,'#ffd890',mat('sac','#e8b060',rough=.2,trans=.6,ior=1.1,emit='#ff9a30',es=.9),(0,0,2.02),(.8,.8,1.15)));P.append(ico(.085,1,'#ffe8b0',glow('#ffb040',9),(0,0,2.0)))
    for i in range(9):a=i*2*PI/9;bent(P,[(C(a)*.11,S(a)*.11,1.86),(C(a)*.17,S(a)*.17,1.55),(C(a+.5)*.12,S(a+.5)*.12,1.2+.03*i)],[.012,.008,.003],'#8a5a30',WET(),5,4)
    for i in range(5):a=-PI/2+(i-2)*.42;P.append(orb((C(a)*.165,S(a)*.165,2.57),.030,'#000'))
    return P
def codex():
    "Six slabs of stone that open like a book. The light between them is the person."
    P=[];g=random.Random(5);M=mat('slab',None,rough=.55,bump=.35,bscale=9)
    for i in range(6):
        t=(i-2.5)/2.5;a=t*.62;x=t*.52;h=1.15-.20*abs(t);z=1.42;R_=Euler((0,.06*t,-a)).to_matrix();pts=[];
        for u,v in((-1,-.85),(-.5,-1),(.8,-.95),(1,-.4),(.95,.7),(.4,1),(-.6,.95),(-1,.4)):
            for w in(-.035,.035):pts.append(R_@V((w,u*.36+.0,v*h))+V((x,.12*abs(t),z)))
        P.append(hull(pts,['#3f4348','#4a4d50','#35393e'][i%3],M,.014));k=[]
        for j in range(9):
            y0=g.uniform(-.24,.24);z0=lerp(-h*.75,h*.75,j/8);q=R_@V((.0375 if t<0 else -.0375,y0,z0))+V((x,.12*abs(t),z));P.append(box(.004,g.uniform(.05,.20),.018,loc=q,rot=(0,.06*t,-a),m=glow('#66e0c0',4),bev=0))
    P.append(box(.05,.05,1.7,loc=(0,.05,1.42),m=glow('#8affdc',7),bev=0));P.append(point((0,-.05,1.45),10,'#7affd8',.2))
    for i in range(10):a=i*.63;r=.55+.1*(i%3);P.append(ico(.035+.02*(i%3),0,'#4a4d50',M,(C(a)*r,S(a)*r*.7,.28+.05*((i*3)%5)),noise_=.3))
    return P
def coil():
    "Four metres of muscle, stacked. The head opens in four and there is another one inside."
    P=[];M=WET(.05);pts=[(C(a)*(.62-.028*i),S(a)*(.62-.028*i),.17+.040*i) for i,a in enumerate(np.linspace(0,4*PI,15))]+[(.12,.10,.98),(.02,.22,1.35),(.0,.16,1.75),(0,-.04,2.02),(0,-.22,2.12)]
    cc=bent(P,pts,[.02,.10,.16,.19,.19,.18,.15,.12,.10,.12],lambda i,j:'#c9b890' if j in(0,1) else '#2f2a3a' if (i//4)%2 else '#4a2f4a',M,12,4)
    h=V((0,-.22,2.12))
    for i in range(4):
        a=PI/4+i*PI/2;u=V((C(a),0,S(a)));t=V((-S(a),0,C(a)));P.append(hull([h+u*.03+t*.08,h+u*.03-t*.08,h+u*.17+t*.10+V((0,-.12,0)),h+u*.17-t*.10+V((0,-.12,0)),h+u*.27+t*.03+V((0,-.30,0)),h+u*.27-t*.03+V((0,-.30,0)),h+u*.31+V((0,-.40,0)),h+u*.21+V((0,-.14,0))],'#4a2f4a' if i%2 else '#5c3a52',M,.01))
        for k in range(4):P.append(spk(h+u*(.14+.035*k)+V((0,-.14-.055*k,0)),h+u*(.07+.035*k)+V((0,-.20-.055*k,0)),.014,'#e8dcc0'))
    P.append(ico(.095,2,'#a03a4a',M,h+V((0,-.10,0)),(1,1.3,1)));P.append(orb(h+V((0,-.205,0)),.05,'#e0c040'));P.append(orb(h+V((0,-.245,0)),.022,'#000',sc=(.45,.6,1.6)))
    for i in(20,23,26):P.append(_ring(cc[i*2 if i*2<len(cc) else -9],.165,.018,(.2,.1,0),'#a8762c',GOLD()))
    for s in(1,-1):bent(P,[(s*.10,.16,1.62),(s*.36,-.02,1.50),(s*.26,-.34,1.62)],[.035,.026,.014],'#4a2f4a',M,6,5);[bent(P,[(s*.26,-.34,1.62),(s*(.20+.06*k),-.45,1.68),(s*(.22+.05*k),-.54,1.60)],[.013,.010,.003],'#c9b890',M,5,3) for k in range(3)]
    return P
def hive():
    "One citizen, nine thousand bodies. The tower walks, and the small ones do the talking."
    P=[];M=DRY(.3);b=Clay(.10);b.chain([(0,.04,.55),(.05,0,1.05),(-.02,.02,1.45)],[.36,.34,.30],'#4a3a2a').chain([(-.02,.02,1.4),(-.34,.05,1.75),(-.44,.0,2.25)],[.24,.17,.07],'#4a3a2a').chain([(.02,.02,1.4),(.10,-.06,1.95),(.02,-.10,2.55)],[.24,.17,.06],'#5a4630').chain([(.02,.02,1.3),(.40,.08,1.55),(.55,.10,1.95)],[.22,.14,.06],'#4a3a2a')
    for i in range(5):a=i*2*PI/5+.3;b.chain([(C(a)*.22,S(a)*.22,.55),(C(a)*.46,S(a)*.44,.34),(C(a)*.42,S(a)*.42,.02)],[.12,.075,.05],'#5a4326')
    g=random.Random(7);H=[]
    for i in range(46):
        a=g.uniform(0,2*PI);z=g.uniform(.7,2.0);r=np.interp(z,[.55,1.05,1.45,1.7],[.37,.36,.34,.32]);z=min(z,1.62);H.append((C(a)*r+.02,S(a)*r+.02,z));b.ell(H[-1],(.042,.042,.042),'#1a0f06',cut=True,k=.012)
    P.append(b.mesh(3200,140,M));mm=glow('#ffb020',3.5)
    for i,p in enumerate(H):
        if i%2==0:P.append(ico(.020,1,'#ffb020',mm,V(p)*1.0-V((p[0]*.10,p[1]*.10,0))))
    for i in range(60):
        a=g.uniform(0,2*PI);r=g.uniform(.38,.95);z=g.uniform(.6,2.5);p=V((C(a)*r,S(a)*r,z));w=a+1.57;P.append(hull([p+V((C(w)*.035,S(w)*.035,0)),p-V((C(w)*.035,S(w)*.035,0)),p+V((0,0,.012)),p-V((0,0,.012)),p+V((C(a)*.012,S(a)*.012,0))],'#2a1a0a',CHI(),0));k=len(P)
        P.append(obj('wing',[p,p+V((C(a)*.05,S(a)*.05,.03)),p+V((C(a)*.04,S(a)*.04,.05)),p+V((-C(a)*.05,-S(a)*.05,.03)),p+V((-C(a)*.04,-S(a)*.04,.05))],[(0,1,2),(0,3,4)],mat('wing','#e8d8b0',rough=.2,alpha=.5)))
    P.append(_ring((0,.03,.82),.37,.03,(.05,0,0),'#46525c',STEEL()));return P
def bellow():
    "All lung. It breathes for ten minutes, then says one word."
    P=[];rg=[];n=20
    for i,t in enumerate(np.linspace(0,1,17)):
        r=(.62*S(PI*(t*.86+.08))**.7)*(1.0 if i%2 else .84);rg.append([(r*C(a),r*.92*S(a),.72+1.25*t+.05*C(a)) for a in np.linspace(0,2*PI,n,endpoint=False)])
    P.append(loft(rg,lambda i,j:'#a89a8c' if i%2 else '#6a4a4a',WET(.2)))
    for i in range(4):a=PI/4+i*PI/2;bent(P,[(C(a)*.35,S(a)*.33,.85),(C(a)*.80,S(a)*.74,.95),(C(a)*.86,S(a)*.80,.35),(C(a)*.70,S(a)*.64,.0)],[.075,.055,.04,.012],'#3a2c2c',CHI(),7,5)
    for i in range(7):a=i*2*PI/7;bent(P,[(C(a)*.16,S(a)*.15,1.92),(C(a)*.26,S(a)*.24,2.20),(C(a)*.36,S(a)*.34-.02,2.36+.04*(i%3))],[.055,.05,.075],'#8a6a62',WET(),8,5,cap=False);P.append(orb((C(a)*.36,S(a)*.34-.02,2.35+.04*(i%3)),.045,'#120808'))
    for i in range(3):x=(i-1)*.22;P.append(orb((x,-.55+.05*abs(i-1),1.55),.05,'#0a0a0a'));P.append(ico(.028,2,'#fff',glow('#c8f0ff',2.5),(x,-.592+.05*abs(i-1),1.55),(1.6,.3,.35)))
    for z in(1.10,1.74):P.append(_ring((0,0,z),.60,.018,(0,0,0),'#5c6a74',STEEL(),n=30))
    P.append(box(.26,.10,.18,'#2a3238',(0,-.62,1.10),m=STEEL(),bev=.01));P.append(box(.16,.01,.05,loc=(0,-.676,1.12),m=glow('#ff8a3a',5),bev=0));return P
def reef():
    "It grew here. It has been in the same seat for four hundred years."
    P=[];g=random.Random(11);M=mat('coral',None,rough=.65,bump=.4,bscale=40);tips=[]
    def grow(p,d,r,n):
        q=p+d*g.uniform(.22,.34)*(1 if n>1 else .8);P.append(tube([p,p.lerp(q,.5)+V((g.gauss(0,.02),g.gauss(0,.02),0)),q],r,7,'#8a3a3c' if n>3 else '#b0604a' if n>1 else '#e0a878',M,taper=lambda t:1-.28*t))
        if n==0:tips.append(q);return
        for k in range(2 if n<4 else 3):grow(q,(d+V((g.gauss(0,.55),g.gauss(0,.45),g.uniform(0,.35)))).normalized(),r*.70,n-1)
    grow(V((0,0,.25)),V((0,0,1)),.15,4)
    for i in range(8):a=i*2*PI/8;bent(P,[(0,0,.35),(C(a)*.30,S(a)*.30,.16),(C(a+.2)*.62,S(a+.2)*.62,.01)],[.12,.07,.015],'#6a2a30',M,7,4)
    for i,t in enumerate(tips):P.append(orb(t,.030,'#e8f0c0',g=('#c8ff70',3.2) if i%3==0 else None) if i%2==0 else orb(t,.036,'#0a0a0a'))
    P.append(_ring((0,0,.42),.21,.03,(.08,.05,0),'#9a7a3a',GOLD()));return P
def cleft():
    "A hunter that learned to talk. The head splits from the crown down to the throat."
    P=[];c='#4d5148';d='#24261f';b=Clay(.07);b.ell((0,.38,1.12),(.26,.62,.27),c).ell((0,-.12,1.24),(.24,.28,.30),c).chain([(0,-.22,1.38),(0,-.42,1.68),(0,-.52,1.86)],[.17,.12,.11],c)
    for s in(1,-1):
        b.chain([(s*.20,-.14,1.16),(s*.27,-.02,.66),(s*.25,-.20,.05)],[.12,.060,.045],c).chain([(s*.18,.74,1.08),(s*.27,.56,.68),(s*.25,.92,.40),(s*.25,.76,.04)],[.14,.08,.05,.042],c).cap((s*.25,-.20,.05),(s*.26,-.36,.025),.045,.02,d).cap((s*.25,.76,.04),(s*.26,.60,.025),.042,.02,d)
        b.cap((s*.085,-.52,1.80),(s*.17,-.80,2.02),.085,.050,c,k=.05).cap((s*.17,-.80,2.02),(s*.10,-1.02,1.82),.050,.022,c,k=.04)
    bent(P,[(0,.95,1.15),(0,1.3,1.12),(.06,1.65,.80),(.10,1.9,.86)],[.10,.06,.035,.008],d,WET(.1),7,5);P.append(b.mesh(2300,140,WET(.25)))
    for s in(1,-1):
        for k in range(7):t=k/6;p=V((s*lerp(.10,.155,min(1,t*2)),-.58-.40*t,1.86+.12*S(t*PI)-.04*t));P.append(spk(p,p+V((-s*.075,-.02,-.015)),.013,'#e2d6b8'))
        for k in range(4):P.append(orb((s*(.155+.012*k),-.60-.075*k,1.95+.028*k-.012*k*k),.024-.003*k,g=('#e8e070',2.6)))
    P.append(ico(.055,2,'#8a2a30',WET(),(0,-.66,1.80),(1,1.6,.8)));A=STEEL()
    for k in range(6):y=-.02+.17*k;P.append(hull([(x*w,y+dy,1.36+h) for x,w,h,dy in((-1,.24,-.05,0),(1,.24,-.05,0),(-1,.14,.06,0),(1,.14,.06,0),(-1,.24,-.05,.15),(1,.24,-.05,.15),(-1,.14,.07,.15),(1,.14,.07,.15),(0,0,.17,.17))],'#3a4148' if k%2 else '#59636c',A,.008))
    P.append(_ring((0,-.42,1.66),.135,.028,(.65,0,0),'#3a4148',A));P.append(box(.12,.07,.09,'#59636c',(0,-.585,1.585),(.6,0,0),m=A,bev=.008));P.append(box(.07,.01,.02,loc=(0,-.628,1.605),rot=(.6,0,0),m=glow('#ffb040',6),bev=0));return P
def drift():
    "It never lands. It never stops looking down."
    P=[];nx,ny=19,13;g=[]
    for v in np.linspace(-1,1,ny):g.append([V((u*1.15*(1-.32*abs(v)**2),v*.62+.24*u*u,2.35+.34*u*u-.13*(1-u*u)*(1-v*v)+.05*S(u*5))) for u in np.linspace(-1,1,nx)])
    o=loft(g,lambda i,j:'#1c2430' if (i+j)%2 else '#2b3442',WET(.2),cap=False,close=False);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.045;P.append(o);b=Clay(.08);b.ell((0,0,2.30),(.24,.42,.15),'#3a4658').ell((0,-.36,2.26),(.14,.16,.09),'#3a4658');P.append(b.mesh(600,80,WET(.2)))
    for i in range(7):a=PI+i*PI/6;P.append(orb((C(a)*.12,-.42+S(a)*.09,2.21),.026,'#000'));
    P.append(ico(.060,2,'#80e8ff',glow('#40c8ff',5),(0,-.05,2.15),(1,2,.4)));C_=CLOTH()
    for i in range(13):
        a=i*2*PI/13;x,y=C(a)*.20,S(a)*.34;L=1.2+.45*abs(S(i*1.7));w=.022;pts=curve([(x,y,2.2),(x*1.5+.05*S(i),y*1.3,1.8),(x*1.2,y*1.5+.06*S(i*2),1.4),(x*1.7,y*1.4,2.2-L)],6);n=len(pts);P.append(loft([[p+V((w*(1-.7*k/n)*C(a+k*.09),w*(1-.7*k/n)*S(a+k*.09),0)),p-V((w*(1-.7*k/n)*C(a+k*.09),w*(1-.7*k/n)*S(a+k*.09),0))] for k,p in enumerate(pts)],lambda i_,j,i=i:'#5a7a8a' if i%2 else '#a86a5a',WET(),cap=False,close=False));P[-1].modifiers.new('s','SOLIDIFY').thickness=.006
        if i%3==0:P.append(orb(pts[-1],.022,g=('#40c8ff',4)))
    return P
BUILD=('bruul','hask','orn','pall','morrow','annul','yoke','sprawl','vigil','codex','coil','hive','bellow','reef','cleft','drift')
