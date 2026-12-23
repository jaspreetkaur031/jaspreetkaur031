#!/usr/bin/env python3
"""Original, locally generated profile art. No GitSkins or image-rendering service.
Run --offline to regenerate the bundled preview; omit it to fetch public GitHub data.
"""
import argparse
import html
import io
import json
import math
import os
from pathlib import Path
import urllib.request
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
USER = "jaspreetkaur031"
FONT = "ui-monospace, SFMono-Regular, Consolas, monospace"
SANS = "Arial, Helvetica, sans-serif"
COLORS = ["#61e9f0", "#c4a5ff", "#fbcf8b", "#82e6b9", "#ffa7c7", "#9cb9ff", "#d7ef91", "#b0bdcd"]
LANG_COLORS = {"JavaScript":"#f1db72", "TypeScript":"#79aaff", "CSS":"#c4a5ff", "HTML":"#ff9f87", "Python":"#88caff", "C++":"#ff9fc1", "Java":"#fbcf8b", "Shell":"#82e6b9"}
FEATURED = [
    {"name":"music-app-react","label":"Miraculous","desc":"Music discovery & playback interface","language":"CSS","stack":["React","JavaScript","CSS"],"tag":"FRONTEND"},
    {"name":"Secrets-manager","label":"VaultFlow","desc":"Encrypted secrets & environment management","language":"JavaScript","stack":["React","Node.js","PostgreSQL"],"tag":"SECURITY"},
    {"name":"ZerodhaStockTrading_Platform01","label":"Stock Trading","desc":"Trading dashboard & portfolio management","language":"JavaScript","stack":["React","Node.js","MongoDB"],"tag":"FULL STACK"},
    {"name":"GyaanSatra","label":"GyaanSatra","desc":"Role-based e-learning management system","language":"JavaScript","stack":["React","Node.js","PostgreSQL"],"tag":"FULL STACK"},
]
def esc(s): return html.escape(str(s), quote=True)
def txt(x,y,s,size=15,color="#e8eef7",weight=400,anchor="start",font=SANS, extra=""):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}" {extra}>{esc(s)}</text>'
def rect(x,y,w,h,fill,stroke="none",r=12,extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" {extra}/>'
def circle(x,y,r,fill,extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {extra}/>'
def short(s,n):
    s = " ".join(str(s or "").split())
    return s if len(s)<=n else s[:n-1]+"…"
def write(name, w, h, title, parts):
    ASSETS.mkdir(parents=True,exist_ok=True)
    with (ASSETS / name).open("w",encoding="utf-8") as file:
        file.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}"><title>{esc(title)}</title>'+''.join(parts)+'</svg>\n')
def base(w,h):
    return ['''<defs>
      <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#101a2b"/><stop offset="1" stop-color="#211932"/></linearGradient>
      <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#61e9f0"/><stop offset="0.7" stop-color="#c4a5ff"/><stop offset="1" stop-color="#ffa7c7"/></linearGradient>
      <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="0.8" fill="#a5c3ef" opacity=".13"/></pattern>
      <radialGradient id="halo"><stop stop-color="#6852bd" stop-opacity=".32"/><stop offset="1" stop-color="#6852bd" stop-opacity="0"/></radialGradient>
    </defs>''',rect(1,1,w-2,h-2,"url(#bg)","#344258",16),rect(2,2,w-4,h-4,"url(#dots)",r=15)]
def pulse(x,y,r,color,dur="3s"):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" opacity=".85"><animate attributeName="opacity" values=".85;.35;.85" dur="{dur}" repeatCount="indefinite"/></circle>'
def header():
    w,h=610,178
    p=base(w,h)+[
        '<ellipse cx="520" cy="86" rx="170" ry="100" fill="url(#halo)"/>',
        '<path d="M426 1H609V177H496" fill="none" stroke="#6b67be" opacity=".3"/>',
        '<g fill="none" stroke="#61e9f0" opacity=".48"><path d="M488 4v35h45v31h75"/><path d="M522 177v-37h-36v-25h-34"/><circle cx="533" cy="70" r="3"/><circle cx="486" cy="140" r="3"/></g>',
        '<path d="M488 4v35h45v31h75" pathLength="100" fill="none" stroke="#61e9f0" stroke-width="2" stroke-dasharray="6 94"><animate attributeName="stroke-dashoffset" from="100" to="0" dur="4s" repeatCount="indefinite"/></path>',
        rect(25,25,4,126,"url(#accent)",r=2),
        pulse(48,36,4,"#82e6b9"),txt(61,40,"BUILDING  /  LEARNING  /  SHIPPING",12,"#a9c1d9",600,font=FONT),
        txt(44,98,"Jaspreet",47,"#f4f7ff",700),
        txt(248,98,"Kaur",47,"#bcb0ff",700),
        txt(47,132,"Full Stack  •  Backend  •  Cloud & DevOps",17,"#d0dced",500),
        txt(47,153,"Computer Science Engineering  /  India",12,"#94a9c4",400,font=FONT),
        '<path d="M472 90l16-16m-16 16l16 16m47-32l16 16-16 16m-31 4 13-40" stroke="#bcb0ff" stroke-width="2.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    ]
    write("header.svg",w,h,"Jaspreet Kaur — Full Stack, Backend, Cloud and DevOps",p)
def badges():
    items=[
        ("github","GitHub","#c4a5ff",'<path d="M8 5L2 11l6 6m10-12 6 6-6 6m-3-14-5 18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'),
        ("linkedin","LinkedIn","#79b9ff",'<path d="M4 9v10m0-15v1m6 14V9m0 3c3-5 9-4 9 1v6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/>'),
        ("email","Email","#ffa7c7",'<rect x="2" y="5" width="21" height="15" rx="2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="m3 7 9.5 7 9.5-7" fill="none" stroke="currentColor" stroke-width="1.8"/>'),
        ("portfolio","Portfolio","#82e6b9",'<rect x="2" y="5" width="22" height="16" rx="2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M2 10h22m-15 4-3 3 3 3m7-6 3 3-3 3" fill="none" stroke="currentColor" stroke-width="1.4"/>'),
    ]
    for slug,label,color,icon in items:
        p=[rect(1,1,130,42,"#151e30","#435372",9),rect(1,1,4,42,color,r=2),f'<g transform="translate(12 10) scale(.9)" color="{color}">{icon}</g>',txt(42,27,label,14,"#f0f5ff",700),f'<path d="m112 18 6 4-6 4" fill="none" stroke="{color}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>']
        write(f"link-{slug}.svg",132,44,label,p)
def signature():
    w,h=920,112
    p=base(w,h)+[txt(27,31,"DIGITAL SIGNATURE",11,"#a9c1d9",700,font=FONT),txt(27,70,"JASPREET",34,"#61e9f0",700),txt(27,91,"Creativity × logic",12,"#a9c1d9",400,font=FONT)]
    bits=" ".join(f"{ord(c):08b}" for c in "JASPREET")
    p += [txt(278,48,"ASCII / UTF-8",12,"#c4a5ff",600,font=FONT),txt(278,75,bits[:35],16,"#e4eafa",500,font=FONT),txt(278,96,bits[36:],16,"#e4eafa",500,font=FONT)]
    for i in range(12): p.append(f'<rect x="{858+(i%3)*11}" y="{27+(i//3)*14}" width="6" height="9" rx="2" fill="#61e9f0" opacity=".4"><animate attributeName="opacity" values=".2;.9;.2" dur="2.5s" begin="{i*.12:.2f}s" repeatCount="indefinite"/></rect>')
    write("signature.svg",w,h,"Digital signature: JASPREET in binary",p)
def journey():
    p=base(920,128)
    for i,(title,detail,color) in enumerate([("BUILD","Ideas into working software",COLORS[0]),("REFINE","Improve quality & performance",COLORS[1]),("DEPLOY","Explore cloud & infrastructure",COLORS[3])]):
        x=22+i*302
        p.extend([rect(x,21,274,86,"#121c2d","#35465d",10),pulse(x+20,42,4,color,f"{2.8+i*.5}s"),txt(x+33,47,title,15,color,700,font=FONT),txt(x+17,76,detail,14,"#e3edf8",500)])
        if i!=2: p.append(f'<path d="M{x+280} 64h14m-4-4 4 4-4 4" stroke="#7186a9" fill="none" stroke-width="1.6"/>')
    write("journey.svg",920,128,"Build, refine and deploy",p)
def api(path):
    req=urllib.request.Request("https://api.github.com"+path,headers={"Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28","User-Agent":"original-profile-art"})
    token=os.environ.get("GITHUB_TOKEN")
    if token: req.add_header("Authorization","Bearer "+token)
    with urllib.request.urlopen(req,timeout=35) as res: return json.load(res)
def live_data():
    repos=[]
    for page in range(1,11):
        data=api(f"/users/{USER}/repos?type=owner&sort=updated&per_page=100&page={page}")
        if not isinstance(data,list): raise RuntimeError("Unexpected repository response")
        repos.extend(data)
        if len(data)<100: break
    repos=[r for r in repos if not r.get("private") and not r.get("fork") and r["name"].lower()!=USER.lower()]
    byname={r["name"].lower():r for r in repos}
    cards=[]
    for entry in FEATURED:
        r=byname.get(entry["name"].lower())
        if not r: continue
        cards.append({**entry,"language":r.get("language") or entry["language"],"stars":r["stargazers_count"],"topics":r.get("topics",[]),"actual_language":r.get("language")})
    remaining=sorted([r for r in repos if r["name"].lower() not in {e["name"].lower() for e in FEATURED}],key=lambda r:(r["stargazers_count"],r["updated_at"]),reverse=True)
    graph=cards[:]
    for r in remaining[:max(0,8-len(graph))]:
        graph.append({"name":r["name"],"label":r["name"],"desc":r.get("description") or "Public repository","language":r.get("language") or "Other","stars":r["stargazers_count"],"topics":r.get("topics",[]),"stack":[],"actual_language":r.get("language")})
    profile=api(f"/users/{USER}")
    return cards, graph, profile
def avatar_pixels(profile):
    if not profile: return None
    url=profile.get("avatar_url","")
    if urlparse(url).scheme!="https" or urlparse(url).hostname!="avatars.githubusercontent.com": return None
    try:
        from PIL import Image, ImageOps
        req=urllib.request.Request(url,headers={"User-Agent":"original-profile-art"})
        with urllib.request.urlopen(req,timeout=25) as r: data=r.read(4_000_001)
        if len(data)>4_000_000: return None
        image=ImageOps.fit(Image.open(io.BytesIO(data)).convert("RGB"),(32,32),method=Image.Resampling.LANCZOS)
        return list(image.getdata())
    except Exception as e:
        print("Using monogram fallback:",type(e).__name__)
        return None
def mosaic(p,x,y,side,pixels):
    step=side/32
    if not pixels:
        for j in range(32):
            for i in range(32):
                if math.hypot(i-15.5,j-15.5)>15.5: continue
                c=COLORS[(i//5+j//5)%3] if (i+j)%4==0 else "#26364e"
                p.append(rect(round(x+i*step,2),round(y+j*step,2),round(step*.71,2),round(step*.71,2),c,r=round(step*.24,2),extra='opacity=".77"'))
        p += [circle(x+side/2,y+side/2,side*.36,"#111a2b",extra='stroke="#b6a7ff" stroke-width="1.4"'),txt(x+side/2,y+side*.59,"JK",round(side*.31),"#f2f4ff",700,"middle")]
        return
    for j in range(32):
        for i in range(32):
            if math.hypot(i-15.5,j-15.5)>15.6: continue
            r,g,b=pixels[j*32+i]
            color=f"#{r:02x}{g:02x}{b:02x}"
            p.append(rect(round(x+i*step,2),round(y+j*step,2),round(step*.83,2),round(step*.83,2),color,r=round(step*.17,2)))
def portrait(pixels):
    w,h=340,370
    p=base(w,h)+[txt(20,30,"PROFILE / SIGNAL",12,"#b5c5d9",700,font=FONT),pulse(313,26,4,"#82e6b9"),'<circle cx="170" cy="156" r="136" fill="url(#halo)"/>','<g fill="none" stroke="#53678d"><circle cx="170" cy="156" r="113" stroke-dasharray="2 8"/><circle cx="170" cy="156" r="104" opacity=".5"/></g>', '<circle cx="170" cy="156" r="113" fill="none" stroke="#61e9f0" stroke-width="2.2" stroke-dasharray="39 671" transform="rotate(-90 170 156)"><animateTransform attributeName="transform" type="rotate" from="-90 170 156" to="270 170 156" dur="13s" repeatCount="indefinite"/></circle>']
    mosaic(p,73,59,194,pixels)
    p += [circle(170,156,98,"none",extra='stroke="#a4c8ff" stroke-width="1.5" opacity=".75"'),txt(170,295,"Jaspreet Kaur",25,"#f4f7ff",700,"middle"),txt(170,320,"CSE  •  DEVELOPER",12,"#b5c6de",600,"middle",FONT),rect(92,337,156,18,"#1c2c3f","#405a70",9),txt(170,350,"LEARN BY BUILDING",10,"#82e6b9",700,"middle",FONT)]
    write("portrait.svg",w,h,"Original developer avatar mosaic for Jaspreet Kaur",p)
def projects(cards,live):
    if not cards:
        p=base(920,100)+[txt(26,57,"No featured repositories currently available in the public API.",16)]
        write("projects.svg",920,100,"Featured projects",p); return
    w=920; rows=math.ceil(len(cards)/2); h=63+rows*145+13
    p=base(w,h)+[txt(24,31,"FEATURED WORK",18,"#eff4ff",700),txt(896,30,"PUBLIC GITHUB DATA" if live else "CURATED PROJECTS",11,"#a9c1d9",600,"end",FONT),'<path d="M24 45H896" stroke="#40516c"/>']
    for i,r in enumerate(cards):
        x=24+(i%2)*445;y=60+(i//2)*145;color=COLORS[i]
        p += [rect(x,y,427,129,"#111b2b","#3a4c65",12),rect(x,y,4,129,color,r=2),txt(x+19,y+29,r["label"],21,"#edf4ff",700),txt(x+19,y+49,short(r["name"],35),12,color,500,font=FONT),txt(x+19,y+73,short(r["desc"],47),13,"#c1cee0",400)]
        tag=" · ".join(r["stack"])
        p += [txt(x+19,y+103,short(tag,45),12,"#b9c9de",600,font=FONT),pulse(x+403,y+21,4,color)]
        if live: p.append(txt(x+404,y+102,f'★ {r["stars"]}',13,color,700,"end",FONT))
        else: p.append(txt(x+404,y+103,r["tag"],10,color,600,"end",FONT))
    write("projects.svg",w,h,"Featured repository cards",p)
def map_graph(repos,pixels,live):
    w,h=920,468
    p=base(w,h)+[txt(26,31,"REPOSITORY CONSTELLATION",19,"#f3f6ff",700),txt(894,30,f'{len(repos)} {"PUBLIC REPOS" if live else "FEATURED REPOS"}',11,"#b3c5dd",700,"end",FONT),'<path d="M26 46H894" stroke="#40516c"/>', '<ellipse cx="460" cy="244" rx="235" ry="195" fill="url(#halo)"/>']
    if not repos:
        p.append(txt(460,242,"No public repositories found",19,"#c1cee0",600,"middle"));write("constellation.svg",w,h,"Repository constellation",p);return
    left=(len(repos)+1)//2
    coords=[]
    for i,r in enumerate(repos):
        side=0 if i<left else 1
        local=i if side==0 else i-left
        count=left if side==0 else len(repos)-left
        y=112+local*(258/max(1,count-1)) if count>1 else 240
        x=245 if side==0 else 675
        coords.append((x,round(y),side))
    # Draw edges between related repositories before drawing the spokes and labels.
    edgecount=0
    for i,r in enumerate(repos):
        for j,s in enumerate(repos[:i]):
            same=(r.get("actual_language") and r.get("actual_language")==s.get("actual_language")) if live else bool(set(r.get("stack",[]))&set(s.get("stack",[])))
            related=same or bool(set(r.get("topics",[]))&set(s.get("topics",[])))
            if related:
                x1,y1,_=coords[i];x2,y2,_=coords[j]
                p.append(f'<path d="M{x1} {y1} Q460 {(y1+y2)/2-38:.1f} {x2} {y2}" fill="none" stroke="#8d9bca" stroke-width="1.1" stroke-dasharray="4 5" opacity=".31"/>')
                edgecount+=1
    for i,(r,(x,y,side)) in enumerate(zip(repos,coords)):
        color=LANG_COLORS.get(r.get("language"),COLORS[i])
        bx=340 if side==0 else 580
        path=f"M460 240 Q{bx} {y} {x} {y}"
        p += [f'<path d="{path}" fill="none" stroke="{color}" stroke-width="1.25" opacity=".42"/>',
              f'<path d="{path}" fill="none" stroke="{color}" stroke-width="2.2" pathLength="100" stroke-dasharray="3 97" opacity=".9"><animate attributeName="stroke-dashoffset" from="100" to="0" dur="{3.8+i*.27:.2f}s" begin="{i*.25:.2f}s" repeatCount="indefinite"/></path>']
    p += [circle(460,240,79,"#131e30",extra='stroke="#847bcc" stroke-width="1.3"'),circle(460,240,72,"none",extra='stroke="#61e9f0" stroke-dasharray="2 7" opacity=".7"')]
    mosaic(p,400,180,120,pixels)
    p += [txt(460,331,"JASPREET",14,"#d4e9ff",700,"middle",FONT),txt(460,350,"@jaspreetkaur031",12,"#a9c1d9",400,"middle",FONT)]
    for i,(r,(x,y,side)) in enumerate(zip(repos,coords)):
        color=LANG_COLORS.get(r.get("language"),COLORS[i])
        cardx=24 if side==0 else 691
        cardw=205; centerx=cardx+cardw/2
        p += [rect(cardx,y-30,cardw,60,"#111c2c","#40546e",11),rect(cardx+1,y-30,4,60,color,r=2),
              txt(centerx,y-5,short(r["label"],23),15,"#f0f5ff",700,"middle"),
              txt(centerx,y+15,short(r.get("language") or "Other",18)+(f'  ·  ★ {r["stars"]}' if live else ""),11,color,600,"middle",FONT)]
        radius=min(14,6+math.sqrt(max(0,r.get("stars",0)))*1.8) if live else 7
        p += [circle(x,y,radius+5,"#142238",extra=f'stroke="{color}" opacity=".63"'),circle(x,y,radius,color)]
    p += [txt(26,428,"SOLID: profile → repository",12,"#b5c7de",600,font=FONT),txt(26,450,"DASHED: "+("shared language / topic" if live else "shared project stack"),12,"#b5c7de",600,font=FONT)]
    if live: p.append(txt(894,450,"Node size reflects stars",12,"#b5c7de",600,"end",FONT))
    else: p.append(txt(894,450,"Live data after first Action run",12,"#b5c7de",600,"end",FONT))
    write("constellation.svg",w,h,"Repository constellation with connected projects",p)
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--offline",action="store_true",help="Use curated project information and the JK monogram (no network)")
    args=parser.parse_args()
    header();badges();signature();journey()
    if args.offline:
        cards=graph=FEATURED;profile=None
    else:
        cards,graph,profile=live_data()
    pixels=avatar_pixels(profile)
    portrait(pixels);projects(cards,not args.offline);map_graph(graph,pixels,not args.offline)
    print("Generated",len(list(ASSETS.glob("*.svg"))),"SVG assets")
if __name__=="__main__": main()
