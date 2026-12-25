import re,subprocess,sys,html
from pathlib import Path
D=Path(__file__).parent
md=(D/"book-1.md").read_text();mp=(D/"saga-map.md").read_text()
def h(t):return subprocess.run(["pandoc","-f","markdown+smart","-t","html"],input=t,capture_output=True,text=True,check=True).stdout
css="""@page{size:6in 9in;margin:.8in .75in .85in}body{font:11.5pt/1.55 Georgia,'DejaVu Serif','Liberation Serif',serif;color:#16161a;margin:0}
.cover{height:7.2in;display:flex;flex-direction:column;justify-content:center;text-align:center;page-break-after:always}.cover h1{font-size:44pt;page-break-before:auto;margin:0;letter-spacing:.02em}.ring{font-size:30pt;letter-spacing:.35em;color:#b4532a;margin-bottom:.5in}.cover p{text-indent:0;text-align:center;color:#555;margin:.25in 0 0}
h1{page-break-before:always;font-size:21pt;font-weight:600;margin:.9in 0 .45in;line-height:1.2}h2{font-size:14pt;margin:1.6em 0 .5em;page-break-after:avoid}
.n p{margin:0;text-indent:1.4em;text-align:justify;hyphens:auto;orphans:2;widows:2}.n h1+p{text-indent:0}.m{font-size:10pt;line-height:1.45}.m h1{margin-top:.2in}li{margin:.3em 0}table{border-collapse:collapse;width:100%}td,th{text-align:left;padding:4px 8px 4px 0;border-bottom:1px solid #ddd;vertical-align:top}"""
doc=f"<!doctype html><html lang=en><meta charset=utf-8><title>Small Bones</title><style>{css}</style><div class=cover><div class=ring>· · ·<br>·&nbsp;&nbsp;&nbsp;&nbsp;·<br>· · ·</div><h1>SMALL BONES</h1><p>Book One, with the map of all seven books</p></div><div class=n>{h(md)}</div><div class=m>{h(mp)}</div></html>"
(D/"build.html").write_text(doc)
js="""const{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage();await p.goto('file://%s');await p.pdf({path:'%s',preferCSSPageSize:true,displayHeaderFooter:true,headerTemplate:'<i></i>',footerTemplate:'<div style="width:100%%;text-align:center;font:8pt Georgia;color:#777"><span class=pageNumber></span></div>'});await b.close()})()"""%(D/"build.html",D/"small-bones-book-1.pdf")
subprocess.run(["node","-e",js],check=True);(D/"build.html").unlink()
ch=re.split(r"^# ",md,flags=re.M)[1:]
print("words",len(md.split()),[len(c.split()) for c in ch],"episodes",len(re.findall(r"^\d+\. ",mp,flags=re.M)))
