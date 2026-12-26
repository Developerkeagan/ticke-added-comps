"""caps.py <timing.js> <out.ass> [font] : short caption phrases, timed to the words. The last line of the story is left without captions on purpose."""
import sys,json
t=open(sys.argv[1]).read();T=json.loads(t[t.index('{'):t.rindex('}')+1]);F=sys.argv[3] if len(sys.argv)>3 else 'Inter SemiBold';W=T['words'];last=list(T['lines'])[-1];P=[];c=[];TALL=len(sys.argv)>4 and sys.argv[4]=='tall';N1,N2=(24,16) if TALL else (46,30)   # tall: big, short phrases for a phone, last line kept
def rest(i):
    o=[]
    for q in W[i:]:
        o.append(q[2])
        if q[2][-1] in '.?!,' or q[3]!=W[i][3]:break
    return ' '.join(o)
for i,w in enumerate(W):
    if w[3]==last and not TALL:break
    c.append(w);n=W[i+1] if i+1<len(W) else None;s=' '.join(x[2] for x in c)
    if n is None or n[3]!=w[3] or w[2][-1] in '.?!' or (w[2][-1]==',' and len(s)>14) or len(s)+len(rest(i+1))>N1 and len(s)+len(n[2])>N2 or n[0]-w[1]>.45:P.append((c[0][0],c[-1][1],s));c=[]
def h(x):x=max(0,x);return f"{int(x//3600)}:{int(x//60)%60:02d}:{x%60:05.2f}"
o=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: C,{F},54,&H00FFFFFF,&H00FFFFFF,&H50000000,&H90000000,0,0,0,0,100,100,.4,0,1,2.6,1.6,2,220,220,74,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
if TALL:o=o.replace('PlayResX: 1920\nPlayResY: 1080','PlayResX: 1080\nPlayResY: 1920').replace(',54,&H',',84,&H').replace(',2.6,1.6,2,220,220,74,1',',4.5,2.5,2,90,130,520,1')
for i,(a,b,s) in enumerate(P):
    e=min(b+.28,P[i+1][0]-.06) if i+1<len(P) else b+.25;o+=f"Dialogue: 0,{h(a-.05)},{h(e)},C,,0,0,0,,{{\\fad(70,60)}}{s}\n"
open(sys.argv[2],'w').write(o);print(len(P),'captions; longest',max(len(s) for _,_,s in P))
