// core.js - geometry helpers shared by every kit file. Units: a person is ~5 units tall.
THREE.ColorManagement.legacyMode=false;THREE.ColorManagement.enabled=true;
(()=>{const K=window.KIT={};
const V=(x,y,z)=>new THREE.Vector3(x,y,z);K.V=V;
K.lerp=(a,b,k)=>a+(b-a)*k; K.clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
K.ss=(a,b,x)=>{x=K.clamp((x-a)/(b-a));return x*x*(3-2*x)};
K.rng=s=>()=>{s=(s+0x6D2B79F5)|0;let t=Math.imul(s^(s>>>15),1|s);t=(t+Math.imul(t^(t>>>7),61|t))^t;return((t^(t>>>14))>>>0)/4294967296};
K.hash=(x,y=0,z=0)=>{const s=Math.sin(x*127.1+y*311.7+z*74.7)*43758.5453;return s-Math.floor(s)};
K.noise=(x,y,z)=>{const i=Math.floor(x),j=Math.floor(y),k=Math.floor(z),f=t=>t*t*(3-2*t),u=f(x-i),v=f(y-j),w=f(z-k),h=K.hash,L=K.lerp;
 return L(L(L(h(i,j,k),h(i+1,j,k),u),L(h(i,j+1,k),h(i+1,j+1,k),u),v),L(L(h(i,j,k+1),h(i+1,j,k+1),u),L(h(i,j+1,k+1),h(i+1,j+1,k+1),u),v),w)};
// box with truly rounded edges
K.rbox=(w,h,d,r=.08,s=2)=>{r=Math.min(r,w/2,h/2,d/2);const n=2*s+1,g=new THREE.BoxGeometry(1,1,1,n,n,n),p=g.attributes.position,m=g.attributes.normal,H=[w/2,h/2,d/2],o=V();
 for(let i=0;i<p.count;i++){const c=[p.getX(i),p.getY(i),p.getZ(i)],a=[],q=[];c.forEach((t,j)=>{const k=Math.round((t+.5)*n);if(k<=s){a[j]=-H[j]+r;q[j]=k/s-1}else{a[j]=H[j]-r;q[j]=(k-s-1)/s}});
  o.set(...q).normalize();p.setXYZ(i,a[0]+o.x*r,a[1]+o.y*r,a[2]+o.z*r);m.setXYZ(i,o.x,o.y,o.z)}return g};
// tapered curved clump: hair strands, feathers, robe folds
K.strand=(pts,w,d,o={})=>{const c=new THREE.CatmullRomCurve3(pts.map(p=>p.isVector3?p:V(...p))),N=o.n||9,R=o.r||7,out=V(...(o.out||[0,0,1])),pos=[],idx=[];
 for(let i=0;i<=N;i++){const t=i/N,p=c.getPoint(t),T=c.getTangent(t);let S=V().crossVectors(T,out);if(S.lengthSq()<1e-4)S.set(1,0,0);S.normalize();const O=V().crossVectors(S,T).normalize();
  const prof=o.prof?o.prof(t):Math.pow(Math.sin(Math.PI*Math.min(1,.28+t*.72)),.7)*(t>.98?.05:1);
  for(let j=0;j<R;j++){const a=j/R*6.2832,x=Math.cos(a)*w/2*prof,y=Math.sin(a)*d/2*prof;pos.push(p.x+S.x*x+O.x*y,p.y+S.y*x+O.y*y,p.z+S.z*x+O.z*y)}}
 for(let i=0;i<N;i++)for(let j=0;j<R;j++){const a=i*R+j,b=i*R+(j+1)%R;idx.push(a,b,a+R,b,b+R,a+R)}
 for(let j=1;j<R-1;j++){idx.push(0,j+1,j);const b=N*R;idx.push(b,b+j,b+j+1)}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setIndex(idx);g.computeVertexNormals();return g};
// Mesher merges many coloured parts into one mesh (fast to draw)
const M4=new THREE.Matrix4(),Q=new THREE.Quaternion(),E=new THREE.Euler();
K.vmat=new THREE.MeshLambertMaterial({vertexColors:true,side:THREE.DoubleSide});
K.Mesher=class{constructor(){this.p=[];this.n=[];this.c=[];this.i=[]}
 add(g,color='#fff',pos=[0,0,0],rot=[0,0,0],sc=[1,1,1],fn){if(typeof sc==='number')sc=[sc,sc,sc];M4.compose(V(...pos),Q.setFromEuler(E.set(...rot)),V(...sc));g=g.clone().applyMatrix4(M4);
  const b=this.p.length/3,P=g.attributes.position,N=g.attributes.normal,c=new THREE.Color(color),k=new THREE.Color();
  for(let i=0;i<P.count;i++){this.p.push(P.getX(i),P.getY(i),P.getZ(i));this.n.push(N.getX(i),N.getY(i),N.getZ(i));k.copy(c);if(fn)fn(k,P.getX(i),P.getY(i),P.getZ(i));this.c.push(k.r,k.g,k.b)}
  if(g.index)for(const q of g.index.array)this.i.push(q+b);else for(let i=0;i<P.count;i++)this.i.push(i+b);return this}
 box(w,h,d,color,pos,rot,r=0,fn){return this.add(r?K.rbox(w,h,d,r):new THREE.BoxGeometry(w,h,d),color,pos,rot,1,fn)}
 cyl(a,b,h,color,pos,rot,s=12,fn){return this.add(new THREE.CylinderGeometry(a,b,h,s),color,pos,rot,1,fn)}
 sph(r,color,pos,sc=1,s=12,fn){return this.add(new THREE.SphereGeometry(r,s*2,s),color,pos,[0,0,0],sc,fn)}
 geo(){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(this.p,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(this.n,3));g.setAttribute('color',new THREE.Float32BufferAttribute(this.c,3));g.setIndex(this.i);return g}
 mesh(mat){const m=new THREE.Mesh(this.geo(),mat||K.vmat);m.castShadow=m.receiveShadow=true;return m}};
K.canvas=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;t.anisotropy=4;return t};
})();
