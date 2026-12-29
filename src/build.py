import base64, json, sys
import os; S=os.path.dirname(os.path.abspath(__file__))+"/"; N=S+"fonts/"
def ff(fam,w,p): return '@font-face{font-family:"%s";font-weight:%d;font-display:swap;src:url(data:font/woff2;base64,%s) format("woff2")}'%(fam,w,base64.b64encode(open(N+p,'rb').read()).decode())
F="\n".join([ff("Barlow",w,f"barlow-latin-{w}-normal.woff2") for w in(400,600)]+
 [ff("Barlow Condensed",w,f"barlow-condensed-latin-{w}-normal.woff2") for w in(600,700,800)]+[ff("DSEG7",700,"DSEG7Classic-Bold.woff2")])
D=S+"../"
plan=json.load(open(D+"plan.json"));done=json.load(open(D+"completed.json"))
rows="[\n"+",\n".join(json.dumps(r,ensure_ascii=False,separators=(",",":")) for r in plan)+"\n]"
h=open(S+"page.html").read().replace("/*FONTS*/",F).replace("/*PLAN*/",rows).replace("/*PACES*/",open(D+"paces.json").read().strip()).replace("/*DONE*/",json.dumps(done,ensure_ascii=False,indent=1))
open(D+"index.html","w").write(h);print(len(h))
