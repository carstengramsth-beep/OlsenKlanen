import math, random
W,H=1400,1000
def svg(lit, tema):
    random.seed(7)
    bg1,bg2 = ("#1f3d1a","#0e2410") if tema=="gron" else ("#7a1218","#3d070b")
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       '<defs>',
       f'<radialGradient id="bg" cx="50%" cy="45%" r="75%"><stop offset="0" stop-color="{bg1}"/><stop offset="1" stop-color="{bg2}"/></radialGradient>',
       '<radialGradient id="glow"><stop offset="0" stop-color="#fff3b0" stop-opacity=".9"/><stop offset=".35" stop-color="#ffd25a" stop-opacity=".35"/><stop offset="1" stop-color="#ffb300" stop-opacity="0"/></radialGradient>',
       '<linearGradient id="lys" x1="0" x2="1"><stop offset="0" stop-color="#8f0f14"/><stop offset=".45" stop-color="#d4232b"/><stop offset="1" stop-color="#7d0c10"/></linearGradient>',
       '<radialGradient id="flamme" cx="50%" cy="70%" r="60%"><stop offset="0" stop-color="#fffbe6"/><stop offset=".5" stop-color="#ffd54a"/><stop offset="1" stop-color="#ff8a00"/></radialGradient>',
       '</defs>', f'<rect width="{W}" height="{H}" fill="url(#bg)"/>']
    # stars / snow
    for _ in range(140):
        x,y,r=random.uniform(0,W),random.uniform(0,H*0.75),random.uniform(0.8,2.6)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fff" opacity="{random.uniform(.25,.8):.2f}"/>')
    # gran branches in top corners
    def gren(x0,y0,ang,L,depth=0):
        x1,y1=x0+L*math.cos(ang),y0+L*math.sin(ang)
        o.append(f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="#4a2e14" stroke-width="{max(2,7-depth*2)}" stroke-linecap="round"/>')
        n=int(L/9)
        for i in range(n):
            t=i/n; px,py=x0+(x1-x0)*t,y0+(y1-y0)*t
            for s in (-1,1):
                a=ang+s*(0.9+random.uniform(-.15,.15)); l=random.uniform(26,40)*(1-t*0.4)*(1 if depth==0 else .8)
                c=random.choice(["#2f6b2a","#3c7d33","#245a22","#4d8f3e"])
                o.append(f'<line x1="{px:.0f}" y1="{py:.0f}" x2="{px+l*math.cos(a):.0f}" y2="{py+l*math.sin(a):.0f}" stroke="{c}" stroke-width="3.2" stroke-linecap="round"/>')
        if depth==0:
            for t in (0.35,0.65):
                px,py=x0+(x1-x0)*t,y0+(y1-y0)*t
                gren(px,py,ang+0.6,L*0.42,1); gren(px,py,ang-0.6,L*0.42,1)
    gren(-20,-10,math.radians(28),430); gren(W+20,-10,math.radians(152),430)
    # baubles on branches
    for (x,y,c) in [(230,150,"#d4232b"),(330,250,"#e8b923"),(1170,150,"#e8b923"),(1070,250,"#d4232b")]:
        o.append(f'<line x1="{x}" y1="{y-40}" x2="{x}" y2="{y-18}" stroke="#ddd" stroke-width="2"/><circle cx="{x}" cy="{y}" r="20" fill="{c}"/><circle cx="{x-6}" cy="{y-6}" r="6" fill="#fff" opacity=".55"/>')
    # wreath (ellipse)
    cx,cy,rx,ry=700,700,330,120
    o.append(f'<ellipse cx="{cx}" cy="{cy+18}" rx="{rx+40}" ry="{ry+40}" fill="#000" opacity=".25"/>')
    for k in range(1400):
        th=random.uniform(0,2*math.pi); rr=random.uniform(-55,55)
        x=cx+(rx+rr)*math.cos(th); y=cy+(ry+rr*0.38)*math.sin(th)
        a=random.uniform(0,2*math.pi); l=random.uniform(18,30)
        c=random.choice(["#2f6b2a","#3c7d33","#245a22","#4d8f3e","#1d4a1b"])
        o.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x+l*math.cos(a):.0f}" y2="{y+l*0.5*math.sin(a):.0f}" stroke="{c}" stroke-width="3" stroke-linecap="round"/>')
    # berries & cones
    for k in range(26):
        th=2*math.pi*k/26+0.1; x=cx+(rx+random.uniform(-25,25))*math.cos(th); y=cy+(ry+random.uniform(-10,10))*math.sin(th)
        if k%3==0: o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="13" ry="9" fill="#6b3d1a"/>')
        else: o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="8" fill="#c8102e"/><circle cx="{x-2:.0f}" cy="{y-3:.0f}" r="2.5" fill="#fff" opacity=".6"/>')
    # candles: back two first, then front two (order by y)
    pos=[(cx-230,cy-75),(cx+230,cy-75),(cx-150,cy+70),(cx+150,cy+70)]
    # lighting order: 1st advent = left-back? use order 0,1,2,3 by index list
    order=[2,0,1,3]
    tændte=set(order[:lit])
    for i,(x,y) in sorted(enumerate(pos), key=lambda e:e[1][1]):
        h=230 if y<cy else 250; w=56
        top=y-h
        o.append(f'<rect x="{x-w/2}" y="{top}" width="{w}" height="{h}" rx="8" fill="url(#lys)"/>')
        o.append(f'<ellipse cx="{x}" cy="{top}" rx="{w/2}" ry="9" fill="#e23a40"/>')
        o.append(f'<line x1="{x}" y1="{top}" x2="{x}" y2="{top-16}" stroke="#222" stroke-width="3"/>')
        if i in tændte:
            o.append(f'<circle cx="{x}" cy="{top-40}" r="95" fill="url(#glow)"/>')
            o.append(f'<path d="M{x} {top-78} C{x+20} {top-48} {x+16} {top-14} {x} {top-12} C{x-16} {top-14} {x-20} {top-48} {x} {top-78}Z" fill="url(#flamme)"/>')
            o.append(f'<path d="M{x} {top-52} C{x+7} {top-36} {x+6} {top-18} {x} {top-17} C{x-6} {top-18} {x-7} {top-36} {x} {top-52}Z" fill="#fff" opacity=".85"/>')
    o.append('</svg>')
    return "\n".join(o)
for tema in ("gron","roed"):
    for lit in range(5):
        open(f"advent-{tema}-{lit}.svg","w").write(svg(lit,tema))
