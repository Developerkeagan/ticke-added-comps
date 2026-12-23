// angel.js - the Crying Angel: cracked stone statue, tucked wings, broken halo, black tears.
// const a=KIT.angel(seed); a.pose('dormant'|'watching'|'reach'|'lunge'); a.root is the group (~6.6 tall, faces +z)
(()=>{const K=KIT,{V,strand,Mesher}=K;
const stone=(k,x,y,z)=>{const n=K.noise(x*2.2+9,y*2.2,z*2.2),f=K.noise(x*11,y*11,z*11),cr=Math.abs(K.noise(x*3.1+4,y*2.3+7,z*3.1)-.5);let v=.62+.42*n+.2*(f-.5);if(cr<.013)v*=.35;const moss=K.ss(.62,.8,K.noise(x*1.3+30,y*1.1,z*1.3))*K.ss(3.6,.5,y);k.multiplyScalar(v);k.lerp(new THREE.Color('#4d5a3c'),moss*.45)};
const BASE='#a9aaa6';
const G=(x,y,a,b,w,h)=>Math.exp(-(((x-a)/w)**2)-((y-b)/h)**2);
const headGeom=horror=>{const m=new Mesher(),g=new THREE.SphereGeometry(1,150,110),P=g.attributes.position,cav=[];
 for(let i=0;i<P.count;i++){let x=P.getX(i),y=P.getY(i),z=P.getZ(i);const f=K.ss(.05,.45,z),ax=Math.abs(x);let d=0,c=0;
  if(horror){const e=G(ax,y,.35,.2,.17,.15),mo=K.ss(1.15,.72,Math.hypot(x/.27,(y+.52)/.36));
   d+=-.36*Math.pow(e,.8)+.13*G(ax,y,.3,.42,.26,.08)+.1*G(ax,y,.56,-.04,.14,.1)-.15*G(ax,y,.56,-.38,.14,.2)+.17*G(x,y,0,.02,.075,.17)+.06*G(ax,y,.1,-.1,.05,.05)-.5*mo+.05*G(x,y,0,-.9,.3,.1);
   d+=.022*Math.sin(y*46+ax*9)*G(ax,y,.18,.62,.35,.14)+.02*Math.sin(ax*50-y*20)*G(ax,y,.5,-.25,.2,.25);c=Math.max(Math.pow(e,.7),mo)}
  else{const e=G(ax,y,.34,.13,.15,.06);d+=-.09*G(ax,y,.35,.19,.18,.12)+.06*e+.05*G(ax,y,.3,.33,.22,.05)+.05*G(ax,y,.5,-.12,.17,.14)+.16*G(x,y,0,.0,.07,.18)+.05*G(ax,y,.08,-.13,.05,.05)+.05*G(x,y,0,-.42,.16,.04)-.03*G(x,y,0,-.36,.2,.02)+.05*G(x,y,0,-.72,.16,.12);c=.85*Math.exp(-(((ax-.34)/.15)**2)-((y-(.1+.35*(ax-.34)**2))/.014)**2)}
  const r=1+d*f;let Y=y*r*.8;if(horror&&y<-.2)Y-=.2*K.ss(-.2,-.9,y);const jaw=1-.26*K.ss(.1,-1,y);P.setXYZ(i,x*r*.55*jaw,Y,z*r*.64*(y<0?1-.12*K.ss(0,-1,y):1));
  const tx=.35+.03*Math.sin(y*14),w=.04+.022*Math.sin(y*9+ax*4),tear=(y<.16?1:0)*K.ss(w+.03,w-.01,Math.abs(ax-tx))*K.ss(-1.05,-.55,y+.12*K.noise(x*9,0,0));cav.push(Math.max(c,f*tear*.93))}
 g.computeVertexNormals();let n=0;m.add(g,BASE,[0,0,0],[0,0,0],1,(k,x,y,z)=>{stone(k,x,y+5,z);k.lerp(new THREE.Color('#050406'),K.clamp(cav[n++]))});
 if(horror){const rr=K.rng(5);for(let i=0;i<17;i++)for(const u of[1,-1]){const a=(i/16-.5)*2.35,l=(u>0?.2:.17)*(.65+rr()*.75)*(1-.3*Math.abs(a));m.add(new THREE.ConeGeometry(.024+.011*rr(),l,6),'#c9c4b2',[Math.sin(a)*.152,(u>0?-.175:-.79)+(u>0?-1:1)*.055*Math.pow(Math.abs(a),1.6)-u*l*.3,.42+Math.cos(a)*.105],[(u>0?Math.PI:0)-.1*u,0,(rr()-.5)*.3],1,(k,x,y,z)=>k.multiplyScalar(.6+.5*rr()))}}
 // swept stone hair
 const r=K.rng(11);for(let i=0;i<58;i++){const a=-.1+i%29/28*(Math.PI+.2),row=i>28?1:0,x=Math.cos(a),z=Math.sin(a);const c=row?.8:1;m.add(strand([[x*.3*c,.8,-z*.1+.16*c],[x*.58*c,.62-.1*z,.18-z*.62*c],[x*.63,.1,.02-z*.66],[x*.6+(r()-.5)*.1,-.5,-.02-z*.72],[x*.56+(r()-.5)*.2,-1.05-r()*.35,-.05-z*.7]],.2,.13,{out:[x,.2,-z],n:12}),BASE,[0,0,0],[0,0,0],1,(k,x,y,z)=>{stone(k,x,y+5,z);k.multiplyScalar(.6)})}
 for(const s of[-1,1])for(let i=0;i<7;i++)m.add(strand([[s*.02,.83,.05+i*.02],[s*(.14+i*.03),.78,.34-i*.03],[s*(.36+i*.025),.52+i*.02,.42-i*.05],[s*(.57),.05+i*.03,.18-i*.05]],.13,.1,{out:[s*.4,.5,1]}),BASE,[0,0,0],[0,0,0],1,(k,x,y,z)=>{stone(k,x,y+5,z);k.multiplyScalar(.68)});
 // broken halo of spikes
 for(let i=0;i<19;i++){if(i>12&&i<16)continue;const a=i/19*6.283+.6,R=.98;m.add(new THREE.TorusGeometry(R,.045,6,5,6.283/19*.96),BASE,[0,.28,-.42],[0,0,a],1,stone);m.add(new THREE.ConeGeometry(.055,.24+.2*((i*7)%3)/2,5),BASE,[Math.cos(a+.16)*(R+.13),.28+Math.sin(a+.16)*(R+.13),-.42],[0,0,a+.16-1.571],1,stone)}
 return m.geo()};
const bodyGeom=()=>{const m=new Mesher(),pr=[[1.32,0],[1.3,.08],[1.16,.5],[1.0,1.3],[.86,2.2],[.7,3],[.6,3.35],[.66,3.7],[.8,4.2],[.82,4.55],[.62,4.85],[.3,5.0],[.25,5.3]].map(p=>new THREE.Vector2(...p));
 const g=new THREE.LatheGeometry(new THREE.SplineCurve(pr).getPoints(60),110),P=g.attributes.position;for(let i=0;i<P.count;i++){const x=P.getX(i),y=P.getY(i),z=P.getZ(i),a=Math.atan2(z,x),low=K.ss(3.4,.2,y),h=1+low*(.085*Math.sin(a*13+y*.7+Math.sin(a*3)*1.6)+.05*Math.sin(a*23-y*1.1))+.018*(1-low)*Math.sin(y*20+a*5);P.setXYZ(i,x*h*(y>3.5?1.06:1),y,z*h*(y>3.2?.68:K.lerp(1,.72,K.ss(1,3.2,y))))}g.computeVertexNormals();m.add(g,BASE,[0,0,0],[0,0,0],1,(k,x,y,z)=>{stone(k,x,y,z);k.multiplyScalar(.75+.25*K.ss(0,2.5,y))});
 for(let i=0;i<5;i++)m.add(strand([[-.72,4.6-i*.1,.2],[-.2,4.35-i*.2,.62],[.4,4.0-i*.2,.56],[.68,3.5-i*.06,.1]],.16,.12,{out:[0,0,1],prof:()=>1,n:16}),BASE,[0,0,0],[0,0,0],1,stone);
 m.add(new THREE.TorusGeometry(.62,.07,8,40),BASE,[0,3.34,0],[1.571,0,0],[1,.74,1],stone);for(const s of[-1,1])m.sph(.36,BASE,[s*.8,4.62,0],[1,.9,.9],14,stone);
 m.cyl(1.5,1.62,.22,'#85857f',[0,-.09,0],[0,0,0],28,stone);
 // wings tucked back: folded arm of the wing + three layers of long feathers hanging down the back
 for(const s of[-1,1]){m.add(strand([[s*.3,4.4,-.45],[s*.62,5.3,-.85],[s*1.0,6.05,-.98],[s*1.24,5.75,-1.02],[s*1.3,5.1,-.98]],.42,.36,{out:[0,0,-1],n:18,prof:t=>.7+.4*Math.sin(Math.PI*t)}),BASE,[0,0,0],[0,0,0],1,stone);
  [[13,4.7,.0,.36],[11,3.1,.1,.32],[10,1.55,.2,.28]].forEach(([n,len,dz,w],l)=>{for(let i=0;i<n;i++){const u=i/(n-1),rx=K.lerp(.42,1.32,u),ry=K.lerp(4.95,5.85,Math.sin(u*2.2)),L=len*(.62+.38*Math.sin(.5+u*1.9));m.add(strand([[s*rx,ry,-.82-dz],[s*(rx+.08),ry-L*.35,-1.08-dz*1.1],[s*(rx*.92+.02),ry-L*.72,-1.04-dz],[s*(rx*.66),ry-L,-.86-dz*.8]],w,.09,{out:[s*.35,0,-1],n:12,prof:t=>t<.08?.6:Math.min(1,.75+.5*t)*(t>.8?Math.sqrt(Math.max(.02,1-((t-.8)/.2)**2)):1)}),BASE,[0,0,0],[0,0,0],1,(k,x,y,z)=>{stone(k,x,y,z);k.multiplyScalar(.72+.1*l+.16*K.hash(i,l,s))})}})}
 return m.geo()};
const armGeoms=s=>{const u=new Mesher(),f=new Mesher(),h=new Mesher();u.add(strand([[0,.1,0],[0,-.45,.02],[0,-1.12,0]],.46,.44,{prof:t=>1-.25*t,n:10,r:12}),BASE,[0,0,0],[0,0,0],1,stone);
 for(let i=0;i<9;i++){const a=i/9*6.283;u.add(strand([[Math.cos(a)*.2,.05,Math.sin(a)*.2],[Math.cos(a)*.3,-.5,Math.sin(a)*.3],[Math.cos(a)*.34,-1.0-.2*(i%2),Math.sin(a)*.34]],.2,.1,{out:[Math.cos(a),0,Math.sin(a)]}),BASE,[0,0,0],[0,0,0],1,stone)}
 f.add(strand([[0,.05,0],[0,-.4,.03],[0,-1.1,0]],.33,.31,{prof:t=>1-.38*t,n:10,r:12}),BASE,[0,0,0],[0,0,0],1,stone);
 h.add(K.rbox(.3,.36,.16,.07,2),BASE,[0,-.14,0],[0,0,0],1,stone);for(let i=0;i<5;i++){const th=i===4,x=th?-s*.19:-.12+i*.08,y=th?-.1:-.28,L=th?.36:.62-Math.abs(i-1.5)*.05;h.add(strand([[x,y,0],[x*1.5,y-L*.42,.1],[x*1.6,y-L*.75,.1],[x*1.45,y-L,-.03]],.085,.085,{n:10,prof:t=>t<.62?1-.15*t:Math.max(.06,1-(t-.55)*2.1)}),BASE,[0,0,0],[0,0,0],1,(k,a,b,c)=>{stone(k,a,b,c);if(b<y-L*.68)k.multiplyScalar(.3)})}
 return[u.geo(),f.geo(),h.geo()]};
let GEO;K.angelMat=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.86,metalness:.02,side:THREE.DoubleSide});
K.angel=(seed=1)=>{GEO=GEO||{b:bodyGeom(),c:headGeom(false),h:headGeom(true),a:[armGeoms(-1),armGeoms(1)]};const mesh=g=>{const m=new THREE.Mesh(g,K.angelMat);m.castShadow=m.receiveShadow=true;return m},root=new THREE.Group(),body=new THREE.Group(),head=new THREE.Group();root.add(body);body.add(mesh(GEO.b));head.position.set(0,5.75,.08);body.add(head);const hc=mesh(GEO.c),hh=mesh(GEO.h);head.add(hc,hh);
 const eyeM=new THREE.MeshBasicMaterial({color:'#e8efe6'}),eyes=[-1,1].map(s=>{const e=new THREE.Mesh(new THREE.SphereGeometry(.026,10,8),eyeM);e.position.set(s*.19,.165,.43);head.add(e);return e});
 const arms=[-1,1].map((s,i)=>{const sh=new THREE.Group(),el=new THREE.Group(),wr=new THREE.Group();sh.position.set(s*.86,4.55,.02);el.position.y=-1.08;wr.position.y=-1.06;sh.add(mesh(GEO.a[i][0]),el);el.add(mesh(GEO.a[i][1]),wr);wr.add(mesh(GEO.a[i][2]));body.add(sh);return{sh,el,wr,s}});
 const A={root,body,head,arms,eyeM,seed};const arm=(i,x,z,e,y=0,w=0)=>{const a=arms[i];a.sh.rotation.set(-x,a.s*y,a.s*z);a.el.rotation.set(-e,0,0);a.wr.rotation.set(-w,0,0)};A.arm=arm;
 A.horror=v=>{hc.visible=!v;hh.visible=v;eyes.forEach(e=>e.visible=v);return A};
 const POSES={dormant(){A.horror(false);head.rotation.set(.42,0,.05);arm(0,.3,-.16,.75,-.25);arm(1,.3,-.16,.7,-.25)},
  watching(){A.horror(true);head.rotation.set(-.02,0,.1*Math.sin(seed*3));arm(0,.15,.1,.35);arm(1,.15,.1,.35)},
  reach(){A.horror(true);head.rotation.set(.05,0,.2*Math.sin(seed*5));body.rotation.x=.08;arm(0,1.25,.12,.45,0,.5);arm(1,1.6,.08,.25,0,.6)},
  lunge(){A.horror(true);head.rotation.set(-.22,0,-.16);body.rotation.x=.24;arm(0,1.75,.32,.5,0,.7);arm(1,1.6,.3,.4,0,.7)},};A.POSES=Object.keys(POSES);
 A.pose=n=>{body.rotation.set(0,0,0);POSES[n]();return A};A.at=(x,y,z,ry=0)=>{root.position.set(x,y,z);root.rotation.set(0,ry,0);return A};return A.pose('dormant')};
})();
