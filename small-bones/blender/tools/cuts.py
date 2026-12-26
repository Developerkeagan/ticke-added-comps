"""cuts.py <episode dir> : reads the shot list and writes cuts.json {shot:[start,length]}  (needs no Blender)"""
import re,json,sys
d=sys.argv[1];s=open(d+'/shots.py').read();t=json.loads(open(d+'/timing.js').read().split('=',1)[1].rstrip('; \n'));L=t['lines'];o=[]
for n,a in re.findall(r"^@shot\('(\w+)','([^']+)'",s,re.M):
    l,x=re.match(r'(\w+?)([+~-][\d.]+)?$',a).groups();v=0 if l=='start' else L[l][0]
    if x:v=v+float(x) if x[0] in'+-' else L[l][1]+float(x[1:])
    o.append((v,n))
o.sort();e=t['end']+2.4;json.dump({n:[round(a,3),round(b-a,3)] for (a,n),(b,_) in zip(o,o[1:]+[(e,'')])},open(d+'/cuts.json','w'));print(len(o),'shots',round(e,2))
