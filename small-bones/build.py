"""Typeset the whole book: python3 build.py -> small-bones-full-book.pdf"""
import re,subprocess,math,random,base64
from pathlib import Path
from pypdf import PdfReader
D=Path(__file__).resolve().parent;OUT=D/"small-bones-full-book.pdf"
AUTHOR="Divinelight Akajiaku"
BOOKS=[("One","The List"),("Two","The Hush")]
PER=11  # chapters in part one
random.seed(9)
stars="".join(f'<circle cx="{random.uniform(0,550):.0f}" cy="{random.uniform(0,520):.0f}" r="{random.choice([.5,.7,.9,1.3])}" fill="#fff" opacity="{random.uniform(.3,.9):.2f}"/>' for _ in range(150))
stones="".join(f'<ellipse cx="{275+118*math.cos(a):.1f}" cy="{700+36*math.sin(a):.1f}" rx="13" ry="9" fill="#2a100d" stroke="#ffbe6e" stroke-width="1.2"/>' for a in [math.tau*i/9-math.pi/2 for i in range(9)])
svg=(D/"cover.svg").read_text().replace("STARS",stars).replace("STONES",stones)
ring='<svg class="ring" viewBox="-20 -20 40 40">'+"".join(f'<circle cx="{14*math.cos(math.tau*i/9-math.pi/2):.2f}" cy="{14*math.sin(math.tau*i/9-math.pi/2):.2f}" r="2" fill="#b4532a"/>' for i in range(9))+"</svg>"
face=lambda n,w,s:"@font-face{font-family:Lit;font-weight:%s;font-style:%s;src:url(data:font/woff2;base64,%s)}"%(w,s,base64.b64encode((D/"fonts"/n).read_bytes()).decode())
css=face("literata-latin-400-normal.woff2",400,"normal")+face("literata-latin-400-italic.woff2",400,"italic")+face("literata-latin-600-normal.woff2",600,"normal")+"""
@page{size:5.5in 8.5in;margin:.8in .7in .8in}@page cover{margin:0}@page plain{}
*{box-sizing:border-box}body{margin:0;font:11.3pt/1.56 Lit,serif;color:#17161a}
.cover{page:cover;position:relative;width:5.5in;height:8.5in;overflow:hidden;break-after:page;color:#fff;text-align:center}.cover svg{position:absolute;inset:0;width:100%;height:100%}
.cover div{position:absolute;left:0;right:0}.cover .t{top:.95in;font-size:50pt;font-weight:600;line-height:1.05;letter-spacing:.03em}.cover .s{top:2.75in;font-style:italic;font-size:13pt;color:#f3c9a0}.cover .a{bottom:.4in;font-size:16pt;letter-spacing:.09em}
.plain{page:plain;break-after:page;text-align:center}.mid{height:6.8in;display:flex;flex-direction:column;justify-content:center;align-items:center}
.ring{width:.8in;height:.8in}.plain .big{font-size:34pt;font-weight:600;line-height:1.15;margin:.25in 0 .1in}.plain .k{letter-spacing:.2em;font-size:10pt;color:#8a4a30;margin-top:.3in}.copy{justify-content:flex-end;font-size:9pt;color:#555;line-height:1.6}
.toc{text-align:left;font-size:9.7pt;line-height:1.4}.toc h2{font-size:20pt;margin:0 0 .2in}.toc h3{font-size:10.5pt;color:#8a4a30;margin:.2in 0 .04in;break-after:avoid}.toc a{display:flex;color:inherit;text-decoration:none}.toc i{flex:1;border-bottom:1px dotted #bbb;margin:0 6px 4px}
h1{break-before:page;font-size:20pt;font-weight:600;line-height:1.2;margin:.75in 0 .4in;text-align:center}h1 small{display:block;font-size:10pt;font-weight:400;letter-spacing:.2em;color:#8a4a30;margin-bottom:.1in}
.b p{margin:0;text-indent:1.3em;text-align:justify;hyphens:auto;orphans:2;widows:2}.b h1+p,.b h2+p{text-indent:0}
h2{font-size:13pt;font-weight:600;color:#8a4a30;text-align:center;margin:.42in 0 .16in;break-after:avoid}h1+h2{margin-top:0}
"""
pgs="";body="";chapters=[];words=0
files=sorted((D/"book").glob("chapter-*.md"));COUNT=len(files)
for i,(num,title) in enumerate(BOOKS,1):
    part=files[:PER] if i==1 else files[PER:]
    src="\n\n".join(f.read_text() for f in part);words+=len(src.split())
    h=subprocess.run(["pandoc","-f","markdown+smart-auto_identifiers","-t","html"],input=src,capture_output=True,text=True,check=True).stdout
    pgs+='@page b%d{@top-center{content:"%s";font:italic 8.5pt Lit;color:#888}@bottom-center{content:counter(page);font:9pt Lit;color:#666}}.b%d{page:b%d}'%(i,title,i,i)
    def head(m):
        n=len(chapters)+1;chapters.append((i,n,m[1]));return f'<h1 id="c{n}"><small>{n}</small>{m[1]}</h1>'
    h=re.sub(r"<h1>(.*?)</h1>",head,h,flags=re.S)
    body+=f'<div class="plain mid">{ring}<p class=k>PART {num.upper()}</p><div class=big>{title}</div></div><div class="b b{i}">{h}</div>'
def doc(pages):
    toc="".join((f"<h3>Part {BOOKS[b-1][0]}: {BOOKS[b-1][1]}</h3>" if n in (1,PER+1) else "")+f'<a href="#c{n}">{n}. {t}<i></i>{pages.get(n,"000")}</a>' for b,n,t in chapters)
    front=f"""<div class=cover>{svg}<div class=t>SMALL<br>BONES</div><div class=s>A story of the human race</div><div class=a>{AUTHOR.upper()}</div></div>
<div class="plain mid">{ring}<div class=big>Small Bones</div><p><em>A story of the human race</em></p><p class=k>{AUTHOR.upper()}</p></div>
<div class="plain mid copy"><p>Small Bones<br>Copyright © 2026 {AUTHOR}. All rights reserved.</p><p>This is a work of fiction. Names, characters, places and events are imaginary, and any resemblance to real people or events is a coincidence.</p></div>
<div class="plain toc"><h2>Contents</h2>{toc}</div>"""
    return f"<!doctype html><html lang=en><meta charset=utf-8><title>Small Bones, by {AUTHOR}</title><style>{css}{pgs}</style>{front}{body}</html>"
def render(html):
    t=D/"build.html";t.write_text(html)
    js="const{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage();await p.goto('file://%s');await p.evaluate(()=>document.fonts.ready);await p.pdf({path:'%s',preferCSSPageSize:true,printBackground:true,outline:true,tagged:true});await b.close()})()"%(t,OUT)
    subprocess.run(["node","-e",js],check=True);t.unlink()
    r=PdfReader(OUT);return r,{int(k.strip('/')[1:]):r.get_destination_page_number(v)+1 for k,v in r.named_destinations.items() if re.fullmatch(r"/?c\d+",k)}
r,p1=render(doc({}));r,p2=render(doc(p1));assert p1==p2 and len(p2)==COUNT,(len(p1),len(p2))
print("words",words,"pages",len(r.pages),"chapters",len(p2),"last chapter page",p2[COUNT])
