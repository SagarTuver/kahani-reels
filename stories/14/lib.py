import cairocffi as C, math, random, numpy as np
from math import sin,cos,pi,radians as R
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920
def rgb(h,a=1): h=h.lstrip('#');return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))+(a,)
def col(c,h,a=1): c.set_source_rgba(*rgb(h,a))
def clamp(x,a=0.,b=1.): return max(a,min(b,x))
def ease(x): x=clamp(x);return x*x*(3-2*x)
def lerp(a,b,x): return a+(b-a)*x
def circ(c,x,y,r): c.new_sub_path();c.arc(x,y,r,0,2*pi)
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-pi/2,0);c.arc(x+w-r,y+h-r,r,0,pi/2);c.arc(x+r,y+h-r,r,pi/2,pi);c.arc(x+r,y+r,r,pi,1.5*pi);c.close_path()
def poly(c,p):
    c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.close_path()
_F={}
def font(sz,lat=False):
    k=(sz,lat)
    if k not in _F:_F[k]=ImageFont.truetype("fonts/baloo_lat.ttf" if lat else "fonts/baloo.ttf",sz,layout_engine=ImageFont.Layout.RAQM)
    return _F[k]
_T={}
def text_img(words,sz,maxw,active=-1,fg="#ffffff",hi="#ffd23f",stroke=9,st="#1d1433",gap=1.18):
    k=(tuple(words),sz,maxw,active,fg,hi,stroke,st)
    if k in _T:return _T[k]
    f=font(sz);fl=font(sz,True);sp=sz*.26
    def parts(w): return [(w,fl)] if w[0].isdigit() and w.isascii() else [(w[:-1],f),(w[-1],fl)] if w[-1] in '?!,' else [(w,f)]
    ws=[sum(g.getlength(t) for t,g in parts(w) if t) for w in words]
    n=math.ceil((sum(ws)+sp*(len(ws)-1))/maxw)
    # balanced wrap
    target=(sum(ws)+sp*(len(ws)-1))/n;lines=[[]];cur=0
    for i,w in enumerate(ws):
        if cur and (cur+sp+w>maxw or (cur+sp+w/2>target*1.04 and len(lines)<n)): lines.append([]);cur=0
        lines[-1].append(i);cur+=w+(sp if cur else 0)
    h=int(sz*gap*len(lines)+sz*.9);im=Image.new("RGBA",(maxw+80,h),(0,0,0,0));d=ImageDraw.Draw(im)
    for ps in (0,1):
      for li,L in enumerate(lines):
        x=(im.width-(sum(ws[i] for i in L)+sp*(len(L)-1)))/2;y=sz*1.05+li*sz*gap
        for i in L:
            for t,g in parts(words[i]):
                if not t:continue
                if ps==0:
                    if stroke:d.text((x,y+4),t,font=g,anchor="ls",fill=st,stroke_width=stroke,stroke_fill=st,language=None)
                else:d.text((x,y),t,font=g,anchor="ls",fill=hi if i==active else fg)
                x+=g.getlength(t)
            x+=sp
    a=np.asarray(im).astype(np.uint16);al=a[...,3:4];o=np.dstack([(a[...,2::-1]*al//255),al]).astype(np.uint8)
    buf=bytearray(o.tobytes());s=C.ImageSurface(C.FORMAT_ARGB32,im.width,im.height,buf,im.width*4)
    _T[k]=(s,im.width,im.height,buf);return _T[k]
def text(c,s,x,y,sz,maxw=1000,a=1,scale=1,**k):
    words=s if isinstance(s,(list,tuple)) else s.split()
    t=text_img(words,sz,maxw,**k);c.save();c.translate(x,y);c.scale(scale,scale);c.set_source_surface(t[0],-t[1]/2,-t[2]/2);c.paint_with_alpha(a);c.restore()
def grad(c,x0,y0,x1,y1,stops,w=W,h=H):
    g=C.LinearGradient(x0,y0,x1,y1);[g.add_color_stop_rgba(o,*rgb(h_)) for o,h_ in stops];c.set_source(g)
def glow(c,x,y,r,h,a):
    g=C.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,*rgb(h,a));g.add_color_stop_rgba(.4,*rgb(h,a*.4));g.add_color_stop_rgba(1,*rgb(h,0));c.set_source(g);circ(c,x,y,r);c.fill()
def cloud(c,x,y,s,h,a):
    c.push_group();col(c,h)
    for dx,dy,r in((-90,0,45),(-40,-28,58),(30,-38,68),(90,-5,48)):circ(c,x+dx*s,y+dy*s,r*s);c.fill()
    rr(c,x-135*s,y-5*s,275*s,50*s,25*s);c.fill();c.pop_group_to_source();c.paint_with_alpha(a)
def hill(c,y,amp,per,ph,h,x0=-200,x1=W+200,bot=H+300):
    c.move_to(x0,bot)
    for x in range(x0,x1+20,20):c.line_to(x,y-amp*sin(x/per+ph)-amp*.4*sin(x/per*2.3+ph*2))
    c.line_to(x1,bot);c.close_path();col(c,h);c.fill()
def town(c,y,h,win,seed=1,x0=-200,x1=W+200):
    r=random.Random(seed);x=x0
    while x<x1:
        w=r.randint(80,170);hh=r.randint(60,210);col(c,h);c.rectangle(x,y-hh,w+1,hh+200);c.fill()
        if r.random()<.4:c.rectangle(x+w*.2,y-hh-34,40,36);c.fill()
        for i in range(int(w//45)):
            for j in range(int(hh//60)):
                if r.random()<.5:col(c,win,.75);c.rectangle(x+14+i*45,y-hh+18+j*60,18,26);c.fill()
        x+=w
PAL={"day":dict(sky=[(0,"#3aa7d8"),(.5,"#a6dfe6"),(.72,"#fdf0c4")],sun=(840,420,"#fff3b8"),h=["#8fcfae","#5fb184","#3f9a63"],town=("#d9a886","#fff1c9"),gr="#2f7d4f"),
"dusk":dict(sky=[(0,"#231f55"),(.4,"#6b3f86"),(.68,"#f0826a")],sun=(790,1060,"#ffb07a"),h=["#6a4684","#4b356f","#382a5b"],town=("#51386f","#ffcf70"),gr="#2a2149"),
"gold":dict(sky=[(0,"#1f7fc4"),(.38,"#7cc7e0"),(.66,"#ffd98a"),(.75,"#ffb45e")],sun=(540,1010,"#fff2b0"),h=["#e8a765","#b97a4a","#7f8f45"],town=("#c9834f","#fff0b5"),gr="#4f7a3a")}
def backdrop(name,w=W,h=H,horizon=1210,ground=True,townon=True):
    p=PAL[name];s=C.ImageSurface(C.FORMAT_RGB24,w,h);c=C.Context(s)
    grad(c,0,0,0,H,p["sky"]);c.paint()
    x,y,k=p["sun"];glow(c,x,y,620,k,.75);col(c,k);circ(c,x,y,78);c.fill()
    if name=="dusk":
        r=random.Random(4)
        for _ in range(70):col(c,"#ffffff",r.uniform(.2,.8));circ(c,r.random()*w,r.random()*650,r.uniform(1,3));c.fill()
    hill(c,horizon-110,45,190,.6,p["h"][0],x1=w+200)
    if townon:town(c,horizon-30,p["town"][0],p["town"][1],x1=w+200)
    hill(c,horizon-15,18,230,2,p["h"][1],x1=w+200)
    if ground:
        hill(c,horizon+28,10,310,4,p["h"][2],x1=w+200)
        g=C.LinearGradient(0,horizon+100,0,H);g.add_color_stop_rgba(0,*rgb(p["gr"],0));g.add_color_stop_rgba(.5,*rgb(p["gr"],1));c.set_source(g);c.rectangle(0,horizon+100,w,H);c.fill()
        r=random.Random(9);c.set_line_width(5);c.set_line_cap(1)
        for _ in range(60):
            gx,gy=r.random()*w,horizon+60+r.random()*600;col(c,p["h"][1],.45)
            for d in(-9,0,9):c.move_to(gx,gy);c.line_to(gx+d,gy-20)
            c.stroke()
    return s
def kite(c,x,y,s=1,rot=0,t=0,news=True,cols=("#e8483f","#ffc93c"),tail=True,sticks=True,a=1,torn=0):
    c.save();c.translate(x,y);c.rotate(R(rot));c.scale(s,s)
    if a<1:c.push_group()
    if tail:
        c.set_line_width(5);col(c,"#d8483b" if news else cols[1]);c.move_to(0,120);pts=[]
        for i in range(1,31):
            q=i/30;px=26*sin(q*7-t*6)*q;py=120+q*190;c.line_to(px,py);pts.append((px,py))
        c.stroke()
        for i,k in((9,"#ffc93c"),(19,"#35a7a0"),(29,"#e8483f")):
            bx,by=pts[i];col(c,k if news else cols[0]);poly(c,[(bx,by),(bx-20,by-13),(bx-20,by+13)]);c.fill();poly(c,[(bx,by),(bx+20,by-13),(bx+20,by+13)]);c.fill()
    D=[(0,-130),(100,-10),(0,120),(-100,-10)]
    if news:
        poly(c,D);col(c,"#f6ecd2");c.fill();c.save();poly(c,D);c.clip()
        col(c,"#e3d5b0");c.rectangle(0,-140,110,270);c.fill()
        col(c,"#5d5546");c.rectangle(-52,-52,104,13);c.fill();c.rectangle(-60,-32,80,8);c.fill()
        col(c,"#8d8370",.85)
        for i in range(11):
            for x0,w in((-92,54),(-30,54),(34,54)):c.rectangle(x0,-12+i*12,w-(i*7%17),4)
        c.fill();col(c,"#b5a98c");c.rectangle(-26,14,50,40);c.fill()
        col(c,"#e8483f");c.save();c.translate(48,-36);c.rotate(.5);c.rectangle(-17,-17,34,34);c.fill();c.restore();c.restore()
    else:
        poly(c,D);col(c,cols[0]);c.fill();poly(c,[(0,-130),(100,-10),(0,-10)]);col(c,cols[1]);c.fill();poly(c,[(0,120),(-100,-10),(0,-10)]);c.fill()
    if sticks:
        c.set_line_width(6);c.set_line_cap(1);col(c,"#8a5a34");c.move_to(0,-130);c.line_to(0,120);c.stroke();c.move_to(-100,-10);c.curve_to(-50,-50,50,-50,100,-10);c.stroke()
    c.set_line_width(4);col(c,"#5b3b2a");poly(c,D);c.set_line_join(1);c.stroke()
    if torn:c.set_line_width(7);col(c,"#4b356f");c.move_to(30,-90);c.line_to(18,-60);c.line_to(36,-40);c.line_to(22,-14);c.stroke()
    if a<1:c.pop_group_to_source();c.paint_with_alpha(a)
    c.restore()
def limb(c,x,y,a1,l1,a2,l2,w,k,skin,cover=.55,foot=False):
    x1,y1=x+l1*sin(R(a1)),y+l1*cos(R(a1));x2,y2=x1+l2*sin(R(a2)),y1+l2*cos(R(a2))
    c.set_line_cap(1);c.set_line_join(1);c.set_line_width(w*.86);col(c,skin);c.move_to(x1,y1);c.line_to(x2,y2);c.stroke()
    e=max(0,cover);c.set_line_width(w);col(c,k);c.move_to(x,y);c.line_to(x1,y1);c.line_to(lerp(x1,x2,e),lerp(y1,y2,e));c.stroke()
    if foot:
        c.save();c.translate(x2,y2);c.rotate(R(-clamp(a2,-60,60)*.5));col(c,foot);c.scale(1,.55);circ(c,9,4,22);c.fill();c.restore()
    else:col(c,skin);circ(c,x2,y2,w*.52);c.fill()
    return x2,y2
BOY=dict(shirt="#f2643d",sh2="#d94e2b",pants="#2d4a7c",skin="#c98a5e",sk2="#b5774d",hair="#2a1a1f",shoe="#5b3427")
DADA=dict(shirt="#fbf3e2",sh2="#e6d8bd",pants="#e9dcc3",skin="#b97c54",sk2="#a56b46",hair="#f3f1ee",shoe="#6b4230",old=True)
def person(c,x,y,s=1,face=1,k=BOY,hip=130,legs=(8,0,-8,0),arms=(12,20,-12,-4),lean=0,smile=.3,brow=0,eye=1,look=(0,0),tear=0,open_=0,head=0,bob=0):
    """angles from straight down, + = facing direction. returns device coords of near & far hands"""
    c.save();c.translate(x,y);c.scale(s*face,s);hy=-hip+bob
    L=62
    limb(c,-10,hy,legs[2],L,legs[3],L,38,k["pants"],k["sk2"],.62,k["shoe"])
    limb(c,12,hy,legs[0],L,legs[1],L,38,k["pants"],k["skin"],.62,k["shoe"])
    if k.get("lady"):
        c.move_to(-42,hy-6);c.curve_to(-60,hy+50,-60,-20,-64,-6);c.line_to(62,-6);c.curve_to(58,-30,56,hy+50,44,hy-6);c.close_path();col(c,k["shirt"]);c.fill()
        col(c,k["border"]);c.rectangle(-63,-20,125,15);c.fill()
        c.set_line_width(4);col(c,k["sh2"])
        for q in(-6,10,26):c.move_to(q*.6,hy+16);c.line_to(q*1.2,-24)
        c.stroke()
    c.translate(0,hy);c.rotate(R(lean))
    far=limb(c,22,-118,arms[2],54,arms[3],52,28,k["sh2"],k["sk2"],.1 if not k.get("old") else .7);fd=c.user_to_device(*far)
    c.move_to(-40,8);c.curve_to(-50,-60,-44,-120,-24,-136);c.curve_to(-8,-144,14,-144,28,-136);c.curve_to(48,-118,46,-60,42,8)
    if k.get("old"):c.line_to(50,48);c.line_to(-48,48)
    c.close_path();col(c,k["shirt"]);c.fill_preserve();c.save();c.clip();col(c,k["sh2"]);c.rectangle(-60,-150,26,220);c.fill()
    if k.get("old"):
        col(c,"#b8453a");poly(c,[(-44,-140),(-14,-142),(48,50),(18,50)]);c.fill()
    elif k.get("lady"):
        col(c,k["pallu"]);poly(c,[(-46,-140),(-8,-144),(50,-20),(50,20),(20,20)]);c.fill();c.set_line_width(6);col(c,k["border"]);c.move_to(-8,-144);c.line_to(50,-20);c.stroke()
    else:
        col(c,k.get("stripe","#ffd166"));c.rectangle(-60,-74,120,16);c.fill()
    c.restore()
    c.rectangle(-12,-152,24,24);col(c,k["sk2"]);c.fill()
    # head
    c.save();c.translate(2,-146);c.rotate(R(head));c.translate(0,-68)
    if k.get("braid"):
        for dx in(-58,-20):
            c.set_line_width(24);c.set_line_cap(1);col(c,k["hair"]);c.move_to(dx,20);c.curve_to(dx-24,60,dx-18,90,dx-26,118);c.stroke();col(c,"#e8483f");circ(c,dx-26,112,13);c.fill()
    if k.get("lady"):col(c,k["hair"]);circ(c,-84,14,40);c.fill();col(c,"#ffffff");[(circ(c,-84+38*cos(q),14+38*sin(q),8),c.fill()) for q in(2.2,2.7,3.2,3.7,4.2)]
    circ(c,-66,8,17);col(c,k["sk2"]);c.fill()
    if not k.get("old"):
        circ(c,-8,-8,82);col(c,k["hair"]);c.fill()
    c.save();c.scale(1,.97);circ(c,4,4,74);c.restore();col(c,k["skin"]);c.fill()
    if k.get("old"):
        col(c,k["hair"]);circ(c,-60,14,26);c.fill()
        c.move_to(-82,-18);c.curve_to(-90,-110,90,-118,82,-20);c.curve_to(40,-46,-30,-46,-82,-18);col(c,"#e07b2e");c.fill()
        c.set_line_width(7);col(c,"#c2611c")
        for q in(0,18,36):c.move_to(-80+q*.4,-26-q);c.curve_to(-30,-62-q,40,-62-q,79-q*.4,-28-q);c.stroke()
    else:
        c.move_to(-72,6);c.curve_to(-84,-92,70,-112,80,-14);c.curve_to(60,-40,40,-44,26,-30);c.curve_to(16,-50,-8,-48,-20,-28);c.curve_to(-40,-34,-56,-20,-72,6);col(c,k["hair"]);c.fill()
        c.move_to(-10,-84);c.curve_to(0,-112,26,-110,34,-98);c.curve_to(20,-98,14,-90,16,-78);c.fill()
    for ex in(-8,46):
        ey=10
        if eye>.15:
            c.save();c.translate(ex,ey);c.scale(1,max(.2,eye));col(c,"#ffffff");c.save();c.scale(1,1.2);circ(c,0,0,14.5);c.restore();c.fill();col(c,"#22161c");circ(c,3+look[0]*5,1+look[1]*6,9.5);c.fill();col(c,"#ffffff");circ(c,6+look[0]*5,-3+look[1]*6,3.2);c.fill();c.restore()
        else:
            c.set_line_width(5);col(c,"#22161c");c.new_sub_path();(c.arc if smile<0 else c.arc_negative)(ex,ey+(-4 if smile<0 else 6),12,pi*.1 if smile<0 else -pi*.1,pi*.9 if smile<0 else -pi*.9);c.stroke()
        c.set_line_width(7);col(c,k["hair"] if not k.get("old") else "#ffffff");d=1 if ex>10 else -1;b_=-brow
        c.move_to(ex-13,-14-(b_*9 if d>0 else -b_*5));c.line_to(ex+13,-14-(-b_*5 if d>0 else b_*9));c.stroke()
        if k.get("old"):c.set_line_width(4);col(c,"#4a3527");circ(c,ex,ey,22);c.stroke()
        if k.get("lady"):c.set_line_width(4);col(c,"#5a2a35");circ(c,ex,ey,23);c.stroke()
    if k.get("old"):c.move_to(14,8);c.line_to(24,8);c.stroke()
    col(c,k["sk2"]);circ(c,24,27,8);c.fill()
    col(c,"#ef7f6a",.4);circ(c,-26,34,12);c.fill();circ(c,62,34,10);c.fill()
    if open_>.05:
        c.save();c.translate(20,47);c.scale(1,.35+open_*.7);c.new_sub_path();c.arc(0,-4,17,0,pi);c.close_path();col(c,"#6e2230");c.fill();c.restore()
    else:
        c.set_line_width(6);c.set_line_cap(1);col(c,"#6b3527");c.move_to(4,48-smile*4);c.curve_to(12,48+smile*12,28,48+smile*12,36,48-smile*4);c.stroke()
    if k.get("old"):
        col(c,"#f6f4f0");c.move_to(21,32);c.curve_to(50,28,66,44,70,54);c.curve_to(48,50,32,50,21,42);c.curve_to(8,50,-8,50,-26,54);c.curve_to(-20,42,-6,28,21,32);c.fill()
    if k.get("mus"):
        col(c,k["hair"]);c.move_to(21,31);c.curve_to(42,28,56,38,60,47);c.curve_to(44,46,32,46,21,40);c.curve_to(10,46,-2,46,-18,47);c.curve_to(-14,38,0,28,21,31);c.fill()
    if tear:
        for ex,o in((-14,0),(50,.45)):
            q=(tear+o)%1;ty=26+q*34;col(c,"#8fdcff",.95*(1-q*.6));c.move_to(ex,ty-13);c.curve_to(ex+11,ty+2,ex+7,ty+10,ex,ty+10);c.curve_to(ex-7,ty+10,ex-11,ty+2,ex,ty-13);c.fill()
    if k.get("cap"):
        c.move_to(-84,-16);c.curve_to(-92,-112,88,-122,84,-18);c.curve_to(50,-34,-40,-34,-84,-16);c.close_path();col(c,k["cap"]);c.fill()
        c.set_line_width(22);c.set_line_cap(1);col(c,k["cap2"]);c.move_to(-80,-20);c.curve_to(-40,-40,45,-42,80,-22);c.stroke();circ(c,0,-98,19);c.fill()
    c.restore()
    if k.get("scarf"):
        col(c,k["scarf2"]);rr(c,-34,-140,26,92,8);c.fill();col(c,k["scarf"]);rr(c,-46,-160,96,34,17);c.fill();rr(c,8,-146,28,100,8);c.fill()
        c.set_line_width(5);col(c,k["scarf2"])
        for q in(-70,-58):c.move_to(10,q);c.line_to(34,q)
        c.stroke()
    near=limb(c,-22,-116,arms[0],54,arms[1],52,29,k["shirt"],k["skin"],.1 if not k.get("old") else .7);nd=c.user_to_device(*near)
    c.restore();return c.device_to_user(*nd),c.device_to_user(*fd)
SIT=dict(hip=36,legs=(112,8,100,-6))
def run(t,f=2.3):
    p=t*2*pi*f;a=sin(p);b=sin(p+pi)
    return dict(legs=(48*a,48*a-28-34*max(0,cos(p)),48*b,48*b-28-34*max(0,cos(p+pi))),bob=-10*abs(cos(p)),lean=11)
def string(c,p,q,sag=60,a=.8,k="#ffffff"):
    c.set_line_width(3);col(c,k,a);c.move_to(*p);mx,my=(p[0]+q[0])/2,(p[1]+q[1])/2+sag;c.curve_to(mx,my,mx,my,*q);c.stroke()
def logo(c,x,y,s,t=0,ring=True):
    c.save();c.translate(x,y);c.scale(s,s);circ(c,0,0,500);c.clip()
    grad(c,0,-500,0,420,[(0,"#27235f"),(.45,"#8a3f7f"),(.75,"#f47b52"),(1,"#ffc45c")]);c.paint()
    glow(c,0,190,520,"#ffe9a0",.95);col(c,"#ffe58c");circ(c,0,190,170);c.fill()
    c.set_line_width(15);c.set_line_cap(1);col(c,"#fff2c4",.75)
    for a in range(-80,81,20):
        if a:c.move_to(205*sin(R(a)),190-205*cos(R(a)));c.line_to(252*sin(R(a)),190-252*cos(R(a)));c.stroke()
    string(c,(0,205),(48,-120),-30,1);kite(c,60,-180,1.28,14,t)
    for m in(1,-1):
        c.save();c.scale(m,1);c.move_to(0,225);c.curve_to(90,150,250,150,345,195);c.line_to(345,385);c.curve_to(250,340,90,340,0,410);c.close_path();col(c,"#fffaf0" if m>0 else "#f3e7d0");c.fill()
        c.set_line_width(9);col(c,"#c9b592")
        for i in range(3):c.move_to(50,252+i*44);c.curve_to(120,205+i*44,230,200+i*44,298,226+i*44);c.stroke()
        c.move_to(0,410);c.curve_to(90,340,250,340,345,385);c.line_to(345,412);c.curve_to(250,370,90,370,0,440);c.close_path();col(c,"#b8453a");c.fill();c.restore()
    c.restore()
def face(c,x,y,s=1,mood=0,brow=0,look=(0,0),talk=0,blink=False,gap=46,tear=0):
    """cartoon face for a talking object. mood -1..1, brow + angry / - sad, talk 0..1 mouth opening"""
    c.save();c.translate(x,y);c.scale(s,s);c.set_line_cap(1)
    for m in(-1,1):
        ex=m*gap
        if blink:c.set_line_width(8);col(c,"#22161c");c.move_to(ex-24,0);c.line_to(ex+24,0);c.stroke()
        else:
            c.save();c.translate(ex,0);c.scale(1,1.2);col(c,"#22161c");circ(c,0,0,37);c.fill();col(c,"#ffffff");circ(c,0,0,32);c.fill();c.restore()
            col(c,"#22161c");circ(c,ex+look[0]*13,look[1]*14,17);c.fill();col(c,"#ffffff");circ(c,ex+look[0]*13+6,look[1]*14-7,6);c.fill()
        c.set_line_width(13);col(c,"#22161c");c.move_to(ex-m*24,-58+brow*16);c.line_to(ex+m*26,-58-brow*14);c.stroke()
        if tear:q=(tear+(.4 if m>0 else 0))%1;col(c,"#8fdcff",1-q*.6);circ(c,ex+m*14,44+q*60,9);c.fill()
    if talk>.06:
        w=30+10*(1-talk);h=12+34*talk;c.save();c.translate(0,74);c.scale(w,h);circ(c,0,0,1);c.restore();col(c,"#5e1a26");c.fill_preserve();c.save();c.clip();col(c,"#ef7f86");c.save();c.translate(0,74+h*.75);c.scale(w*.8,h*.6);circ(c,0,0,1);c.restore();c.fill();c.restore();c.new_path()
    else:c.set_line_width(10);col(c,"#5e1a26");c.move_to(-28,74-mood*8);c.curve_to(-12,74+mood*22,12,74+mood*22,28,74-mood*8);c.stroke()
    c.restore()
