"""races.py - the peoples of the Long Table. Each function builds one figure at the origin facing -Y and returns its parts."""
from sb import *
import sb
def eye(c,r,iris='#0a0a0c',sc=(1,1,1),rot=(0,0,0),ring=None,look=(0,-1,0)):
    o=[ico(r,4,iris,mat('eye',None,rough=.04,coat=1),loc=c,sc=sc,rot=rot,jit=0,smooth=True)];return o
def robe_mesh(rings,n=56,rows=46,skip=None):
    "rings: [(z,rx,ry,cy)] top to bottom, resampled into an even grid"
    zs=[r[0] for r in rings];T=np.linspace(zs[0],zs[-1],rows);out=[]
    for z in T:
        a=[np.interp(-z,[-q for q in zs],[r[k] for r in rings]) for k in(1,2,3)];out.append([(a[0]*C(2*PI*j/n),a[2]+a[1]*S(2*PI*j/n),z) for j in range(n)])
    return out
def sleeve(pts,rs,n=20,m=18,col='#445',ma=None):
    P=curve(pts,8);k=len(P);idx=np.linspace(0,k-1,m);Q=[P[int(round(i))] for i in idx];rr=np.interp(np.linspace(0,1,m),np.linspace(0,1,len(rs)),rs);rings=[];x=None
    for i,p in enumerate(Q):
        d=(Q[min(i+1,m-1)]-Q[max(i-1,0)]).normalized();x=x or d.orthogonal().normalized();x=(x-d*x.dot(d)).normalized();y=d.cross(x);rings.append([p+x*(rr[i]*C(2*PI*j/n))+y*(rr[i]*S(2*PI*j/n)) for j in range(n)])
    return loft(rings,col,ma,cap=False)
CLOTH=lambda:mat('cloth',None,rough=.85,sheen=.35,bump=.25,bscale=160)
GOLD=lambda:mat('gold',None,rough=.32,metal=1)
def hand(cl,w,dirv,palm,L=.16,n=3,r=.014,col='#888',spread=.35,curl=.5,thumb=1,k=.012):
    "fingers from a wrist. dirv: pointing direction, palm: palm normal"
    w,d,p=V(w),V(dirv).normalized(),V(palm).normalized();s=d.cross(p).normalized();b=w+d*L*.45;cl.cap(w,b,r*1.7,r*2.1,col,k=.02)
    for i in range(n):
        t=(i-(n-1)/2)/max(1,(n-1)/2);a=b+s*t*r*2.1;q=(d+s*t*spread*.5).normalized();j1=a+q*L*.42;q2=(q+p*curl*.7).normalized();j2=j1+q2*L*.36;q3=(q2+p*curl*.8).normalized();j3=j2+q3*L*.27;cl.cap(a,j1,r*1.02,r*.92,col,k=k).cap(j1,j2,r*.95,r*.8,col,k=k).cap(j2,j3,r*.82,r*.5,col,k=k)
    for sgn in([1,-1][:thumb]):
        a=w+d*L*.2+s*sgn*r*1.6;j=a+(d*.6+s*sgn*.8+p*.5).normalized()*L*.32;cl.cap(a,j,r,r*.85,col,k=k).cap(j,j+(d+p*.5).normalized()*L*.26,r*.85,r*.5,col,k=k)
def oorin(pose='stand',skin='#6f6a96',robe='#27396a',mantle='#141b38',lining='#9a3c18',trim='#c79a4a',frames=46,wind=None,look=0,lens=True,seed=1,age=0):
    """The watchers: tall, long-headed, huge dark eyes, layered observation robes."""
    dk='#4d4874';P=[];z=2.02
    # hands
    if pose=='tablet':H=[((.22,-.42,1.40),(-.25,-.6,.35),(-.3,.2,.95)),((-.25,-.36,1.30),(.55,-.7,.1),(.2,.3,.9))];EL=[(.40,-.06,1.26),(-.40,-.02,1.22)]
    else:H=[((.30,-.36,1.13),(-.45,-.85,-.1),(-.4,.2,-.9)),((-.42,-.44,1.42),(-.2,-.85,.5),(.2,-.5,-.8))];EL=[(.40,.02,1.18),(-.44,-.05,1.24)]
    b=Clay(.05);b.cap((0,.03,1.02),(0,.02,1.62),.135,.165,skin).ell((0,.02,1.66),(.21,.115,.09),skin).cap((0,.02,.95),(0,.03,1.1),.14,.13,skin)
    for i,s in enumerate((1,-1)):sh=(s*.195,.02,1.665);b.chain([sh,EL[i],H[i][0]],[.055,.042,.03],skin)
    for s in(1,-1):b.chain([(s*.085,.02,1.),(s*.10,-.02,.54),(s*.10,.05,.09)],[.085,.06,.045],skin);b.cap((s*.10,.05,.05),(s*.12,-.14,.03),.045,.035,skin)
    body=b.mesh(3000,120)
    n=Clay(.05);n.cap((0,.02,1.66),(0,-.015,1.98),.062,.050,skin)
    h=Clay(.035);hx_=lambda x,y,q:(x,-.03+y,z+q)
    n.ell(hx_(0,.0,.135),(.112,.120,.105),skin).ell(hx_(0,.055,.215),(.112,.140,.120),skin,rot=(-.5,0,0),k=.06).ell(hx_(0,.150,.315),(.078,.105,.085),skin,rot=(-.75,0,0),k=.07).ell(hx_(0,.215,.385),(.045,.065,.05),skin,rot=(-.8,0,0),k=.06)
    n.cap(hx_(0,-.035,.075),hx_(0,-.062,-.012),.088,.036,skin,k=.06).ell(hx_(.066,-.060,.060),(.034,.036,.030),skin,k=.05,sym=True)
    n.cap(hx_(0,-.112,.165),hx_(0,-.122,.066),.012,.010,skin,k=.03).cap(hx_(.012,-.118,.060),hx_(.018,-.112,.062),.0045,.004,dk,k=.006,sym=True)
    n.ell(hx_(.056,-.112,.122),(.045,.034,.056),skin,rot=(0,.42,0),k=.018,sym=True,cut=True)
    n.ell(hx_(0,-.104,.014),(.027,.016,.0030),skin,k=.006,cut=True).ell(hx_(0,-.094,.004),(.022,.012,.007),dk,k=.008)
    for i in range(5):n.ell(hx_(.074-.006*i,.045+.036*i,.262+.027*i),(.013,.016,.013),dk,k=.012,sym=True)
    head=n.mesh(3400,170,name='head')
    P+=[body,head]
    for s in(1,-1):P+=eye(hx_(s*.054,-.088,.121),.050,'#07060c',sc=(.88,.60,1.10),rot=(0,s*.42,s*.38))+[ico(.0065,2,'#ffffff',glow('#ffffff',2),hx_(s*.054+.012,-.121,.138))]
    hc=Clay(.02);[hand(hc,*q,L=.21,n=3,r=.0135,col=skin,curl=.55 if i else .4) for i,q in enumerate(H)];hc.cap(EL[0],H[0][0],.03,.024,skin).cap(EL[1],H[1][0],.03,.024,skin);P.append(hc.mesh(2200,190,name='hands'))
    # clothes
    rb=loft(robe_mesh([(1.70,.21,.135,.02),(1.55,.235,.17,.01),(1.25,.215,.175,.01),(1.12,.205,.17,.01),(.8,.31,.27,.02),(.4,.40,.36,.05),(.03,.50,.47,.08)],60,58),lambda i,j:trim if i>=55 else lining if(j in(44,45,46) and i>16) else robe,CLOTH(),cap=False,jit=.07)
    cloth(rb,lambda c:1 if c.z>1.60 else .96 if 1.09<c.z<1.16 else 0,[body],frames,stiff=14,bend=.35,wind=wind,dist=.014);P.append(tri(rb,.62))
    sl=[]
    for i,s in enumerate((1,-1)):
        e,w=V(EL[i]),V(H[i][0]);w2=w+(e-w).normalized()*.035;q=sleeve([(s*.15,.02,1.675),(s*.24,.02,1.60),e,w2],[.10,.105,.125,.175],24,30,lambda a,j:trim if a>=27 else robe,CLOTH());top=V((s*.17,.02,1.66));cloth(q,lambda c:1 if(c-top).length<.12 else (.55 if (c-w2).length<.19 and c.z>w2.z+.02 else 0),[body],int(frames*.7),stiff=12,bend=.3,wind=wind,dist=.012);sl.append(tri(q,.62))
    P+=sl
    P.append(capelet([body]+sl,1.80,1.34,.088,lambda i,j:trim if i in(18,) else lining if i>18 else mantle,cy=.012,folds=13,amp=.030,gap=.03));P.append(capelet([body,P[-1]],1.812,1.56,.090,lambda i,j:trim if i in(11,) else '#26345f' if i<11 else lining,cy=.012,rows=15,folds=13,amp=.016,gap=.012,seed=2))
    P.append(loft([circ(1.73,.105,14,.10,cy=.01),circ(1.80,.083,14,.082,cy=.01),circ(1.885,.098,14,.095,cy=.015)],lambda i,j:lining if i else mantle,CLOTH(),cap=False));P[-1].modifiers.new('s','SOLIDIFY').thickness=.014
    P.append(loft([circ(1.875,.0995,14,.0965,cy=.015),circ(1.892,.1005,14,.0975,cy=.015)],trim,GOLD(),cap=False));P[-1].modifiers.new('s','SOLIDIFY').thickness=.012
    # belt, brooch, chain of office
    P.append(loft([circ(1.10,.225,22,.19,cy=.01),circ(1.17,.218,22,.185,cy=.01)],lining,CLOTH(),cap=False));P[-1].modifiers.new('s','SOLIDIFY').thickness=.02
    P.append(cyl((0,-.196,1.135),(0,-.226,1.135),.052,.042,6,trim,GOLD(),bev=.004));P.append(ico(.022,2,'#7fe8ff',glow('#5fd8ff',5),(0,-.230,1.135)))
    P.append(cyl((0,-.135,1.752),(0,-.158,1.745),.034,.026,6,trim,GOLD(),bev=.003));P.append(ico(.014,2,'#7fe8ff',glow('#5fd8ff',5),(0,-.161,1.744)))
    if lens:
        c=V(hx_(-.056,-.138,.121));P.append(cyl(c+V((0,.02,0)),c+V((-.004,-.014,0)),.056,.052,12,trim,GOLD(),cap=False));P[-1].modifiers.new('s','SOLIDIFY').thickness=.007;P.append(cyl(c+V((-.002,-.006,0)),c+V((-.002,-.009,0)),.051,.051,16,'#7fe0ff',mat('lens','#8fe6ff',rough=.05,alpha=.13,emit='#4fc8ff',es=.25)));P.append(tube(curve([c+V((-.045,.012,.01)),(-.115,-.05,z+.15),(-.112,.05,z+.17)],6),.006,6,trim,GOLD()))
    if pose=='tablet':
        g=mat('screen','#0a1a26',rough=.15);t=put([box(.34,.46,.022,'#2a3140',m=mat('slate',None,rough=.4,metal=.6),bev=.008),box(.30,.42,.004,'#0a1a26',loc=(0,0,.0125),m=g,bev=0)]+glyphs(.27,.38,(0,0,.0165)),(0.03,-.52,1.40),(.62,0,0));P.append(t)
    return P
def glyphs(w,h,loc,col='#8ff0ff',nx=5,ny=7,seed=2,fill=.8):
    g=random.Random(seed);o=[];m=glow(col,4);vs=[];fs=[]
    def stroke(a,b,t):
        a,b=V(a),V(b);d=(b-a).normalized();n=V((-d.y,d.x,0))*t;k=len(vs);vs.extend([a+n,a-n,b-n,b+n]);fs.append((k,k+1,k+2,k+3))
    for i in range(int(nx*ny*fill)):
        cx=(i%nx-(nx-1)/2)*w/nx;cy=((ny-1)/2-i//nx)*h/ny;r=min(w/nx,h/ny)*.33;a0=g.random()*6;k=g.randint(3,5)
        pts=[(cx+r*C(a0+q*.9),cy+r*S(a0+q*.9),0) for q in range(k)];[stroke(pts[q],pts[q+1],r*.13) for q in range(k-1)]
        if g.random()<.7:stroke((cx-r*.5,cy-r*.2,0),(cx+r*.4,cy+r*.3,0),r*.13)
    q=obj('glyphs',vs,fs,m);q.location=loc;return[q]
def skarn(weapon=True,cape=True,skin='#5a2020',plate='#33353f',trim='#c9882f',cloak='#5c1218',stance=0,frames=50,wind=((.9,.5,.05),260,3),seed=1):
    """The warrior empire: four crab-strong legs, two arms, layered armour, four eyes."""
    P=[];dk='#260f12';A=mat('armor',None,rough=.36,metal=.85,wear=.3,vary=.06);T=mat('brass',None,rough=.28,metal=1,wear=.3);SK=mat('hide',None,rough=.5,sss=.05,coat=.12,bump=.06,bscale=45)
    b=Clay(.07);b.ell((0,.52,1.24),(.40,.80,.35),skin).ell((0,-.06,1.25),(.36,.36,.36),skin).ell((0,1.08,1.26),(.37,.36,.36),skin).cap((0,-.10,1.35),(0,-.20,1.80),.27,.27,skin,k=.14).ell((0,-.20,1.98),(.38,.24,.24),skin,k=.1).ell((0,-.30,1.22),(.24,.18,.26),skin,k=.10)
    # four true horse legs: straight in front, hocked behind, with split hooves
    feet=[]
    for s in(1,-1):
        for hp,kn,an,ft,r0 in(((s*.25,-.14,1.16),(s*.29,-.24,.72),(s*.28,-.15+.03*s,.22),(s*.28,-.25+.03*s,.06),.17),((s*.25,1.12,1.18),(s*.31,.95,.84),(s*.29,1.24-.05*s,.24),(s*.29,1.13-.05*s,.06),.22)):
            back=hp[1]>1;b.chain([hp,kn],[r0,.115 if not back else .13],skin)
            if back:hk=(s*.30,1.34-.05*s,.56);b.chain([kn,hk,an],[.13,.085,.062],skin,k=.04).ell(hk,(.075,.10,.095),dk,k=.03);kk=hk
            else:b.ell(kn,(.10,.105,.12),dk,k=.03).chain([kn,an],[.09,.060],skin,k=.03);kk=kn
            b.ell(an,(.075,.08,.08),dk,k=.03).cap(an,ft,.062,.085,dk,k=.03)
            for q in(-1,1):b.cap((ft[0]+q*.035,ft[1]+.01,.085),(ft[0]+q*.045,ft[1]-.075,.035),.055,.040,'#17110f',k=.012)
            feet.append((V(kk),V(an),s,V(hp),V(kn)))
    # tail
    tl=curve([(0,1.40,1.38),(0,1.66,1.30),(.05,1.80,.95),(.02,1.78,.62)],4);b.chain(tl,[lerp(.075,.028,i/len(tl)) for i in range(len(tl)+1)],dk,k=.03)
    sh=[(.42,-.18,2.08),(-.42,-.18,2.08)];el=[(.66,-.30,1.66),(-.68,-.20,1.70)];wr=[(.60,-.66,1.60),(-.56,-.60,1.52)]
    for i in(0,1):b.ell(sh[i],(.17,.17,.17),skin).chain([sh[i],el[i],wr[i]],[.14,.105,.085],skin).ell((V(sh[i])+V(el[i]))/2,(.125,.13,.16),skin,k=.05).ell(V(el[i]).lerp(V(wr[i]),.35),(.115,.13,.115),skin,k=.05)
    b.cap((0,-.20,2.14),(0,-.36,2.36),.15,.13,skin,k=.09);body=b.mesh(3000,150,SK);P.append(body)
    # head
    hz=2.44;n=Clay(.045);n.ell((0,-.40,hz),(.155,.20,.155),skin).ell((0,-.30,hz+.10),(.13,.17,.11),dk).cap((0,-.50,hz-.05),(0,-.63,hz-.10),.105,.075,skin).cap((.085,-.52,hz+.08),(.02,-.60,hz+.02),.030,.026,dk,sym=True,k=.03).cap((.12,-.40,hz-.08),(.07,-.60,hz-.17),.045,.035,skin,sym=True,k=.04)
    n.ell((.082,-.575,hz+.022),(.040,.03,.020),skin,rot=(0,-.4,0),sym=True,cut=True,k=.012).ell((.135,-.50,hz+.055),(.03,.035,.017),skin,rot=(0,-.4,0),sym=True,cut=True,k=.012).ell((0,-.68,hz-.115),(.06,.06,.007),skin,cut=True,k=.01)
    for s in(1,-1):n.cap((s*.055,-.665,hz-.10),(s*.052,-.735,hz-.215),.024,.007,'#e2d3b4',k=.012).cap((s*.10,-.60,hz-.13),(s*.125,-.685,hz-.235),.020,.006,'#e2d3b4',k=.012)
    P.append(n.mesh(1500,130,SK,name='shead'));E=glow('#ff4a00',2.4)
    for s in(1,-1):P+=[ico(.026,2,'#ff9a2a',E,(s*.080,-.572,hz+.020),(1.25,.7,.6),rot=(0,s*-.4,0)),ico(.019,2,'#ff9a2a',E,(s*.133,-.497,hz+.053),(1.2,.8,.6),rot=(0,s*-.4,0))]
    # horns
    for s in(1,-1):P.append(tube(curve([(s*.10,-.34,hz+.12),(s*.24,-.30,hz+.25),(s*.31,-.38,hz+.42),(s*.25,-.52,hz+.55)],6),.056,8,lambda i,j:'#d9c49a' if i>11 else '#3a2c26' if i%3 else '#5a463a',mat('horn',None,rough=.35,coat=.2),taper=lambda t:1-.93*t))
    # armour plates
    def shell(pts,c=plate,m=A,bv=.012,**k):P.append(hull(pts,c,m,bv,**k))
    def bent(cx,cz,cy,rx,ry,h,a0,a1,n=7,c=plate,th=.035,m=A,flare=1.1,edge=True):
        ang=[lerp(a0,a1,i/(n-1)) for i in range(n)];r=lambda k,z:[(cx+rx*k*S(a),cy-ry*k*C(a),z) for a in ang];o=loft([r(1,cz+h/2),r((1+flare)/2*1.03,cz),r(flare,cz-h/2)],c,m,cap=False,close=False,jit=.02);q=o.modifiers.new('s','SOLIDIFY');q.thickness=th;q.offset=1;bevel(o,.008);P.append(o)
        if edge:e=loft([r(flare*1.03,cz-h/2+.018),r(flare*1.035,cz-h/2-.012)],trim,T,cap=False,close=False);q=e.modifiers.new('s','SOLIDIFY');q.thickness=th*1.3;q.offset=1;P.append(e)
    bent(0,1.99,-.19,.40,.27,.30,-1.25,1.25,9,flare=1.02);bent(0,1.74,-.19,.34,.27,.22,-1.2,1.2,9,flare=1.05);bent(0,1.55,-.18,.33,.28,.20,-1.2,1.2,9,flare=1.1)
    shell([(-.13,-.50,2.10),(.13,-.50,2.10),(.20,-.49,1.98),(-.20,-.49,1.98),(0,-.55,1.76),(0,-.58,1.95),(0,-.47,2.14)],trim,T);P.append(ico(.052,1,'#ff7a22',glow('#ff3c00',2.2),(0,-.575,1.965),(1,.6,1.35)))
    for s in(1,-1):
        for k in range(3):o=.10*k;c=V((s*(.44+.10*k*.8),-.18,2.20-.15*k));shell([c+V((s*(-.12),-.17,.07)),c+V((s*(-.12),.17,.07)),c+V((s*.10,-.19,.06)),c+V((s*.10,.19,.06)),c+V((s*.20,-.17,-.10)),c+V((s*.20,.17,-.10)),c+V((s*.13,0,.10)),c+V((s*.10,-.16,-.08)),c+V((s*.10,.16,-.08))],plate if k%2==0 else '#454854');P.append(beam(c+V((s*.205,-.17,-.10)),c+V((s*.205,.17,-.10)),.03,.035,trim,T,.006))
        P.append(tube(curve([(s*.50,-.18,2.28),(s*.62,-.20,2.42),(s*.60,-.26,2.58)],5),.042,6,trim,T,taper=lambda t:1-.9*t))
        a,w=V(el[0 if s>0 else 1]),V(wr[0 if s>0 else 1]);d=(w-a).normalized()
        P.append(cyl(a+d*.10,a+d*.32,.165,.130,8,plate,A,bev=.012));P.append(cyl(a+d*.30,a+d*.335,.138,.134,8,trim,T,bev=.006));P.append(tube([a-d*.02+V((0,.05,.02)),a-d*.14+V((s*.03,.10,.05))],.05,6,trim,T,taper=lambda t:1-.9*t))
    # barding along the back and flanks
    for k in range(6):
        y=.06+.225*k;zz=1.24;w=[.44,.455,.46,.455,.45,.42][k];h=.42-.006*k;ang=[lerp(-1.75,1.75,i/12) for i in range(13)];r=lambda q,yy:[(w*q*S(a),yy,zz+h*q*C(a)) for a in ang]
        o=loft([r(1.0,y-.02),r(1.07,y+.13),r(1.12,y+.27)],plate if k%2==0 else '#454854',A,cap=False,close=False);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.028;q.offset=1;bevel(o,.007);P.append(o)
        o=loft([r(1.135,y+.245),r(1.14,y+.278)],trim,T,cap=False,close=False);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.04;q.offset=1;P.append(o);P.append(hull([(-.05,y+.05,zz+h),(.05,y+.05,zz+h),(0,y+.32,zz+h+.24-.025*k),(0,y+.02,zz+h+.06),(0,y+.26,zz+h+.04)],trim,T,.006))
    # chest guard between the front legs
    P.append(hull([(-.27,-.40,1.44),(.27,-.40,1.44),(-.20,-.52,1.24),(.20,-.52,1.24),(0,-.60,1.34),(0,-.54,1.02),(-.24,-.34,1.2),(.24,-.34,1.2)],plate,A,.012));P.append(hull([(-.10,-.56,1.40),(.10,-.56,1.40),(0,-.63,1.34),(0,-.60,1.12)],trim,T,.006))
    for kk,an,s,hp,kn in feet:
        d=an-kk;f=V((0,-1,0));m=[kk+d*.12,kk+d*.86];P.append(hull([m[0]+V((s*.10,-.06,0)),m[0]+V((-s*.09,-.06,0)),m[0]+V((0,-.135,0)),m[1]+V((s*.075,-.05,0)),m[1]+V((-s*.07,-.05,0)),m[1]+V((0,-.115,0)),m[0]+V((s*.11,.05,0)),m[1]+V((s*.08,.04,0))],'#454854',A,.008));P.append(cyl(m[1]-d*.02,m[1]+d*.06,.090,.092,8,trim,T,bev=.005))
        P.append(hull([kn+V(q) for q in((s*.02,-.15,.07),(s*.12,-.08,.06),(-s*.07,-.10,.05),(s*.02,-.14,-.08),(s*.10,-.08,-.07),(s*.03,-.22,.03))],trim,T,.006))
        q=kn-hp;c=hp.lerp(kn,.45);P.append(hull([c+V((s*x,y,z)) for x,y,z in((.13,-.17,.16),(.13,.17,.16),(.17,-.12,.02),(.17,.12,.02),(.10,-.12,-.18),(.10,.12,-.18),(.21,0,.06))],plate,A,.012))
    # hands
    hc=Clay(.02)
    if weapon:
        a=V((.60,-.75,.0));top=V((.66,-.80,3.35));bot=V((.56,-.70,.10));ax=(top-bot).normalized();g=bot+ax*1.52
        P.append(cyl(bot,top,.028,.026,8,'#3a2a24',mat('shaft',None,rough=.5)));hc.cap(wr[0],g+V((.0,.09,0)),.08,.075,dk)
        for i in range(3):z_=g+ax*(.07*(i-1));hc.cap(z_+V((.07,.07,0)),z_+V((.055,-.055,0)),.031,.027,dk,k=.012).cap(z_+V((.055,-.055,0)),z_+V((-.045,-.055,0)),.027,.018,dk,k=.012)
        hc.cap(g+V((-.06,.07,.06)),g+V((-.06,-.05,.05)),.03,.02,dk,k=.012)
        P.append(hull([top+V(q) for q in((-.02,-.12,-.05),(-.02,.12,-.05),(.02,-.12,-.05),(.02,.12,-.05),(0,-.17,.12),(0,.17,.12),(0,0,.62),(.028,0,.1),(-.028,0,.1))],'#9aa3b2',mat('blade',None,rough=.2,metal=1,wear=.3),.004));P.append(cyl(top-ax*.10,top+ax*.02,.055,.05,8,trim,T,bev=.008))
        for s in(1,-1):P.append(hull([top+V(q) for q in((-.018,s*.06,-.10),(.018,s*.06,-.10),(0,s*.30,.02),(0,s*.34,.22),(0,s*.12,.02))],trim,T,.004))
        P.append(box(.008,.02,.40,'#ff7a22',loc=top+V((.03,0,.18)),m=glow('#ff6a18',8),bev=0))
        fl=[[top+V((.02,.04+.16*u,-.14-.55*v)) for u in np.linspace(0,1,10)] for v in np.linspace(0,1,18)];q=loft(fl,cloak,CLOTH(),cap=False,close=False);cloth(q,lambda c:1 if c.z>top.z-.17 else 0,[],30,stiff=8,bend=.1,wind=wind,dist=.01);P.append(tri(q,.7))
    else:hand(hc,wr[0],(-.2,-1,.2),(-.6,.2,-.8),L=.30,n=3,r=.034,col=dk,curl=.5)
    hand(hc,wr[1],(.25,-.85,-.35),(.75,.0,-.6),L=.30,n=3,r=.034,col=dk,curl=.75);P.append(hc.mesh(1700,130,SK,name='shands'))
    tb=[[(lerp(-.13,.13,u)*(1+.35*v),-.655-.04*(1-(2*u-1)**2)-.03*v,1.40-.80*v) for u in np.linspace(0,1,14)] for v in np.linspace(0,1,32)];q=loft(tb,lambda i,j:trim if j in(0,12) or i>=29 else cloak,CLOTH(),cap=False,close=False);cloth(q,lambda c:1 if c.z>1.35 else 0,[body],36,stiff=12,bend=.3,wind=wind,dist=.02,thick=.01);P.append(tri(q,.7))
    if cape:
        px=Clay(.10);px.cap((0,-.12,1.35),(0,-.12,2.10),.37,.40,skin).ell((0,.62,1.24),(.52,.98,.48),skin).ell((0,-.12,2.05),(.60,.26,.22),skin);px=px.mesh(900,60)
        g=[];nx,ny=44,40
        for v in np.linspace(0,1,ny):
            w=lerp(.40,.80,v**.8);z_=lerp(2.19,1.10,min(1,v*1.05));y=lerp(.17,1.78,v**.9);g.append([(w*(2*u-1),y-.16*(abs(2*u-1)**2)*(1-v)+.05*S(u*14)*v,z_+(.42*(1-abs(2*u-1)**2.2))*max(0,v-.06)**.55) for u in np.linspace(0,1,nx)])
        q=loft(g,lambda i,j:trim if j in(0,nx-2) or i>=ny-2 else '#7a1a1e' if (j//5)%2 else cloak,CLOTH(),cap=False,close=False);cloth(q,lambda c:1 if c.y<.24 and c.z>1.95 else 0,[px],frames,stiff=14,bend=.35,wind=wind,dist=.03,thick=.012);P.append(tri(q,.65));bpy.data.objects.remove(px)
        for s in(1,-1):P.append(cyl((s*.34,.12,2.27),(s*.34,-.06,2.30),.075,.055,8,trim,T,bev=.01))
    return P

def drape(rings,col,body,pin,n=56,rows=40,frames=34,stiff=14,bend=.6,wind=None,dist=.02,thick=.012,ratio=.7,ma=None,close=True):
    q=loft(robe_mesh(rings,n,rows),col,ma or CLOTH(),cap=False,jit=.05);cloth(q,pin,body,frames,stiff=stiff,bend=bend,wind=wind,dist=dist,thick=thick);return tri(q,ratio)
def blink_eye(c,r,iris,s=1,pupil=.5,rot=0,lid='#54391c',open_=(.34,.72),tilt=0,down=.0,white='#cfc7ae',iw=.66,lidm=None):
    "wet eye: iris and pupil painted on the ball, with an upper and a lower eyelid. open_: where the lids stop"
    c=V(c);d=V((S(rot),-C(rot),-down)).normalized();q=V((0,0,1)).rotation_difference(d);M=mat('eye',None,rough=.05,coat=1);A=[0,.12,.24,.36,.44]
    ai=math.asin(iw);ap=ai*pupil;an=[.02,ap*.5,ap,ap*1.06,ai*.8,ai*.96,ai*1.06]+list(np.linspace(ai*1.2,2.4,8));rg=[[c+q@V((r*S(t)*C(2*PI*j/24),r*S(t)*S(2*PI*j/24),r*C(t))) for j in range(24)] for t in an];ic=np.array(hx(iris))
    f=lambda i,j:'#030303' if i<2 else tuple(ic*.35) if i==2 else tuple(ic*(1.25 if j%3 else .8)) if i==3 else tuple(ic*.7) if i==4 else '#0c0a08' if i==5 else white
    e=[loft(rg,f,M,cap=True,jit=0)];e[0].data.polygons.foreach_set('use_smooth',[True]*len(e[0].data.polygons));e.append(ico(r*.10,2,'#ffffff',glow('#ffffff',2),c+d*r*.97+V((r*.24,0,r*.24))))
    for sg,h in((1,open_[0]),(-1,open_[1])):
        o=ico(r*1.10,3,lid,lidm or mat('lid',None,rough=.5,coat=.1),c,jit=.03);u=V((S(tilt)*s,0,C(tilt)))*sg;bm=bmesh.new();bm.from_mesh(o.data)
        bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=u*h*r,plane_no=u,clear_inner=True);bm.to_mesh(o.data);bm.free();k=o.modifiers.new('s','SOLIDIFY');k.thickness=r*.10;k.offset=-1;e.append(o)
    return e
def capelet(objs,z0,z1,neck,col,cy=0,rows=22,n=72,folds=11,amp=.035,gap=.022,thick=.012,front=0,flare=.25,seed=1,ma=None,ratio=.8,cx=0,rmax=9):
    """short cape that is measured to rest on whatever is underneath, with folds that open toward the hem"""
    dg=bpy.context.evaluated_depsgraph_get();X=[]
    for o in objs:e=o.evaluated_get(dg);m=e.data;a=np.zeros(len(m.vertices)*3);m.vertices.foreach_get('co',a);X.append(a.reshape(-1,3))
    X=np.concatenate(X);X=X[(X[:,2]<z0+.02)&(X[:,2]>z1-.06)];th=np.arctan2(X[:,1]-cy,X[:,0]-cx);rr=np.minimum(np.hypot(X[:,0]-cx,X[:,1]-cy),rmax);A=2*PI*np.arange(n)/n;R_=np.full((rows,n),neck,float);zs=np.linspace(z0,z1,rows)
    for i,z in enumerate(zs):
        k=np.abs(X[:,2]-z)<max(.03,(z0-z1)/rows*1.2)
        if k.any():
            d=np.abs((th[k][:,None]-A+PI)%(2*PI)-PI)<2.2*PI/n;q=np.where(d,rr[k][:,None],0).max(0);R_[i]=np.maximum(neck+.10*(1-math.exp(-i/2.5)),q+gap)
    R_=np.maximum.accumulate(R_,0);from scipy.ndimage import gaussian_filter1d as gf
    big=R_.copy()
    for _ in range(3):big=np.maximum(gf(big,3.2,axis=1,mode='wrap'),R_)
    R_=gf(gf(big,1.6,axis=1,mode='wrap'),1.0,axis=0);R_[0]=neck;t=np.linspace(0,1,rows)[:,None];ph=seed*1.3;w=S(0);w=np.sin(A*folds+ph+.6*np.sin(A*3+ph))[None];R_=R_*(1+flare*.12*t)+amp*t**1.2*(w+.9)+.0
    zz=zs[:,None]-.02*t*w-.0;g=[[V((cx+R_[i,j]*C(A[j]),cy+R_[i,j]*S(A[j]),zz[i,j])) for j in range(n)] for i in range(rows)];o=loft(g,col,ma or CLOTH(),cap=False,jit=.04)
    if sb.LIVE is not None:p=o.vertex_groups.new(name='pin');p.add(list(range(n*max(3,rows//4))),1,'REPLACE');sb.LIVE.append((o,16,1.6,list(objs),thick,.3,.012));return o
    k=o.modifiers.new('sol','SOLIDIFY');k.thickness=thick;k.offset=1;apply(o);return tri(o,ratio)
def bruul(robe='#4a1a5c',trim='#c9922f',skin='#3f5468'):
    """Bruul: heavy-world gravity engineers. A wall of a person: tiny head, giant forearms, stone-plated hide."""
    dk='#26333f';SK=mat('stonehide',None,rough=.7,coat=.05,bump=.12,bscale=22);P=[];b=Clay(.12)
    b.ell((0,.06,1.42),(.66,.50,.62),skin).ell((0,-.06,1.82),(.80,.46,.38),skin).ell((0,.24,2.02),(.56,.38,.28),dk).ell((0,-.10,.98),(.54,.44,.36),skin)
    for s in(1,-1):b.cap((s*.32,.04,.85),(s*.40,-.02,.42),.27,.22,skin).cap((s*.40,-.02,.42),(s*.42,.0,.10),.22,.19,dk).ell((s*.43,-.12,.07),(.21,.28,.10),dk)
    EL=[(1.02,-.10,1.30),(-1.04,-.06,1.32)];WR=[(.84,-.60,.92),(-.94,-.44,.74)]
    for i,s in enumerate((1,-1)):b.ell((s*.82,-.02,1.86),(.30,.30,.30),skin).cap((s*.84,-.02,1.80),EL[i],.24,.19,skin).cap(EL[i],V(EL[i]).lerp(V(WR[i]),.6),.20,.265,skin).cap(V(EL[i]).lerp(V(WR[i]),.6),WR[i],.265,.20,dk)
    body=b.mesh(2300,130,SK);P.append(body);h=Clay(.06);z=2.10
    h.ell((0,-.42,z),(.20,.22,.20),skin).cap((0,-.48,z-.08),(0,-.60,z-.13),.165,.14,skin,k=.08).cap((-.13,-.58,z+.075),(.13,-.58,z+.075),.050,.050,dk,k=.05).ell((0,-.70,z-.02),(.062,.05,.042),dk,k=.03).ell((.17,-.50,z-.10),(.07,.12,.10),skin,sym=True)
    h.ell((0,-.745,z-.135),(.12,.05,.009),dk,cut=True,k=.012).cap((-.11,-.665,z-.20),(.11,-.665,z-.20),.05,.05,skin,k=.04).ell((.085,-.645,z+.022),(.042,.04,.030),skin,cut=True,sym=True,k=.012)
    P.append(h.mesh(1500,120,SK,name='bhead'))
    for s in(1,-1):P+=blink_eye((s*.085,-.612,z+.020),.033,'#e09a22',pupil=.45,rot=s*.15,lid='#3f5468',open_=(.18,.55),tilt=.22,s=s);P.append(tube([(s*.075,-.70,z-.16),(s*.085,-.735,z-.10),(s*.08,-.74,z-.05)],.022,6,'#e6d8b6',taper=lambda t:1-.75*t))
    for i in range(7):a=(i-3)*.36;P.append(hull([V((S(a)*.66+dx*1.6,.16+C(a)*.26+dy*1.5,2.27-abs(i-3)*.07+dz*2.0)) for dx,dy,dz in((-.09,-.10,0),(.09,-.10,0),(-.10,.12,-.03),(.10,.12,-.03),(-.05,0,.13),(.05,0,.13),(0,.10,.10))],'#6f7f8c' if i%2 else '#8493a0',SK,.015))
    for s in(1,-1):
        for k in range(4):P.append(hull([V((s*(.93+dx+.05*k),-.04+dy,1.98-.15*k+dz)) for dx,dy,dz in((-.10,-.14,.04),(-.10,.14,.04),(.10,-.12,-.03),(.10,.12,-.03),(.02,0,.09),(.13,0,-.10))],'#6f7f8c' if k%2 else '#8493a0',SK,.015))
    hc=Clay(.03);hand(hc,WR[0],(-.55,-.8,.1),(0,.3,-.9),L=.50,n=3,r=.072,col=dk,curl=.9,k=.02);hand(hc,WR[1],(.15,-.55,-.8),(.7,.4,.1),L=.50,n=3,r=.072,col=dk,curl=.8,k=.02);P.append(hc.mesh(900,120,SK,name='bhands'))
    px=[body]
    P.append(drape([(1.10,.60,.52,-.02),(.95,.66,.58,0),(.6,.70,.62,0),(.12,.78,.70,.02)],lambda i,j:trim if i>=30 else '#251033' if (j//4)%4==0 else robe,px,lambda c:1 if c.z>1.04 else 0,60,34,30,bend=1.2,wind=((.6,.3,0),90,2)))
    st=[[V((lerp(.62,-.56,v)+(u-.5)*.22*0,-.56-.05*S(v*PI),lerp(2.02,1.02,v)+(u-.5)*.30)) for u in np.linspace(0,1,8)] for v in np.linspace(0,1,24)]
    for q,c in((.012,trim),):
        g=[[V((.70*S(a)*1.02,-.05-.56*C(a) if True else 0,lerp(2.05,1.12,(1.25-a)/2.5)+(u-.5)*.30)) for u in np.linspace(0,1,8)] for a in np.linspace(1.25,-1.25,24)];o=loft(g,lambda i,j:trim if j in(0,6) else robe,CLOTH(),cap=False,close=False);cloth(o,lambda c:1 if abs(c.x)>.60 else 0,px,16,stiff=20,bend=2,dist=.025,thick=.02);P.append(tri(o,.7))
    P.append(loft([circ(1.04,.665,20,.585,cy=-.02),circ(1.19,.650,20,.565,cy=-.02)],'#251033',CLOTH(),cap=False));P[-1].modifiers.new('s','SOLIDIFY').thickness=.03
    P.append(cyl((0,-.58,1.115),(0,-.66,1.115),.15,.12,6,trim,GOLD(),bev=.012));P.append(ico(.07,1,'#c77dff',glow('#a040ff',4),(0,-.67,1.115),(1,.4,1)))
    for i,s in enumerate((1,-1)):
        e,w=V(EL[i]),V(WR[i]);d=(w-e).normalized();P.append(cyl(e+d*.36,e+d*.52,.285,.262,10,trim,GOLD(),bev=.012));P.append(cyl(e+d*.42,e+d*.455,.292,.288,10,'#a040ff',glow('#a040ff',2.5)))
    o=V((.42,-1.16,1.14));P.append(ico(.10,1,'#c77dff',glow('#9a3cff',4),o));P+=[_ring(o,.17,.012,(1.2,.2,0),trim),_ring(o,.22,.010,(.3,.9,0),trim)]
    return P
def _ring(c,R_,r,rot,col,m=None,n=28,k=6):
    e=Euler(rot).to_matrix();c=V(c);rs=[[c+e@V(((R_+r*C(2*PI*j/k))*C(2*PI*i/n),(R_+r*C(2*PI*j/k))*S(2*PI*i/n),r*S(2*PI*j/k))) for j in range(k)] for i in range(n+1)];return loft(rs,col,m or GOLD(),cap=False)
def feathers(rows,m,cols,jit=.09):
    "rows: list of (point, direction, normal, length, width). one mesh of folded blades"
    v=[];f=[];c=[];g=random.Random(4)
    for p,d,n,L,w,ci in rows:
        d=V(d).normalized();n=V(n).normalized();n=(n-d*n.dot(d)).normalized();s=d.cross(n);p=V(p);k=len(v);v+=[p+s*w*.25,p-s*w*.25,p+d*L*.5+s*w*.5+n*.004,p+d*L*.5-s*w*.5+n*.004,p+d*L*.5+n*(w*.20),p+d*L+n*.0,p+n*w*.12];f+=[(k,k+2,k+4,k+6),(k+1,k+6,k+4,k+3),(k+2,k+5,k+4),(k+3,k+4,k+5)];q=np.array(hx(cols[ci%len(cols)]))*(1+g.uniform(-jit,jit)*2);c+=[tuple(q),tuple(q*.72),tuple(q),tuple(q*.72)]
    return obj('feathers',v,f,m,c,.03)
def orn(coat='#7a2c1f',trim='#d0a045'):
    """Orn: the fisher people. Feathered, long-legged, long-beaked."""
    F=mat('feather',None,rough=.6,sheen=.4,coat=.1);K=mat('beak',None,rough=.32,coat=.4);P=[];sk='#1f4d6b';leg='#c98a35';b=Clay(.07)
    b.ell((0,.05,1.12),(.21,.25,.30),sk,rot=(.35,0,0)).ell((0,-.03,1.34),(.18,.17,.17),sk).chain([(0,-.03,1.40),(0,.03,1.62),(0,-.02,1.82)],[.095,.066,.062],sk).ell((0,-.05,1.90),(.088,.115,.088),sk)
    body=b.mesh(1500,120,F);P.append(body)
    l=Clay(.02)
    for s in(1,-1):
        l.chain([(s*.12,.05,.98),(s*.15,-.10,.70),(s*.15,.14,.36),(s*.15,.02,.05)],[.105,.045,.028,.026],leg)
        for a in(-.5,0,.5):l.cap((s*.15,.02,.045),(s*.15+S(a)*.19,.02-C(a)*.21,.018),.020,.010,leg)
        l.cap((s*.15,.02,.045),(s*.15,.14,.018),.018,.009,leg)
    EL=[(.36,.02,1.12),(-.38,.06,1.10)];WR=[(.34,-.32,1.20),(-.30,-.26,.98)]
    for i,s in enumerate((1,-1)):l.chain([(s*.16,-.02,1.36),EL[i],WR[i]],[.055,.040,.026],sk)
    hand(l,WR[0],(-.1,-.9,.1),(-.9,.1,0),L=.17,n=3,r=.012,col=leg,curl=.8);hand(l,WR[1],(.5,-.8,-.1),(0,.2,-1),L=.17,n=3,r=.012,col=leg,curl=.4);P.append(l.mesh(1900,170,mat('scale',None,rough=.45,coat=.2),name='orl'))
    z=1.90
    for zz,L,c0,w in((.018,.46,'#e2a63a',.036),(-.022,.40,'#c27f28',.030)):
        P.append(loft([[(a*w,-.125,z+zz+b_*w*.75) for a,b_ in((-1,-.6),(1,-.6),(1,.4),(0,1),(-1,.4))],[(a*w*.62,-.125-L*.45,z+zz-.008+b_*w*.55) for a,b_ in((-1,-.6),(1,-.6),(1,.4),(0,1),(-1,.4))],[(a*.004,-.125-L,z+zz-.040+b_*.004) for a,b_ in((-1,-.6),(1,-.6),(1,.4),(0,1),(-1,.4))]],lambda i,j,c0=c0:c0 if i==0 else '#3a2a22',K,bev=.003))
    for s in(1,-1):P+=blink_eye((s*.066,-.098,z+.030),.034,'#ffb21e',pupil=.5,rot=s*.75,lid='#2a7f96',open_=(.45,.8),tilt=-.1,s=s,white='#f0b040',iw=.8)
    R_=[];CO=['#17506f','#1f6e86','#2a93a0','#e8c56a','#f3efe2','#143a55']
    for i in range(9):a=(i-4)*.10;R_.append(((S(a)*.05,-.02+.012*abs(i-4),z+.075),(S(a)*1.1,.62,.95-.12*abs(i-4)),(0,-1,.4),.34-.03*abs(i-4),.050,3 if i%2 else 1))
    for k in range(13):
        zz=1.80-.047*k;rad=np.interp(zz,[1.22,1.33,1.42,1.62,1.82],[.265,.215,.125,.074,.070]);cy=np.interp(zz,[1.34,1.40,1.62,1.82],[-.03,-.03,.03,-.02]);n=9+k+max(0,k-7)*2
        for j in range(n):a=2*PI*(j+.5*(k%2))/n;nn=V((C(a),S(a),.15));R_.append((V((0,cy,zz))+nn*rad*.93,(C(a)*.35,S(a)*.35,-1),nn,.11+.006*k,.055+.002*k,(k+j)%3 if k<5 else 4 if S(a)<-.3 else 0))
    for i,s in enumerate((1,-1)):
        A=[V((s*.16,-.01,1.36)),V(EL[i]),V(WR[i])]
        for q in range(26):
            t=q/25*2;p=A[0].lerp(A[1],t) if t<1 else A[1].lerp(A[2],t-1);
            for row in range(2):L=(.20+.26*S(min(1,t/1.4)*PI*.5+.2))*(1-.42*row);R_.append((p+V((s*.012*(1-row),.02*(1-row),.02-.02*row)),(s*.42,.30-.10*t,-1),(s*.55,-1,.1),L,.078,5 if row==0 else(1 if q%3 else 3)))
    for i in range(9):a=(i-4)*.13;R_.append(((S(a)*.10,.25,1.02),(S(a),1.0,-.75),(0,.6,1),.62-.05*abs(i-4),.10,0 if i%2 else 1))
    P.append(feathers(R_,F,CO))
    P.append(drape([(1.40,.155,.15,-.03),(1.30,.24,.235,-.01),(1.10,.275,.29,.04),(.84,.32,.33,.04),(.66,.36,.37,.05)],lambda i,j:trim if i>=24 else '#5a1d15' if (i//3)%3==0 else coat,[body],lambda c:1 if c.z>1.345 else .8 if 1.02<c.z<1.07 else 0,48,28,30,bend=.7,wind=((.8,.4,0),120,3)))
    P.append(loft([circ(1.02,.292,18,.302,cy=.04),circ(1.075,.287,18,.297,cy=.04)],'#2e1c14',CLOTH(),cap=False));P[-1].modifiers.new('s','SOLIDIFY').thickness=.018
    # fishing spear with a net float and a catch
    a,bb=V((.40,-.52,.02)),V((.335,-.42,2.30));P.append(cyl(a,bb,.014,.012,7,'#5a4028',mat('wood',None,rough=.7)));d=(bb-a).normalized()
    for k in(-1,0,1):P.append(tube([bb-d*.02,bb+V((k*.05,0,.08)),bb+V((k*.045,0,.27))],.010,5,'#cfd6dc',mat('steel',None,rough=.25,metal=1),taper=lambda t:1-.8*t))
    for k in range(3):P.append(ico(.034,1,['#4fd0c0','#e8843a','#e8c56a'][k],mat('float',None,rough=.2,coat=.6),bb-d*(.32+.10*k)+V((-.03+.02*k,-.03,0))))
    return P
def teth(veil='#5d6b62',under='#232b2a',trim='#a9b7a0'):
    """Teth: ancient houses. Three metres tall, stilt-thin, a bone mask for a face, three eyes, draped in mourning cloth."""
    SK=mat('bone',None,rough=.5,sss=.1,bump=.05,bscale=30);bone='#b9b29a';sk='#39453f';P=[];b=Clay(.07)
    b.cap((0,.08,1.62),(0,.10,2.30),.13,.17,sk).ell((0,.08,2.42),(.27,.13,.11),sk).chain([(0,.08,2.45),(0,.06,2.72),(0,-.10,2.96),(0,-.30,3.03)],[.075,.052,.046,.05],sk)
    for s in(1,-1):b.chain([(s*.10,.08,1.65),(s*.16,-.08,.95),(s*.15,.06,.08)],[.085,.05,.035],sk).cap((s*.15,.06,.05),(s*.17,-.18,.03),.035,.025,sk)
    EL=[(.44,-.02,1.92),(-.46,.02,1.90)];WR=[(.40,-.55,2.02),(-.16,-.50,1.66)]
    for i,s in enumerate((1,-1)):b.chain([(s*.25,.08,2.42),EL[i],WR[i]],[.062,.042,.030],sk)
    body=b.mesh(1800,150,SK);P.append(body);h=Clay(.03);c=lambda x,y,z:(x,-.36+y,3.02+z)
    h.ell(c(0,.05,.03),(.105,.15,.105),bone).cap(c(0,-.05,.02),c(0,-.13,-.22),.088,.034,bone,k=.05).cap(c(0,-.08,.13),c(0,-.175,-.13),.014,.012,bone,k=.03).cap(c(.03,-.09,.075),c(.085,-.05,.085),.014,.012,bone,k=.03,sym=True)
    h.ell(c(.050,-.115,.020),(.030,.03,.038),bone,rot=(0,.5,0),cut=True,sym=True,k=.012).ell(c(0,-.115,.105),(.017,.03,.030),bone,cut=True,k=.010)
    for i in range(3):h.ell(c(0,-.168,-.155-.022*i),(.030-.005*i,.02,.0035),bone,cut=True,k=.005)
    P.append(h.mesh(1700,130,SK,name='mask'));E=glow('#bfffd0',5)
    for s in(1,-1):P.append(ico(.017,2,'#c8ffd8',E,c(s*.047,-.094,.018),(1,.6,1.2)))
    P.append(ico(.012,2,'#c8ffd8',E,c(0,-.090,.105),(.8,.6,1.5)))
    for s in(1,-1):
        for k in range(3):P.append(tube(curve([c(s*(.055+.02*k),.04+.04*k,.10-.02*k),c(s*(.15+.05*k),.12+.04*k,.24-.02*k),c(s*(.13+.07*k),.22+.04*k,.44-.09*k)],5),.018-.003*k,6,bone,SK,taper=lambda t:1-.88*t))
    hc=Clay(.014);hand(hc,WR[0],(-.15,-.8,.45),(-.7,0,.3),L=.34,n=4,r=.0125,col=sk,curl=.55,spread=.25);hand(hc,WR[1],(.7,-.7,.1),(.1,.3,-1),L=.34,n=4,r=.0125,col=sk,curl=.4,spread=.25);P.append(hc.mesh(1500,170,SK,name='thands'))
    P.append(drape([(2.50,.10,.10,.08),(2.42,.30,.17,.08),(2.2,.27,.20,.08),(1.6,.26,.24,.07),(.9,.38,.34,.05),(.03,.56,.52,.08)],lambda i,j:trim if i>=52 else under,[body],lambda c:1 if c.z>2.41 else 0,64,56,40,bend=.35,wind=((.7,.5,0),160,3),dist=.016))
    for i,s in enumerate((1,-1)):
        e,w=V(EL[i]),V(WR[i]);w2=w+(e-w).normalized()*.10;q=sleeve([(s*.20,.08,2.44),(s*.33,.05,2.32),e,w2],[.10,.10,.13,.22],24,30,lambda a,j:trim if a>=27 else veil,CLOTH());cloth(q,lambda c,s=s,w2=w2:1 if (c-V((s*.21,.08,2.43))).length<.13 else .5 if (c-w2).length<.23 and c.z>w2.z+.04 else 0,[body],30,stiff=12,bend=.25,dist=.014);P.append(tri(q,.65))
    g=[[((2*u-1)*lerp(.34,.62,v),lerp(.20,.62,v)+.05*S(u*20)*v-.10*(2*u-1)**2*(1-v),lerp(2.50,.10,v)) for u in np.linspace(0,1,34)] for v in np.linspace(0,1,50)];q=loft(g,lambda i,j:trim if j in(0,32) or i>=47 else veil,CLOTH(),cap=False,close=False);cloth(q,lambda c:1 if c.z>2.44 else 0,[body],40,stiff=12,bend=.3,wind=((.8,.6,.1),420,4),dist=.02);P.append(tri(q,.65))
    P.append(loft([circ(2.44,.215,16,.17,cy=.06),circ(2.53,.12,16,.12,cy=.07)],lambda i,j:trim if j%2 else bone,SK,cap=False));P[-1].modifiers.new('s','SOLIDIFY').thickness=.02
    # house lantern
    t=V((.375,-.72,2.10));P.append(tube([t,t+V((0,0,-.18))],.004,5,'#8a7a50',GOLD()));l0=t+V((0,0,-.36))
    P+=[cyl(l0+V((0,0,.14)),l0+V((0,0,.19)),.075,.02,6,'#8a7a50',GOLD(),bev=.004),cyl(l0+V((0,0,-.11)),l0+V((0,0,-.08)),.05,.07,6,'#8a7a50',GOLD(),bev=.004),ico(.062,1,'#bfffd0',glow('#8affb0',7),l0+V((0,0,.02)),(1,1,1.3))]
    for k in range(6):a=k*PI/3;P.append(beam(l0+V((.068*C(a),.068*S(a),-.09)),l0+V((.070*C(a),.070*S(a),.15)),.008,.008,'#8a7a50',GOLD(),.001))
    return P
def hask(gold='#d6a23c',tint='#2fa8d8'):
    """Hask: mostly water. A living bell of sea with an admiral's collar and epaulettes."""
    J=mat('jelly','#4cc4ee',rough=.08,trans=.92,ior=1.18,coat=.6,emit='#0d6fa8',es=.22);P=[];b=Clay(.10)
    b.ell((0,0,1.50),(.40,.38,.34),tint).cap((0,0,1.40),(0,.02,.62),.25,.30,tint).ell((0,.02,.42),(.44,.42,.22),tint).ell((0,.02,.12),(.58,.54,.10),tint).ell((0,0,1.74),(.24,.22,.18),tint)
    T=[[(.24,-.04,1.16),(.46,-.10,1.00),(.56,-.34,1.12),(.44,-.54,1.32),(.34,-.52,1.42)],[(-.24,-.04,1.16),(-.48,-.06,1.02),(-.62,-.22,.84),(-.56,-.44,.76),(-.44,-.48,.86)]]
    for t in T:c=curve(t,5);b.chain(c,[lerp(.105,.030,i/len(c)) for i in range(len(c)+1)],tint)
    for i in range(7):a=i/7*2*PI+.3;c=curve([(C(a)*.40,S(a)*.38,.14),(C(a)*.68,S(a)*.66,.08),(C(a+.35)*.92,S(a+.35)*.88,.035)],4);b.chain(c,[lerp(.12,.018,k/len(c)) for k in range(len(c)+1)],tint)
    P.append(b.mesh(1900,140,J))
    # things living inside: glow organ, bubbles, little fish
    P.append(ico(.095,2,'#9ff4ff',glow('#4fe0ff',3),(0,.06,.98),(1,1,1.5)));g=random.Random(5)
    for i in range(26):a=g.random()*6.28;zz=g.uniform(.4,1.6);q=g.uniform(.05,.19);P.append(ico(g.uniform(.008,.022),2,'#e8fcff',mat('bub','#e8fcff',rough=.05,emit='#bdf3ff',es=.8),(C(a)*q,S(a)*q,zz)))
    for i in range(4):a=i*1.6;p=V((C(a)*.13,-.05+S(a)*.10,.62+.2*i));o=hull([(-.05,0,0),(.0,.012,.022),(0,-.012,.022),(0,.012,-.02),(0,-.012,-.02),(.045,0,0),(-.085,0,.026),(-.085,0,-.026)],['#ff9a3a','#ffd45a'][i%2],mat('fish',None,rough=.3,emit='#ff8a2a',es=.35),0,loc=p,rot=(0,.2*(i%3-1),a));P.append(o)
    for s in(1,-1):
        P+=blink_eye((s*.135,-.335,1.545),.074,'#0e4f86',pupil=.6,rot=s*.22,lid='#2b8fc0',open_=(.5,.82),s=s,white='#eef6f8',iw=.74,down=.05)
    P.append(tube(curve([(-.075,-.388,1.40),(0,-.402,1.375),(.075,-.388,1.40)],6),.010,6,'#0a3a5c',mat('lip',None,rough=.3)))
    P.append(loft([circ(1.215,.335,18,.325),circ(1.255,.350,18,.34),circ(1.30,.335,18,.325)],lambda i,j:gold if j%3 else '#16325c',GOLD(),cap=False));P[-1].modifiers.new('s','SOLIDIFY').thickness=.03
    for s in(1,-1):
        P.append(cyl((s*.36,0,1.27),(s*.375,0,1.325),.115,.095,10,gold,GOLD(),bev=.008))
        for k in range(11):a=(k-5)*.27;x,y=s*(.36+.112*C(a)),.112*S(a);P.append(cyl((x,y,1.275),(x+s*.012*C(a),y,1.17),.012,.010,5,gold,GOLD()))
    P.append(capelet([P[0]],1.245,1.03,.335,lambda i,j:gold if i in(12,13) else '#16325c',rows=16,folds=9,amp=.022,gap=.02,rmax=.385))
    for k in range(3):P.append(cyl((-.12+.06*k,-.40,1.13),(-.12+.06*k,-.452,1.125),.022,.018,6,gold,GOLD(),bev=.002))
    P+=[loft([circ(1.86,.215,16,.20),circ(1.915,.225,16,.21),circ(1.985,.27,16,.25),circ(2.01,.20,16,.18)],lambda i,j:gold if i==0 else '#16325c',CLOTH()),hull([(-.16,-.17,1.865),(.16,-.17,1.865),(-.13,-.31,1.835),(.13,-.31,1.835),(0,-.33,1.835),(0,-.2,1.88),(-.15,-.18,1.85),(.15,-.18,1.85)],'#0b0f1c',mat('peak',None,rough=.15,coat=1),.004),cyl((0,-.225,1.94),(0,-.265,1.945),.042,.03,6,gold,GOLD(),bev=.004)]
    return P
def tessim(shawl='#7a2c22',trim='#c8a24a',skin='#6f7d45'):
    """The clerks: small, four-armed, shell-backed scribes."""
    dk='#3d3a1e';sh='#5a3a1c';SK=mat('turtle',None,rough=.5,sss=.08,bump=.08,bscale=60);SH=mat('shell',None,rough=.28,coat=.6);P=[];b=Clay(.05)
    b.ell((0,.02,.62),(.20,.19,.26),skin).ell((0,.0,.86),(.16,.13,.12),skin).chain([(0,-.01,.92),(0,-.06,1.06),(0,-.13,1.14)],[.066,.052,.055],skin)
    for s in(1,-1):b.chain([(s*.10,.02,.46),(s*.13,-.05,.25),(s*.13,.0,.06)],[.085,.065,.055],skin).ell((s*.135,-.06,.045),(.062,.105,.042),dk)
    U=[((.30,-.06,.76),(.20,-.34,.92)),((-.30,-.04,.76),(-.20,-.33,.86))];D=[((.33,-.02,.54),(.22,-.32,.60)),((-.33,-.02,.54),(-.21,-.32,.60))]
    for i,s in enumerate((1,-1)):b.chain([(s*.15,-.01,.87),*U[i]],[.050,.040,.028],skin).chain([(s*.17,-.01,.70),*D[i]],[.050,.040,.028],skin)
    body=b.mesh(2100,130,SK);P.append(body);h=Clay(.03);z=1.24
    h.ell((0,-.13,z),(.125,.14,.115),skin).cap((0,-.20,z-.045),(0,-.275,z-.060),.070,.052,skin,k=.05).ell((.088,-.20,z+.035),(.058,.05,.056),skin,sym=True,k=.03).cap((.045,-.255,z+.092),(.12,-.225,z+.105),.013,.010,dk,k=.016,sym=True).ell((0,-.325,z-.078),(.042,.02,.004),skin,cut=True,k=.006).ell((.017,-.325,z-.044),(.006,.01,.005),dk,cut=True,sym=True,k=.004)
    h.ell((.090,-.238,z+.034),(.044,.034,.042),skin,cut=True,sym=True,k=.010).ell((0,-.05,z+.075),(.105,.12,.06),dk,k=.03)
    P.append(h.mesh(2000,130,SK,name='thead'))
    for s in(1,-1):
        P+=blink_eye((s*.087,-.225,z+.033),.045,'#c98a1e',pupil=.6,rot=s*.22,lid='#5f6d3a',open_=(.38,.70),tilt=-.16,s=s,iw=.78,down=.08);P.append(_ring((s*.093,-.282,z+.033),.049,.0042,(PI/2,0,s*.22),trim));P.append(tube([(s*.14,-.268,z+.035),(s*.142,-.12,z+.05)],.0035,5,trim,GOLD()))
    P.append(tube([(-.044,-.289,z+.036),(0,-.296,z+.044),(.044,-.289,z+.036)],.0035,5,trim,GOLD()))
    # shell: faceted dome of scutes
    dome=ico(1,3,sh,SH,(0,.17,.68),(.27,.20,.36),jit=.0);flat(dome);c=[];
    for p in dome.data.polygons:n=p.center;c.append('#7d5426' if noise.noise(n*2.6)>.08 else '#3f2712' if abs(n.x)<.08 else sh)
    paint(dome,c,.10);P.append(dome)
    for k in range(5):a=-.9+.45*k;P.append(hull([V((0,.17+.20*C(a),.68+.36*S(a)))+V(q) for q in((-.05,0,-.05),(.05,0,-.05),(-.05,0,.05),(.05,0,.05),(0,.075,.02))],'#8a5e2c',SH,.006))
    hc=Clay(.012);hand(hc,U[0][1],(-.55,-.7,.1),(-.3,0,-.9),L=.13,n=3,r=.012,col=skin,curl=.7);hand(hc,U[1][1],(.6,-.7,-.1),(0,0,1),L=.13,n=3,r=.012,col=skin,curl=.45);hand(hc,D[0][1],(-.8,-.4,0),(0,0,1),L=.13,n=3,r=.012,col=skin,curl=.5);hand(hc,D[1][1],(.8,-.4,0),(0,0,1),L=.13,n=3,r=.012,col=skin,curl=.5);P.append(hc.mesh(1600,150,SK,name='tshands'))
    P.append(capelet([body],.965,.62,.074,lambda i,j:trim if i in(15,) else '#5c1f1a' if i>15 else shawl,cy=-.02,rows=19,folds=10,amp=.018,gap=.016,thick=.008))
    P.append(drape([(.60,.215,.20,.02),(.5,.24,.215,.02),(.2,.27,.25,.02)],lambda i,j:trim if i>=18 else '#7a6a44',[body],lambda c:1 if c.z>.57 else 0,48,21,24,bend=.5,dist=.012,thick=.008))
    PG=mat('paper',None,rough=.8);t=V((0,-.44,.60))
    P+=[box(.42,.27,.035,'#3a2412',loc=t,rot=(.18,0,0),m=mat('wood',None,rough=.5),bev=.008),box(.38,.24,.045,'#e6d9b4',loc=t+V((0,-.002,.034)),rot=(.18,0,0),m=PG,bev=.004)]+[box(.006,.24,.048,'#a08a5a',loc=t+V((0,-.002,.035)),rot=(.18,0,0),m=PG,bev=0)]
    for k in range(2):
        for i in range(7):P.append(box(.13-.03*((i*3+k)%3),.006,.002,'#4a3a26',loc=t+V((-.10+.2*k,.085-.028*i,.0595+(.085-.028*i)*.18)),rot=(.18,0,0),m=PG,bev=0))
    q=V((.125,-.43,.93));P.append(tube([q+V((-.045,-.02,-.20)),q+V((-.02,-.01,-.06)),q+V((.0,.02,.06))],.0055,5,'#2b2018'));P.append(feathers([(q+V((-.012,0,-.02)),(.12,.10,1),(0,-1,0),.24,.06,0),(q+V((-.012,0,-.02)),(.02,.14,1),(0,-1,.2),.20,.05,0)],PG,['#f3efe2']))
    w=V((-.13,-.42,.89));
    for k in range(3):P.append(cyl(w+V((-.16,.02*k,.036*(k%2)+.01)),w+V((.13,.02*k-.02,.036*(k%2)+.02)),.021,.021,9,['#e6d9b4','#d8c48e','#efe6cc'][k],PG,bev=.002))
    return P
def vael(col='#ff7ad0',col2='#6a4cff',gold='#d8b25a'):
    """The crystal choir: no flesh at all. A burning core that holds a body of floating shards."""
    G1=mat('cry1','#ff9ade',rough=.06,trans=.75,ior=1.35,coat=1,emit='#ff3fb0',es=.35);G2=mat('cry2','#9a86ff',rough=.06,trans=.75,ior=1.35,coat=1,emit='#5a30ff',es=.45);G3=mat('cry3','#bff4ff',rough=.04,trans=.8,ior=1.35,coat=1,emit='#58d8ff',es=.5);P=[]
    def shard(a,b,w,m,k=.32,n=6,tw=0):
        a,b=V(a),V(b);d=(b-a).normalized();x=d.orthogonal().normalized();y=d.cross(x);mid=a.lerp(b,k);P.append(hull([a,b]+[mid+x*(w*C(2*PI*i/n+tw))+y*(w*.72*S(2*PI*i/n+tw)) for i in range(n)]+[mid+d*w*.9+x*(w*.9*C(2*PI*i/n+tw))+y*(w*.65*S(2*PI*i/n+tw)) for i in range(n)],'#ffffff',m,.004,0));return P[-1]
    shard((0,0,1.62),(0,.02,.32),.17,G2,.25);shard((0,-.02,1.55),(0,-.10,1.02),.13,G1,.3)
    for s in(1,-1):
        shard((s*.14,0,1.58),(s*.62,.02,1.86),.085,G1,.35);shard((s*.20,.02,1.48),(s*.50,.04,1.12),.075,G2);shard((s*.52,-.02,1.08),(s*.46,-.34,.78),.06,G1);shard((s*.45,-.38,.76),(s*.36,-.66,.86),.035,G3)
        for k in range(3):shard((s*.40+s*.03*k,-.60-.02*k,.90+.02*k),(s*(.34+.06*k),-.80,.98+.03*k),.012,G3)
        shard((s*.10,.02,.72),(s*.16,.0,.10),.07,G1,.3);shard((s*.24,.08,.92),(s*.34,.06,.34),.045,G2,.3)
    shard((0,-.03,1.72),(0,-.02,2.14),.105,G3,.38);
    for i in range(7):a=(i-3)*.42;shard((S(a)*.13,.10,1.90+.05*C(a)),(S(a)*.42,.20,2.02+.36*C(a)),.032,[G1,G2][i%2],.4)
    P.append(ico(.075,1,'#fff0fa',glow('#ff6ac8',14),(0,-.10,1.36)));P.append(ico(.04,1,'#e8fbff',glow('#8ae8ff',12),(0,-.055,1.88)))
    for s in(1,-1):P.append(hull([(s*.025,-.128,1.895),(s*.066,-.105,1.925),(s*.060,-.110,1.900),(s*.045,-.118,1.905),(s*.04,-.10,1.90)],'#ffffff',glow('#ffffff',5),0))
    P+=[_ring((0,0,1.30),.36,.010,(.25,.1,0),gold),_ring((0,0,1.30),.44,.007,(-.2,.25,0),gold),_ring((0,.02,.60),.30,.008,(.1,-.2,0),gold)]
    g=random.Random(8)
    for i in range(30):a=g.random()*6.28;r_=g.uniform(.35,.8);z=g.uniform(.2,2.1);q=g.uniform(.03,.09);shard((C(a)*r_,S(a)*r_*.8,z),(C(a)*r_+g.uniform(-.03,.03),S(a)*r_*.8,z+q),q*.22,[G1,G2,G3][i%3])
    rb=[[V(((.50+.06*S(3*a))*C(a),(.42)*S(a),1.02+.16*S(a+.6)+(u-.5)*.20)) for u in np.linspace(0,1,8)] for a in np.linspace(-.3,4.4,64)];q=loft(rb,lambda i,j:gold if j in(0,6) else '#3a1f6a',CLOTH(),cap=False,close=False);cloth(q,lambda c:.0 if False else (1 if abs(c.x)>.42 else .15),[],26,stiff=10,bend=.2,gravity=.12,wind=((.3,.2,.4),120,5),dist=.01);P.append(tri(q,.7))
    return P
