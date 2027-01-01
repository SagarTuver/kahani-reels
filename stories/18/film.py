import json,sys,subprocess,os
from lib import *
J=json.load(open("tl.json"));G=J["segs"];T=J["T"];FPS=30
first={}
for g in G:first.setdefault(g["sc"],g["t"])
from script import PRE
ST={k:(0 if k==1 else first[k]-.18-PRE.get(k,0)) for k in first};EN={k:ST.get(k+1,T) for k in ST}
def gs(sc):return [g for g in G if g["sc"]==sc]
BG={}
def bg(n,**k):
    q=n+str(sorted(k.items()))
    if q not in BG:BG[q]=backdrop(n,**k)
    return BG[q]
def paint(c,s,x=0,y=0,z=1,cx=540,cy=900):
    c.save();c.translate(cx,cy);c.scale(z,z);c.translate(-cx+x,-cy+y);c.set_source_surface(s);c.get_source().set_filter(C.FILTER_BILINEAR if z!=1 else C.FILTER_FAST);c.paint();c.restore()
def zoom(c,z,cx,cy):c.translate(cx,cy);c.scale(z,z);c.translate(-cx,-cy)
def subs(c,t,y=1415):
    for g in G:
        if max(ST[g["sc"]],g["t"]-.08)<=t<min(EN[g["sc"]],g["t"]+g["d"]+.22):
            w=[x.strip("।.") for x in g["text"].split()];L=[len(x)+1.5 for x in w];q=(t-g["t"])/g["d"]*sum(L);a=0;act=-1
            for i,l in enumerate(L):
                if a<=q<a+l:act=i
                a+=l
            text(c,w,540,SUBY.get(g["sc"],y),78,900,active=act,scale=lerp(.9,1,ease((t-g["t"]+.08)/.16)))
def badge(c,s,q,x=540,y=330):
    e=ease(q/.25);
    if e<=0:return
    c.save();c.translate(x,y);c.scale(.7+.3*e,.7+.3*e);rr(c,-190,-62,380,124,62);col(c,"#1d1433",.82*e);c.fill();c.restore();text(c,s,x,y+18,76,600,a=e,stroke=0,fg="#ffd23f")
def rays(c,x,y,t,a):
    c.save();c.translate(x,y);c.rotate(t*.12)
    for i in range(14):
        c.rotate(2*pi/14);c.move_to(0,0);c.line_to(-130,-1500);c.line_to(130,-1500);c.close_path()
    col(c,"#fff6cf",a);c.fill();c.restore()

def lip(t,who):
    """mouth opening 0..1 for this speaker now (use as face(talk=...) or person(open_=...))"""
    for g in G:
        if g["who"]==who and g["t"]<=t<g["t"]+g["d"]:return .25+.6*abs(sin(t*13))
    return 0
# ---- story 18: खाली गमले को मफ़लर? (a marigold seed in a winter terrace pot, a curious sparrow, a boy who gives his muffler to the pot for his grandmother's flower)
SUBY={6:1480}
INK="#22161c"
def u(t,sc):return (t-ST[sc])/(EN[sc]-ST[sc])
def blink(t,o=0):return (t+o)%2.3<.11
def ell(c,x,y,rx,ry):
    c.save();c.translate(x,y);c.scale(rx,ry);circ(c,0,0,1);c.restore()
def noodle(c,x,y,bx,by,ex,ey,k,w=20,glove="#ffffff"):
    c.set_line_cap(1)
    for o,q in((10,INK),(0,k)):c.set_line_width(w+o);col(c,q);c.move_to(x,y);c.curve_to(bx,by,bx,by,ex,ey);c.stroke()
    col(c,INK);circ(c,ex,ey,31);c.fill();col(c,glove);circ(c,ex,ey,25);c.fill()
def shadow(c,x,y,w,a=.3):ell(c,x,y,w,w*.13);col(c,"#0a2030",a);c.fill()
def heart(c,x,y,s,k="#ff3f6c",o=8):
    for w,q in((o,INK),(0,k)):
        c.new_path();c.move_to(x,y+s*.9);c.curve_to(x-s*1.5,y-s*.1,x-s*.8,y-s*1.1,x,y-s*.35);c.curve_to(x+s*.8,y-s*1.1,x+s*1.5,y-s*.1,x,y+s*.9);c.close_path();col(c,q)
        if w:c.set_line_width(w*2);c.set_line_join(1);c.stroke()
        else:c.fill()
def lines(c,x,y,r0,t,k="#ffffff",a=.35,n=18):
    col(c,k,a);r=random.Random(int(t*12))
    for i in range(n):
        q=2*pi*i/n+r.uniform(-.06,.06);d=.035;R0=r0+r.uniform(0,90);poly(c,[(x+R0*cos(q),y+R0*sin(q)),(x+1500*cos(q-d),y+1500*sin(q-d)),(x+1500*cos(q+d),y+1500*sin(q+d))]);c.fill()


RED="#d9363e";RED2="#a81f35";CREAM="#fff1d0";CLAY="#cf6a3c";CLAY2="#a54a2a"
def both(c,k,w=18):
    """ink outline + fill of the current path"""
    c.set_line_join(1);c.set_line_width(w);col(c,INK);c.stroke_preserve();col(c,k);c.fill()
def terrace(tod="fog"):
    """winter roof terrace: fog | dusk | sun"""
    if tod in BG:return BG[tod]
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s)
    sky={"fog":[(0,"#7f9cc4"),(.45,"#c3cfe0"),(.66,"#f0dfdc")],"dusk":[(0,"#2c3a72"),(.4,"#7b6aa6"),(.66,"#f0a08c")],"sun":[(0,"#37a6e8"),(.4,"#9fe0f5"),(.66,"#fff0b8")]}[tod]
    grad(c,0,0,0,H,sky);c.paint()
    k={"fog":("#a3b0cc","#dfe3ee","#8b9abb"),"dusk":("#6c5a98","#ffd27a","#51437f"),"sun":("#f0b48a","#fff6d8","#dd8f6c")}[tod]
    if tod=="sun":glow(c,820,420,520,"#fff6b0",.9);col(c,"#fff8cf");circ(c,820,420,90);c.fill()
    else:glow(c,800,560,360,"#fff3e0",.55);col(c,"#fff3e0",.7);circ(c,800,560,62);c.fill()
    town(c,960,k[0],k[1],seed=5);town(c,1040,k[2],k[1],seed=8)
    if tod=="fog":
        for i in range(5):cloud(c,120+i*230,800+(i%2)*90,2.1,"#eef1f7",.45)
    # parapet with cut-out pattern
    w={"fog":("#c98f86","#e0aba0","#96656a"),"dusk":("#8a5a86","#a5709a","#5c3b68"),"sun":("#f08f6a","#ffb088","#c9603f")}[tod]
    col(c,INK);c.rectangle(-10,940,1100,24);c.fill();col(c,w[1]);c.rectangle(-10,950,1100,44);c.fill();col(c,INK);c.rectangle(-10,994,1100,9);c.fill();col(c,w[0]);c.rectangle(-10,1003,1100,250);c.fill()
    for i in range(8):
        for d in(0,1,2,3):c.save();c.translate(70+i*136,1122);c.rotate(d*pi/2);ell(c,0,-42,20,34);col(c,w[2]);c.fill();c.restore()
    fl={"fog":("#b9a7a8","#8d7c88"),"dusk":("#6d5480","#3f3258"),"sun":("#ffd59a","#dd9a68")}[tod]
    col(c,INK);c.rectangle(0,1246,W,12);c.fill();grad(c,0,1250,0,H,[(0,fl[0]),(1,fl[1])]);c.rectangle(0,1256,W,H);c.fill()
    c.set_line_width(5);col(c,INK,.15)
    for i in range(9):c.move_to(540+(i-4)*170,1256);c.line_to(540+(i-4)*420,H)
    for y in(1330,1450,1640):c.move_to(0,y);c.line_to(W,y)
    c.stroke();BG[tod]=s;return s
def soilbg():
    if "soil" in BG:return BG["soil"]
    s=C.ImageSurface(C.FORMAT_RGB24,W,H+200);c=C.Context(s);grad(c,0,0,0,H+200,[(0,"#7a4630"),(.5,"#4e2a2a"),(1,"#2a1626")]);c.paint();r=random.Random(3)
    for i in range(120):col(c,r.choice(["#8f5638","#3a1e24","#a56a44"]),.5);ell(c,r.random()*W,r.random()*2100,r.uniform(6,26),r.uniform(5,15));c.fill()
    for i in range(16):
        x,y,q=r.random()*W,r.random()*2100,r.uniform(28,62)
        if 200<x<880 and 400<y<1500:continue
        ell(c,x,y,q*1.25,q);both(c,r.choice(["#a9988f","#8a7f86","#c2a88c"]),12);col(c,"#ffffff",.25);ell(c,x-q*.3,y-q*.35,q*.45,q*.2);c.fill()
    c.set_line_cap(1)
    for i in range(7):
        x=60+i*170;c.set_line_width(7);col(c,"#c99a6c",.55);c.move_to(x,0);c.curve_to(x+60,110,x-60,190,x+30*sin(i*3),290);c.stroke()
    BG["soil"]=s;return s
def knit(c,y0,y1,f0,f1,n=14,sag=0):
    """knitted band between two heights; f(y) = half width"""
    def path():
        c.new_path();c.move_to(-f0,y0);c.curve_to(-f0*.5,y0+sag,f0*.5,y0+sag,f0,y0);c.curve_to(f0+22,y0+10,f1+22,y1-10,f1,y1);c.curve_to(f1*.5,y1+sag,-f1*.5,y1+sag,-f1,y1);c.curve_to(-f1-22,y1-10,-f0-22,y0+10,-f0,y0);c.close_path()
    path();both(c,RED);c.save();path();c.clip();c.set_line_width(9);col(c,RED2)
    for i in range(-n,n+1):c.move_to(i*f0/n*1.05,y0-10);c.line_to(i*f0/n*1.05+10,y1+50)
    c.stroke();c.set_line_width(20);col(c,CREAM);q=(y0+y1)/2;c.move_to(-f0-30,q-16);c.curve_to(-f0*.5,q+sag-16,f0*.5,q+sag-16,f0+30,q-16);c.stroke();c.restore();c.new_path()
def tail(c,x,y,l,t,w=84,a=.1):
    """hanging end of the muffler with fringe"""
    c.save();c.translate(x,y);c.rotate(a+.06*sin(t*3))
    for i in range(5):c.set_line_cap(1);X=-w/2+10+i*(w-20)/4;c.set_line_width(18);col(c,INK);c.move_to(X,l-6);c.line_to(X+4*sin(t*4+i),l+36);c.stroke();c.set_line_width(8);col(c,CREAM);c.move_to(X,l-6);c.line_to(X+4*sin(t*4+i),l+36);c.stroke()
    rr(c,-w/2,0,w,l,14);both(c,RED)
    for q,k in((l-52,CREAM),(l-86,CREAM)):c.rectangle(-w/2,q,w,16);col(c,k);c.fill()
    c.restore()
def pot(c,x,y,s,t,muf=1,cut=0,front=None):
    """terracotta pot, origin = base centre, 560 high, rim 560 wide. cut: window into the soil, front(c) draws inside it"""
    c.save();c.translate(x,y);c.scale(s,s);ell(c,10,4,250,30);col(c,"#1a1020",.3);c.fill()
    ell(c,0,-520,262,40);both(c,"#5a3326")
    for i in range(12):r=random.Random(i);col(c,"#7a4a34");ell(c,-210+i*38,-522+r.uniform(-14,10),22,9);c.fill()
    c.new_path();c.move_to(-240,-470);c.line_to(-176,-16);c.curve_to(-170,8,170,8,176,-16);c.line_to(240,-470);c.close_path();both(c,CLAY);c.save();c.move_to(-240,-470);c.line_to(-176,0);c.line_to(176,0);c.line_to(240,-470);c.close_path();c.clip();col(c,CLAY2);c.move_to(130,-480);c.line_to(90,20);c.line_to(260,20);c.line_to(260,-480);c.fill();col(c,"#f09a68",.7);rr(c,-190,-440,26,400,13);c.fill();c.restore();c.new_path()
    if cut:
        c.save();rr(c,-178,-452,356,420,90);col(c,INK);c.fill();rr(c,-166,-440,332,396,80);c.clip();grad(c,0,-440,0,0,[(0,"#7a4630"),(1,"#33191f")]);c.paint();front(c);c.restore();c.new_path()
    c.new_path();c.move_to(-280,-520);c.curve_to(-200,-476,200,-476,280,-520);c.line_to(268,-440);c.curve_to(190,-398,-190,-398,-268,-440);c.close_path();both(c,"#e07c48")
    if muf:
        knit(c,-372,-262,232,214,sag=40);tail(c,96,-312,200,t);rr(c,44,-356,108,92,32);both(c,RED);c.set_line_width(8);col(c,RED2);c.move_to(72,-340);c.line_to(78,-282);c.move_to(100,-342);c.line_to(104,-280);c.move_to(126,-338);c.line_to(128,-284);c.stroke()
    c.restore()
def seed(c,x,y,s,t,crack=0,hands=None,rot=0,leg=1,**f):
    """little seed: plump brown drop with a striped cap; origin = centre"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    if leg:
        for m in(-1,1):c.set_line_cap(1);c.set_line_width(30);col(c,INK);c.move_to(m*50,150);c.line_to(m*56,205);c.line_to(m*80,207);c.stroke();c.set_line_width(14);col(c,"#f0c07a");c.move_to(m*50,150);c.line_to(m*56,205);c.line_to(m*80,207);c.stroke()
    if hands:
        for m,h in zip((-1,1),hands):noodle(c,m*140,40,m*(200),h[1]*.4+70,h[0],h[1],"#f0c07a",14,"#ffe3b0")
    def p():
        c.new_path();c.move_to(0,-225);c.curve_to(60,-170,168,-110,165,20);c.curve_to(160,130,80,176,0,176);c.curve_to(-80,176,-160,130,-165,20);c.curve_to(-168,-110,-60,-170,0,-225);c.close_path()
    p();both(c,"#dc9a4e",24);c.save();p();c.clip();col(c,"#8a4f2c");c.move_to(-180,-88);c.curve_to(-90,-130,-60,-60,0,-98);c.curve_to(60,-60,90,-130,180,-88);c.line_to(180,-240);c.line_to(-180,-240);c.fill();col(c,"#f5c47e",.8);ell(c,-96,70,24,60);c.fill()
    if crack:c.set_line_width(12);col(c,INK);c.move_to(4,-225);c.line_to(-14,-180);c.line_to(16,-150);c.line_to(-6,-112);c.stroke()
    c.restore();c.new_path()
    if crack:
        g=ease(crack);c.set_line_cap(1)
        for w,k in((34,INK),(18,"#9be04a")):c.set_line_width(w);col(c,k);c.move_to(2,-212);c.curve_to(10,-250,-16*g,-260-50*g,10,-225-110*g);c.stroke()
        for m in(-1,1):c.save();c.translate(10,-225-110*g);c.rotate(m*.9);ell(c,0,-34*g-4,20*g+4,38*g+4);both(c,"#9be04a",13);c.restore()
    for m in(-1,1):ell(c,m*104,50,22,14);col(c,"#ff8a6a",.6);c.fill()
    face(c,0,6,1.15,gap=54,**f);c.restore()
def sparrow(c,x,y,s,t,rot=0,wings=0,body=1,talk=0,**f):
    """round brown sparrow, front view, origin = feet, about 330 high"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);f.setdefault("brow",-.3)
    if body:
        c.set_line_cap(1)
        for m in(-1,1):
            for w,k in((18,INK),(8,"#f0963c")):
                c.set_line_width(w);col(c,k);c.move_to(m*40,-30);c.line_to(m*40,0)
                for d in(-20,0,20):c.move_to(m*40,0);c.line_to(m*40+d,8)
                c.stroke()
    for m in(-1,1):
        c.save();c.translate(m*128,-170);c.rotate(-m*(.25+wings*(1.2+.6*sin(t*32))));c.new_path();c.move_to(-m*20,-40);c.curve_to(m*60,-50,m*84,50,m*24,150);c.curve_to(0,110,-m*30,60,-m*20,-40);c.close_path();both(c,"#7d4a2e");c.set_line_width(9);col(c,"#f2d9a8");c.move_to(0,20);c.line_to(m*36,40);c.stroke();c.restore()
    for a in(-.35,0,.35):c.save();c.translate(0,-318);c.rotate(a);ell(c,0,-16,11,30);both(c,"#8d5536",14);c.restore()
    ell(c,0,-175,150,152);both(c,"#a9683f",20);c.save();ell(c,0,-175,150,152);c.clip();ell(c,0,-70,118,112);col(c,"#fbe6c6");c.fill();c.restore();c.new_path()
    for m in(-1,1):ell(c,m*62,-212,58,60);col(c,"#f2d3a0");c.fill();ell(c,m*108,-150,20,13);col(c,"#ff8a6a",.7);c.fill()
    face(c,0,-212,1.0,gap=54,**dict(f,talk=0,mood=0));col(c,"#fbe6c6");ell(c,0,-136,46,24);c.fill()
    o=62*talk;c.translate(0,-164)
    if talk>.06:poly(c,[(-34,6),(34,6),(0,34+o)]);both(c,"#d9731a",13);poly(c,[(-18,8),(18,8),(0,14+o*.7)]);col(c,"#7a1d2a");c.fill()
    c.new_path();c.move_to(-42,4);c.curve_to(-24,-30,24,-30,42,4);c.curve_to(16,14,8,24,0,34);c.curve_to(-8,24,-16,14,-42,4);c.close_path();both(c,"#ffb03a",13);c.restore()
BS="#c98d60";BS2="#ad7148"
def boy(c,x,y,s,t,arms=(None,None),talk=0,muf=0,cold=0,tilt=0,**f):
    """front view of the boy: tousled hair, mustard sweater with a zigzag; origin = chin"""
    c.save();c.translate(x+cold*4*sin(t*46),y);c.scale(s,s);c.set_line_cap(1);SW="#f0b429"
    c.new_path();c.move_to(-76,14);c.curve_to(-170,26,-205,80,-216,190);c.line_to(-240,1100);c.line_to(240,1100);c.line_to(216,190);c.curve_to(205,80,170,26,76,14);c.close_path();both(c,SW,22)
    c.set_line_width(20)
    for k,yy in(("#1e8f8a",96),("#ffffff",136),("#1e8f8a",176)):
        col(c,k);c.move_to(-212,yy)
        for i in range(1,11):c.line_to(-206+i*41.2,yy+(26 if i%2 else 0))
        c.stroke()
    rr(c,-50,-34,100,80,24);both(c,BS2);rr(c,-76,8,152,44,22);both(c,"#1e8f8a",16)
    c.save();c.rotate(tilt)
    for m in(-1,1):circ(c,m*166,-124,34);both(c,"#e08a68" if cold else BS2)
    ell(c,0,-165,178,178);both(c,"#33201f",20);ell(c,0,-122,158,140);col(c,BS);c.fill()
    c.save();ell(c,0,-160,178,176);c.clip();c.new_path();c.move_to(-190,-140);c.line_to(-130,-196);c.line_to(-112,-168);c.line_to(-60,-214);c.line_to(-36,-180);c.line_to(20,-222);c.line_to(50,-182);c.line_to(100,-206);c.line_to(122,-166);c.line_to(190,-140);c.line_to(190,-360);c.line_to(-190,-360);c.close_path();col(c,"#33201f");c.fill();c.restore();c.new_path()
    for a in(-.5,-.1,.35):c.save();c.translate(a*120,-325);c.rotate(a);poly(c,[(-22,14),(0,-44),(22,14)]);col(c,"#33201f");c.fill();c.restore()
    for m in(-1,1):ell(c,m*104,-72,28,18);col(c,"#ff6a5a",.55+.2*cold);c.fill()
    face(c,0,-122,1.12,gap=62,talk=talk,**f);ell(c,0,-84,20,15);col(c,"#e8604e" if cold else BS2);c.fill();c.restore()
    if muf:
        k=ease(muf);c.save();c.scale(lerp(1.5,1,k),1);knit(c,-22,66,150,160,n=10,sag=34);tail(c,-86,40,130,t,76);rr(c,-132,10,96,80,30);both(c,RED);c.restore()
    for m,h in zip((-1,1),arms):
        if h:
            bx,by=(m*190+h[0])/2+m*50,(110+h[1])/2+50
            for w,k in((88,INK),(66,SW)):c.set_line_width(w);col(c,k);c.move_to(m*176,110);c.curve_to(bx,by,bx,by,*h);c.stroke()
            circ(c,h[0],h[1],46);both(c,BS,20)
    c.restore()
def dadi(c,x,y,s,t,arms=(None,None),**f):
    """front view of the grandmother: silver hair, round glasses, violet shawl; origin = chin"""
    c.save();c.translate(x,y);c.scale(s,s);c.set_line_cap(1)
    c.new_path();c.move_to(-90,0);c.curve_to(-220,40,-240,140,-250,1600);c.line_to(250,1600);c.curve_to(240,140,220,40,90,0);c.close_path();both(c,"#7a4bb5",22)
    c.set_line_width(14);col(c,"#ffd05a");c.move_to(-30,90);c.line_to(0,1600);c.stroke();poly(c,[(-80,10),(0,110),(80,10)]);both(c,"#fff6ea",16)
    for i in range(6):col(c,"#ffd05a");circ(c,-170+(i%2)*40,130+i*64,11);c.fill();circ(c,110+(i%2)*40,130+i*64,11);c.fill()
    circ(c,0,-346,62);both(c,"#e9e6ee",20);rr(c,-46,-34,92,60,20);both(c,"#b57e58",16)
    for m in(-1,1):circ(c,m*160,-120,30);both(c,"#b57e58",18);circ(c,m*164,-82,11);col(c,"#ffd05a");c.fill()
    ell(c,0,-160,174,172);both(c,"#e9e6ee",20);ell(c,0,-118,152,136);col(c,"#c8916a");c.fill()
    c.save();ell(c,0,-160,172,170);c.clip();c.new_path();c.move_to(-180,-130);c.curve_to(-130,-190,-50,-226,0,-240);c.curve_to(50,-226,130,-190,180,-130);c.line_to(180,-350);c.line_to(-180,-350);c.close_path();col(c,"#e9e6ee");c.fill();c.restore();c.new_path()
    face(c,0,-122,1.08,gap=62,**f);c.set_line_width(9);col(c,"#8a3b4a")
    for m in(-1,1):circ(c,m*67,-122,56);c.stroke();ell(c,m*108,-62,24,15);col(c,"#ff7a6a",.5);c.fill();col(c,"#8a3b4a")
    c.move_to(-12,-126);c.line_to(12,-126);c.stroke();ell(c,0,-82,17,13);col(c,"#b57e58");c.fill()
    for m,h in zip((-1,1),arms):
        if h:
            for w,k in((84,INK),(62,"#7a4bb5")):c.set_line_width(w);col(c,k);c.move_to(m*180,130);c.curve_to(m*230,(130+h[1])/2+60,m*200,(130+h[1])/2+60,*h);c.stroke()
            circ(c,h[0],h[1],42);both(c,"#c8916a",18)
    c.restore()
def leafy(c,x,y,a,l,k="#3fae49"):
    c.save();c.translate(x,y);c.rotate(a);c.new_path();c.move_to(0,0);c.curve_to(-l*.42,-l*.3,-l*.3,-l*.8,0,-l);c.curve_to(l*.3,-l*.8,l*.42,-l*.3,0,0);c.close_path();both(c,k,16);c.set_line_width(7);col(c,"#1f7a38");c.move_to(0,-l*.1);c.line_to(0,-l*.8);c.stroke();c.restore()
def marigold(c,x,y,s,t,open_=1,face_=1,**f):
    """orange marigold head; open_ 0 bud .. 1 full bloom"""
    c.save();c.translate(x,y);c.rotate(.05*sin(t*3));c.scale(s,s)
    for r0,n,k in((190,16,"#f26a12"),(152,14,"#ff8a1a"),(116,12,"#ffa52a")):
        q=r0*open_;
        for i in range(n):a=2*pi*i/n+r0;circ(c,q*.84*cos(a),q*.84*sin(a),q*.24+4);col(c,INK);c.set_line_width(14);c.stroke()
        for i in range(n):a=2*pi*i/n+r0;circ(c,q*.84*cos(a),q*.84*sin(a),q*.24+4);col(c,k);c.fill()
        circ(c,0,0,q*.86);col(c,k);c.fill()
    circ(c,0,0,100*open_);both(c,"#ffc94a",12)
    if face_:
        for m in(-1,1):ell(c,m*72,26,15,10);col(c,"#ff7a4a",.7);c.fill()
        face(c,0,-16,.8,gap=46,**f)
    c.restore()
def puff(c,x,y,t,o=0,s=1):
    q=((t+o)*.8)%1;[(col(c,"#ffffff",.45*(1-q)),circ(c,x+(90*q+dx)*s,y-50*q+dy,r*(.5+q)),c.fill()) for dx,dy,r in((0,0,22),(26,-12,28),(54,0,20))]
def dust(c,t,n=26,k="#ffffff",a=.7,sp=40):
    for i in range(n):r=random.Random(i);col(c,k,a*r.uniform(.3,1));circ(c,(r.random()*W+t*sp*r.uniform(.4,1.4))%W,(r.random()*H+t*sp*.9*r.uniform(.5,1.5))%H,r.uniform(3,8));c.fill()
def s1(c,t):
    """foggy terrace: an empty pot wears a muffler, a sparrow stares"""
    p=u(t,1);paint(c,terrace("fog"));zoom(c,1.0+.07*ease(p),540,1000)
    hop=-46*abs(sin(t*7))*(t<.9);pot(c,540,1350,1.0,t)
    look=(.1,1) if (t%1.6)>.5 else (.9,.6)
    sparrow(c,540,846+hop,1.02,t,rot=.1*sin(t*4),wings=1 if t<.9 else .1,talk=max(lip(t,"P"),.7 if t<.12 else 0),look=look,brow=-.5,blink=blink(t,.5))
    dust(c,t);c.identity_matrix()
    text(c,"खाली गमले को",540,240,136,1060,fg="#ffffff",st="#8c1230",stroke=20);text(c,"मफ़लर?",540,408,176,1060,fg="#ffe14d",st="#8c1230",stroke=24)
def s2(c,t):
    """down into the soil: the seed shouts back"""
    p=u(t,2);e=t-ST[2];k=ease(e/.35);c.save();c.translate(0,900*(1-k));paint(c,soilbg(),0,0);glow(c,540,820,620,"#ffb060",.35)
    j=12*sin(t*30)*(lip(t,"N")>0);seed(c,540,880-30*abs(sin(t*9)),1.95,t,hands=((-235,-150+j),(235,-150-j)),look=(.1,-1),brow=.35,mood=-.2,talk=lip(t,"N"));c.restore()
    if k<1:
        c.save();c.translate(0,-1020*k);c.rectangle(0,0,W,1020);c.clip();c.new_path();paint(c,terrace("fog"));pot(c,540,1350,1.07,t);c.restore()
def s3(c,t):
    """from below, through the hole: the sparrow looks in against the pale sky"""
    p=u(t,3);e=t-ST[3];paint(c,soilbg());z=1+.1*ease(p);zoom(c,z,540,780);X,Y,R0=540,770,470
    c.new_path()
    for i in range(61):a=i*pi/30;r=R0+22*sin(a*9)+14*sin(a*17);(c.move_to if i==0 else c.line_to)(X+r*cos(a),Y+r*sin(a))
    c.close_path();c.set_line_width(60);col(c,"#2a1420");c.stroke_preserve();c.save();c.clip();grad(c,0,300,0,1250,[(0,"#dfe8f4"),(1,"#9fb6d8")]);c.paint();rays(c,540,770,t*2,.25)
    d=90*(1-ease(e/.25));sparrow(c,540,1290+d,2.5,t,rot=.12*sin(t*5),body=0,talk=lip(t,"P"),look=(0,.7),brow=-.9,blink=blink(t,1.1));c.restore();c.new_path()
    for i in range(7):q=(t*.9+i*.31)%1;col(c,"#8f5638",1-q);circ(c,300+i*85,1180+q*420,9);c.fill()
def s4(c,t):
    """far away and small in a huge dark"""
    p=u(t,4);e=t-ST[4];paint(c,soilbg());col(c,"#120818",.72);c.paint();z=lerp(1.28,.95,ease(p));zoom(c,z,540,900)
    c.new_path();c.move_to(490,-400);c.line_to(590,-400);c.line_to(760,1200);c.line_to(320,1200);c.close_path();g=C.LinearGradient(0,0,0,1200);g.add_color_stop_rgba(0,*rgb("#dfe8ff",.35));g.add_color_stop_rgba(1,*rgb("#dfe8ff",0));c.set_source(g);c.fill()
    glow(c,540,960,380,"#ffb97a",.35);seed(c,540,985,.98,t,hands=((-96,120),(96,120)),look=(.5*sin(t*2),-.6),brow=-1,mood=-.9,talk=lip(t,"N")*.7,tear=(t*.7)%1+.01)
def s5(c,t):
    """a shadow climbs the wall; the sparrow dives into the muffler"""
    p=u(t,5);e=t-ST[5];paint(c,terrace("dusk"));zoom(c,1.1,540,1100)
    k=ease(e/1.4);c.push_group();boy(c,lerp(1400,850,k),880-10*abs(sin(t*8)),1.25,t);m=c.pop_group();col(c,"#1b1238",.9);c.mask(m)
    q=ease((e-.55)/.3);pot(c,420,1330,1.0,t,muf=0)
    c.save();c.rectangle(0,0,W,1076 if q>.1 else H);c.clip();c.new_path();sparrow(c,420,lerp(830,1092,q)-70*sin(pi*q),lerp(.92,.78,q),t,wings=1,look=(1,-.3),brow=-.9,talk=lip(t,"P"),blink=False);c.restore();c.new_path()
    c.save();c.translate(420,1330);knit(c,-372,-262,232,214,sag=40);tail(c,96,-312,200,t);rr(c,44,-356,108,92,32);both(c,RED);c.restore()
def s6(c,t):
    """the boy, without a muffler, tucks the pot in"""
    p=u(t,6);e=t-ST[6];paint(c,terrace("dusk"),0,-60,1.25,540,900);zoom(c,1+.05*ease(p),540,900)
    c.translate(0,-60)
    boy(c,540,770,1.28,t,talk=lip(t,"B"),cold=1,look=(0,.9),brow=-.5,mood=.7,tilt=.05*sin(t*3),blink=blink(t,.7))
    col(c,INK);c.rectangle(-60,1630,1200,500);c.fill();col(c,"#a5683e");c.rectangle(-60,1644,1200,500);c.fill();col(c,"#7d4a2e");c.rectangle(-60,1730,1200,14);c.fill();c.rectangle(-60,1850,1200,14);c.fill()
    pot(c,540,1665,1.25,t)
    # hands on the muffler
    for m in(-1,1):
        hx,hy=540+m*(262+5*sin(t*9)),1262+7*sin(t*9+m);c.set_line_cap(1)
        for w,k in((112,INK),(86,"#f0b429")):c.set_line_width(w);col(c,k);c.move_to(540+m*300,930);c.curve_to(540+m*420,1050,540+m*410,1180,hx+m*26,hy-10);c.stroke()
        circ(c,hx,hy,58);both(c,BS,22)
    puff(c,625,820,t);puff(c,625,820,t,.6);dust(c,t,18,"#dfe6ff",.5)
def s7(c,t):
    """cut-away pot at night: sparrow above, seed below; water and warmth arrive, the seed cracks open"""
    p=u(t,7);e=t-ST[7];paint(c,terrace("dusk"));zoom(c,1+.07*ease(p),540,1000);g=ease((e-.9)/.9)
    def ins(c):
        glow(c,0,-230,260,"#ffd36a",.3+.6*g);seed(c,0,-205,.62,t,crack=g,leg=0,look=(0,-1),brow=-.5,mood=-.2+1.2*g)
        for i in range(8):q=(t*.8+i*.37)%1;X=-140+i*40;col(c,"#8fdcff",.9);ell(c,X,-440+q*400,6,11);c.fill()
    pot(c,540,1375,1.42,t,muf=0,cut=1,front=ins)
    sparrow(c,540,655,1.02,t,rot=.06*sin(t*5),look=(0,1),brow=-.4,talk=lip(t,"P"),blink=blink(t,.2))
def plant(c,x,y,g,t,s=1,**f):
    """grows with g 0..1 from the soil at (x,y)"""
    h=430*ease(g/.75)*s;c.set_line_cap(1)
    if h<4:return x,y
    tx=x+18*sin(t*2)
    for w,k in((38,INK),(20,"#4fbf4f")):c.set_line_width(w*s);col(c,k);c.move_to(x,y);c.curve_to(x-26*s,y-h*.4,x+26*s,y-h*.7,tx,y-h);c.stroke()
    for i,(q,m) in enumerate(((.25,-1),(.42,1),(.62,-1),(.72,1))):
        l=ease((g-.15-q*.5)/.25)*130*s
        if l>6:leafy(c,x+(-10 if q<.5 else 8)*s,y-h*q,m*(1.05+.07*sin(t*4+i)),l)
    b=ease((g-.55)/.45)
    if g>.3:marigold(c,tx,y-h,s*.95,t,open_=.16+.84*b,face_=b>.7,**f)
    return tx,y-h
def s8(c,t):
    """days run by behind the pot, the flower opens, boy and grandmother rush in"""
    p=u(t,8);e=t-ST[8];g=clamp(e/1.35)
    paint(c,terrace("dusk"));k=ease(e/.6)
    c.push_group();paint(c,terrace("sun"));c.pop_group_to_source();c.paint_with_alpha(k)
    rays(c,540,640,t*4,.25*k)
    for i in range(2):
        a=e*4.4+i*pi
        if e<.85:x,y=540+620*cos(a+pi),760+560*sin(a+pi);glow(c,x,y,200,"#fff3a0" if i else "#dfe6ff",.8);col(c,"#fff6c0" if i else "#eef2ff");circ(c,x,y,56);c.fill()
    zoom(c,1+.03*ease(p),540,1000);j=ease((e-1.2)/.35)
    if j>0:
        boy(c,lerp(-260,168,j),1130-24*abs(sin(t*10)),.98,t,arms=(None,(215,-10+14*sin(t*16))),talk=lip(t,"B"),look=(.9,-.5),brow=-.5,mood=1)
        dadi(c,lerp(1340,912,j),1125,.98,t,arms=((-20,60),(20,60)),look=(-.9,-.5),brow=-.7,mood=1,blink=blink(t,.4))
    pot(c,540,1375,.68,t);plant(c,540,1018,g,t,1.12,mood=1,brow=-.3,look=(.5*sin(t*3),.2),blink=blink(t,1.3))
    if e>.9:
        for i in range(16):q=(e-.9)*.8;a=i*pi/8;r=200+480*q;col(c,("#ffc61a","#ffffff","#ff7a3a")[i%3],max(0,1-q));circ(c,540+r*cos(a),500+r*sin(a),11);c.fill()
def s9(c,t):
    """the flower lays the muffler round the boy's neck"""
    p=u(t,9);e=t-ST[9];paint(c,terrace("sun"),60,0,1.35,540,700);zoom(c,1+.06*ease(p),540,900);k=ease((e-.15)/.6)
    dadi(c,905,870,.72,t,look=(-.8,.3),brow=-.6,mood=1,blink=blink(t,.9))
    boy(c,650,1090,1.28,t,look=(-.9,-.15) if e<1.5 else (-.2,.1),brow=-.5,mood=1,blink=e>1.55,muf=k if k>.05 else 0,tilt=-.09*k)
    # stem and flower lean in from the left
    fx,fy=lerp(190,270,k),690;c.set_line_cap(1)
    for w,kk in((58,INK),(34,"#4fbf4f")):c.set_line_width(w);col(c,kk);c.move_to(190,2000);c.curve_to(60,1350,120,980,fx,fy);c.stroke()
    leafy(c,118,1290,-1.0,210);q=.08*sin(t*5)
    for w,kk in((44,INK),(24,"#4fbf4f")):c.set_line_width(w);col(c,kk);c.move_to(120,1120);c.curve_to(230,1200,330,1190,lerp(330,460,k),lerp(1010,1120,k));c.stroke()
    leafy(c,lerp(320,440,k),lerp(1030,1130,k),1.15+q,150)
    marigold(c,fx,fy,1.35,t,talk=lip(t,"N"),mood=1,brow=-.3,look=(.9,.3))
    sparrow(c,650,715+(-60*(1-ease((e-.7)/.3)) if e>.7 else -900),.5,t,wings=1 if e<1.1 else 0,look=(-.3,.5))
    if e>.8:
        for i in range(4):q=((e-.8)*.6+i*.25)%1;heart(c,420+i*95+20*sin(t*3+i),560-q*330,26*(1-q*.4),o=6)
SC={i:globals()[f"s{i}"] for i in ST}
def frame(sc,t,surf=None):
    s=surf or C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);c.save();SC[sc](c,t);c.restore()
    subs(c,t);s.flush();return s
if __name__=="__main__":
    if sys.argv[1]=="still":
        for a in sys.argv[2:]:
            t=float(a);sc=[k for k in ST if ST[k]<=t<EN[k]][0];frame(sc,t).write_to_png(f"st_{t:05.1f}.png")
    else:
        for sc in map(int,sys.argv[1:]):
            n0,n1=round(ST[sc]*FPS),round(EN[sc]*FPS);tmp=f"tmp_{sc}.mp4"
            p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r 30 -i - -vf format=yuv420p -c:v libx264 -crf 18 -preset veryfast -threads 1 {tmp}".split(),stdin=subprocess.PIPE)
            s=C.ImageSurface(C.FORMAT_RGB24,W,H)
            for n in range(n0,n1):p.stdin.write(bytes(frame(sc,max(n/FPS,ST[sc]),s).get_data()))
            p.stdin.close();assert p.wait()==0;os.rename(tmp,f"sc_{sc}.mp4");print(sc,n1-n0,flush=True)
