"""Score, sound effects and mix for part 1. Run tools/voice first, then: python3 audio.py"""
import os,sys;D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,"../../../tools"))
from sound import *
p=Part(D);L,E,W,m,f=p.L,p.E,p.W,p.m,p.f
# --- score. C minor, slow, a rolling low pulse that only arrives once humans get hold of the bones
B=60/76;CH=[(36,[48,55,60,63,67]),(32,[44,51,56,60,63]),(39,[46,51,55,58,63]),(31,[43,50,55,58,62])]
SAD=(E["b1"]+.1,L["b5"]-.2);END0=E["f4"]-.05
quiet=[(.0,W("a1",7)-.1),(E["b2"]-.1,L["b3"]-.1),(W("d1",12)-.1,L["d2"]+.1),(L["c4"]-.2,W("c4",9)-.2),(L["e2"]-.1,E["e2"]+.6),(END0,p.end)]
Q=lambda t:any(a<=t<b for a,b in quiet)
def lv(t):
    for a,v in[(L["f1"],1.),(W("e3",12),.55),(L["e1"],.4),(L["d3"],.85),(L["d1"],.35),(L["c3"],.3),(W("c2",7),1.),(L["c1"],.5),(SAD[1],.45),(SAD[0],0),(L["b1"],.15),(L["a4"],.2),(L["a3"],.6),(L["a2"],.35)]:
        if t>=a:return v
    return .3
PAT=[0,2,4,1,3,2,4,1,0,3,4,2,1,3,2,4];t=0;bar=0;mel=[(0,75),(2,74),(3,72),(4,67),(7,68),(8,70),(10,75),(12,74),(14,67)]
while t<END0:
    r,c=CH[bar%4];v=lv(t+.2)
    if not Q(t+.4):
        m(pad(c[:3],4*B+1.3),t,.05)
        if v>0:m(bass(r,4*B),t,.13*v+.03)
        else:m(choir([x+12 for x in c[1:4]],4*B),t,.018)
    for i in range(16):
        u=t+i*B/4
        if v and not Q(u) and u<END0:m(pluck(c[PAT[i]]+(12 if (i*5+bar)%7==0 else 0),600+1900*v*(.5+.5*np.sin(bar*.8+i*.2))),u,.07*v,.5*np.sin(i*1.7))
        if v>.8 and i%4==0 and not Q(u):m(step(),u,.3*v)
    for b,n in mel:
        if (bar%4)*4<=b<(bar%4)*4+4 and not Q(t+(b%4)*B):m(bell(n),t+(b%4)*B,.05 if v else .075,.2)
    t+=4*B;bar+=1
# --- effects, in story order
for i in range(9):f(beam(),i*.21,.16,(-1)**i*.5);
for i in range(5):f(boom(1.6,46+i*3),.1+i*.36,.3,(i-2)*.3)
f(whoosh(.7),W("a1",7)-.5,.25)
for i in range(9):f(tick(3300+300*(i%3)),W("a1",7)+i*.13,.04)
f(whoosh(2.4,120,900),L["a2"]+.3,.12,-.3)
f(wind(4.8),L["a3"]-.1,.10);[f(clank(190+20*(i%2)),L["a3"]+.4+i*.62,.05) for i in range(3)]
w=W("a3",6)-.1;[f(boom(1.8,38+7*(i%3)),w+i*.42,.4,(-1)**i*.5) for i in range(6)]
f(engine(2.6),L["a4"]-.1,.18);f(wind(3),W("a4",7)-.5,.05)
[f(tick(2300+200*i),L["b1"]+1.4+i*.17,.03) for i in range(7)]
f(heart(),L["b2"]-.1,.45);f(heart(),E["b2"]-.3,.25)
f(crackle(L["b4"]-L["b3"]),L["b3"]-.15,.09)
f(wind(L["b5"]-L["b4"]+4),L["b4"]-.2,.11)
s0=W("b4",15)-.1;s1=E["b4"]+.1
for i in range(9):f(clank(520+25*i)[:9000]*np.exp(-np.arange(9000)/1500),s0+(s1-s0)*i/9.6,.13)
f(engine(3.4,46),W("b5",1)-.1,.24)
r0=W("b5",8)-.1;f(hum(L["c1"]+1.9-r0,88)*.6+0,r0,.05);[f(servo(.35,360+60*(i%3)),r0+.5+i*.62,.05,.2) for i in range(5)]
f(braam(24,2.4),r0,.13);f(tick(1900),W("c1",2)+.1+.6,.3);f(whoosh(.35,1200,5000),W("c1",2)+.65,.16)
f(cheer(L["c3"]-W("c2",7)+.1),W("c2",7)-.12,.17);f(flt(cheer(E["c3"]-L["c3"]-.6),420),L["c3"]-.15,.12)
f(braam(27,3),W("c4",9)-.2,.17)
f(hum(L["d2"]-L["d1"],100),L["d1"]-.1,.012)
z=W("d1",7)+.05;z=z+.72*(L["d2"]-.25-z);f(zap(),z,.22);on=L["d2"]+.12
for d in(0,.2,.36):f(tick(1500),on+d,.25);f(zap(.12),on+d,.1)
f(hum(3.4,120),on+.36,.035);f(bell(84),on+.4,.09)
c=W("d3",5)+.1;f(riser(2.4),c-1.2,.1);[f(step()*1.0,c+.2+i*.19,.35+.02*i) for i in range(11)];f(hum(2.6,60,.4),c,.06)
f(whoosh(1.8,200,3500),L["d4"]+.1,.2);n=W("d4",7)-.1;f(boom(),n,.3);[f(bell(72+[0,3,7,12,15][i%5],1.2),n+i*.12,.03,(-1)**i*.6) for i in range(8)]
f(clank(120),L["e2"]-.15,.05);f(heart(),E["e2"]+.05,.35)
f(scribble(1.3),L["e3"]+.3,.03,.4);f(braam(25,3.4),W("e3",12)-.3,.24)
h=E["e3"]+.12;[f(step()+.4*np.pad(clank(150)[:6000],(0,int(.35*SR)))[:int(.35*SR)],h+i*.45,.7) for i in range(4)];f(engine(2,34),h,.12)
d=L["f1"]-.3;f(hum(2.2,41,.2),d,.18);f(clank(95),d+.1,.3);f(flt(noise(2),260)*env(2*SR,.2,.4),d+.1,.25)
g=L["f2"]-.12;f(braam(24,4),W("f2",5)-.1,.36);f(boom(3,36),W("f2",5)-.1,.45)
for i in range(16):f(clank([210,260,330,180][i%4]),g+.3+i*.53,.075,(-1)**i*.6)
for a,q in((g+.2,1.2),(E["f2"]+.5,1.4),(E["f2"]+2.35,L["f3"]-E["f2"]-2.5),(L["f3"]+.4,1.5)):f(weld(q),a,.06,.3)
f(servo(1.6,150),E["f2"]+.6,.05)
f(braam(23,3),L["f4"]+.15,.2)
# --- the ending: sound drains out, the machine wakes, cut to black
z=L["f5"]-.3;C=p.end-1.15
f(hum(C-z,41,1.35),z,.17);f(hum(C-z,61.5,1.35),z,.08);f(riser(C-E["f5"]-.1,31),E["f5"]+.1,.36)
for i in range(3):f(boom(1.2,44),z+.15+i*.5,.35);f(clank(120),z+.15+i*.5,.12)
k=z+1.4;st=.95
while k<C-.2:f(heart(),k,.6);k+=st;st=max(.36,st*.86)
for i in range(9):f(clank(150+22*i)*.7+0,E["f5"]+.35+i*.3,.12+.012*i,(-1)**i*.4)
f(boom(1.6,30),C,.9);f(braam(19,1.6),C,.3)
p.mix(cut=C+.12)
