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
# ---- story 20: छाता उल्टा क्यों? (flooded lane: a wet grandfather carries an old yellow umbrella upside down; a red letterbox wonders; three kittens)
SUBY={3:1475,7:1520,8:1500}
INK="#1b1a2b"
def u(t,sc):return (t-ST[sc])/(EN[sc]-ST[sc])
def blink(t,o=0):return (t+o)%2.3<.11
def ell(c,x,y,rx,ry,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(rx,ry);circ(c,0,0,1);c.restore()
def both(c,k,w=18):
    c.set_line_join(1);c.set_line_width(w);col(c,INK);c.stroke_preserve();col(c,k);c.fill()
def line_(c,pts,k,w,o=14):
    """thick rounded path with an ink outline; pts = start + curve points"""
    c.set_line_cap(1);c.set_line_join(1)
    for ww,q in((w+o*2,INK),(w,k)):
        c.new_path();c.move_to(*pts[0])
        for i in range(1,len(pts),3):c.curve_to(*pts[i],*pts[i+1],*pts[i+2])
        c.set_line_width(ww);col(c,q);c.stroke()
def heart(c,x,y,s,k="#ff3f6c"):
    for q in(1,0):
        c.new_path();c.move_to(x,y+s*.9);c.curve_to(x-s*1.5,y-s*.1,x-s*.8,y-s*1.1,x,y-s*.35);c.curve_to(x+s*.8,y-s*1.1,x+s*1.5,y-s*.1,x,y+s*.9);c.close_path()
        if q:c.set_line_width(14);c.set_line_join(1);col(c,INK);c.stroke()
        else:col(c,k);c.fill()
YEL="#ffc928";YEL2="#f59a1c";RED="#e5383b";RED2="#a81f35";SKN="#c98d5f";SKN2="#a96f45"
def house(c,x,w,top,k,k2,lit,wet):
    """one old-town house front with shutters, arch door and a striped awning"""
    c.rectangle(x,top,w,1300-top);both(c,k,12);col(c,k2);c.rectangle(x-8,top-26,w+16,34);both(c,k2,12)
    for i in range(6):c.rectangle(x+18+i*(w-36)/6,top+22,(w-36)/12,16)
    col(c,k2);c.fill()
    for yy in range(int(top)+90,900,250):
        for m in(.27,.73):
            X=x+w*m;c.new_path();c.move_to(X-44,yy+130);c.line_to(X-44,yy+40);c.curve_to(X-44,yy-16,X+44,yy-16,X+44,yy+40);c.line_to(X+44,yy+130);c.close_path();both(c,"#ffdf82" if lit else "#bfeaf2",11)
            c.set_line_width(7);col(c,INK);c.move_to(X,yy);c.line_to(X,yy+130);c.move_to(X-44,yy+64);c.line_to(X+44,yy+64);c.stroke()
            for s in(-1,1):c.rectangle(X+s*64-16,yy+18,32,116);both(c,k2,9)
    X=x+w*.5;c.new_path();c.move_to(X-74,1310);c.line_to(X-74,1060);c.curve_to(X-74,970,X+74,970,X+74,1060);c.line_to(X+74,1310);c.close_path();both(c,k2,14)
def street(mode="rain"):
    """rain: flooded teal lane, lit windows; clear: peach sky after the rain, rainbow, wet stones"""
    if "st"+mode in BG:return BG["st"+mode]
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);r_=mode=="rain"
    grad(c,0,0,0,1200,[(0,"#2c4a63"),(1,"#6fa3ad")] if r_ else [(0,"#5cc4ea"),(.6,"#ffe3b0"),(1,"#ffc59a")]);c.paint()
    if r_:
        for X,Y,S_ in((180,110,2.1),(620,70,2.6),(980,160,1.9)):cloud(c,X,Y,S_,"#1f3a52",.9)
    else:
        for i,k in enumerate(("#ff5d6c","#ff9f43","#ffe14d","#4fd08a","#48a9f0","#8e6be8")):c.new_path();c.set_line_width(25);col(c,k,.75);c.arc(540,1000,900-i*25,pi,2*pi);c.stroke()
        cloud(c,250,330,1.5,"#ffffff",.95);cloud(c,860,230,1.2,"#ffffff",.9)
    for x,w,tp,k,k2 in((-60,300,520,"#3f8f9c","#22586b"),(240,290,640,"#d9789a","#8a3b63"),(530,280,560,"#86b56a","#3d6b4a"),(810,330,470,"#8f86cf","#4b4488")):house(c,x,w,tp,k,k2,r_,r_)
    if r_:col(c,"#21435c",.45);c.rectangle(0,0,W,1300);c.fill()
    if r_:
        grad(c,0,1290,0,H,[(0,"#4f93a0"),(.35,"#2d6a80"),(1,"#173c56")]);c.rectangle(0,1290,W,H);c.fill();col(c,INK);c.rectangle(0,1284,W,9);c.fill()
        rn=random.Random(3);c.set_line_cap(1)
        for X in(50,110,310,460,600,740,880,1010):
            for j in range(7):
                l=rn.randint(20,54);y=1330+j*52;c.set_line_width(15);col(c,"#ffdf82",.34-.04*j);c.move_to(X-l+rn.randint(-16,16),y);c.line_to(X+l,y);c.stroke()
    else:
        grad(c,0,1290,0,H,[(0,"#c99a86"),(1,"#7c5a6e")]);c.rectangle(0,1290,W,H);c.fill();col(c,INK);c.rectangle(0,1284,W,9);c.fill();rn=random.Random(8)
        for j in range(7):
            y=1310+j*(52+j*9)
            for i in range(-1,9):rr(c,i*(130+j*12)+(j%2)*60-j*30,y,112+j*12,40+j*9,18);col(c,"#ffffff" if rn.random()<.3 else "#5d3f58",.13);c.fill()
        ell(c,250,1560,210,44);col(c,"#9fdcf0",.85);c.fill();ell(c,290,1552,120,14);col(c,"#ffffff",.6);c.fill();ell(c,900,1780,190,40);col(c,"#9fdcf0",.8);c.fill()
    BG["st"+mode]=s;return s
def rain(c,t,n=70,a=.55,sp=2300):
    c.set_line_cap(1)
    for i in range(n):
        r=random.Random(i);z=r.uniform(.5,1);y=(r.random()*2200+t*sp*z)%2200-140;x=(r.random()*1400-y*.16)%1300-80
        c.set_line_width(3+4*z);col(c,"#d8f3ff",a*z);c.move_to(x,y);c.line_to(x-13*z,y+82*z);c.stroke()
def ripples(c,t,y0=1320,y1=1850,n=16,k="#d8f3ff"):
    for i in range(n):
        r=random.Random(i+int(t*1.6+i*.13)*50);q=(t*1.6+i*.13)%1;x=r.random()*W;y=lerp(y0,y1,r.random());c.set_line_width(5);ell(c,x,y,10+62*q,3+15*q);col(c,k,.6*(1-q));c.stroke()
def waterline(c,x,y,w,t,o=0):
    """white wavelets where something stands in the water"""
    for j in range(2):
        c.new_path();c.set_line_width(10-3*j);c.set_line_cap(1);col(c,"#d8f3ff",.9-.35*j);ell(c,x,y+j*16,w*(1+.05*sin(t*5+o)+.2*j),w*.1+6*j);c.stroke()
def box_(c,x,y,s,t,rot=0,arms=None,talk=0,hi=.4,slot=1,**f):
    """डिब्बा: round red letterbox with a domed cap; its slot is its mouth; origin = ground centre, 620 high"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    rr(c,-172,-64,344,80,14);both(c,"#26243a",20)
    c.rectangle(-150,-500,300,440);both(c,RED,22);col(c,"#ff6a63");rr(c,-128,-470,30,390,15);c.fill();col(c,RED2);c.rectangle(104,-492,37,424);c.fill()
    c.new_path();c.move_to(-188,-496);c.curve_to(-180,-650,180,-650,188,-496);c.close_path();both(c,RED,22);rr(c,-204,-524,408,50,24);both(c,RED2,20);ell(c,-70,-566,48,15,-.3);col(c,"#ff8a80");c.fill();circ(c,0,-628,24);both(c,YEL,16)
    for m in(-1,1):ell(c,m*104,-300,25,16);col(c,"#ff9d8f",.8);c.fill()
    face(c,0,-385,1.02,gap=58,talk=0,**f)
    h=16+74*talk;rr(c,-100,-318,200,68+70*talk,24);both(c,"#c42c38",13);rr(c,-76,-292,152,h,min(h/2,14));col(c,"#2b0f1c");c.fill()
    if talk>.3:ell(c,0,-292+h-12,42,11);col(c,"#ef7f86");c.fill()
    rr(c,-62,-166,124,80,10);both(c,"#fff6e0",13);c.set_line_width(8);col(c,INK);c.move_to(-54,-158);c.line_to(0,-118);c.line_to(54,-158);c.stroke()
    if arms:
        for m,h in zip((-1,1),arms):
            if h:line_(c,[(m*150,-250),(m*200,-170),(h[0],h[1]+80),h],RED,24,10);circ(c,h[0],h[1],32);both(c,"#ffffff",16)
    c.restore();c.new_path()
def hook(c,x,y0,y1,s=1):
    """shaft from y0 up to y1 with a wooden crook handle"""
    c.set_line_cap(1)
    for w,k in((34,INK),(14,"#dfe6ee")):c.set_line_width(w*s);col(c,k);c.move_to(x,y0);c.line_to(x,y1+60);c.stroke()
    line_(c,[(x,y1+80),(x,y1+40),(x,y1+10),(x,y1),(x,y1-76),(x+104*s,y1-76),(x+104*s,y1+18)],"#9a5a2e",32*s,10)
def canopy(c,x,y,s,t,rot=0,bulge=0,inside=0,shaft=380,arms=None,wob=0,**f):
    """छाता: open umbrella carried upside down like a basket; origin = centre of the rim. inside: draw callback for what sits in it"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    ell(c,0,0,352,58);both(c,"#8a4a14",24)
    hook(c,0,10,-shaft)
    if inside:inside(c)
    c.save();c.rotate(0);poly(c,[(-12,330),(12,330),(5,392),(-5,392)]);both(c,"#dfe6ee",15)
    def bowl():
        c.new_path();c.move_to(-352,0);c.curve_to(-340,190,-180,340,0,344);c.curve_to(180,340,340,190,352,0)
        for a_,b_ in((352,214),(214,72),(72,-72),(-72,-214),(-214,-352)):
            ya=58*(max(0,1-(a_/352)**2))**.5;yb=58*(max(0,1-(b_/352)**2))**.5;c.curve_to(lerp(a_,b_,.33),lerp(ya,yb,.33)+24,lerp(a_,b_,.67),lerp(ya,yb,.67)+24,b_,yb)
        c.close_path()
    bowl();both(c,YEL,24);c.save();bowl();c.clip()
    for a_,b_ in((-352,-214),(-72,72),(214,352)):
        pass
    for a_,b_ in((-360,-214),(214,360)):c.new_path();c.move_to(a_,-20);c.line_to(b_,40);c.curve_to(b_*.95,200,b_*.45,320,0,350);c.curve_to(a_*.6,320,a_,200,a_,-20);c.close_path();col(c,YEL2);c.fill()
    c.set_line_width(7);col(c,"#b8650e",.75)
    for a_ in(-214,-72,72,214):c.move_to(a_,50);c.curve_to(a_*.95,200,a_*.5,310,0,346);c.stroke()
    if bulge:
        for i in range(2):
            bx=170*sin(t*6+i*2.6);by=250+20*cos(t*8+i);g=C.RadialGradient(bx-20,by-24,4,bx,by,92);g.add_color_stop_rgba(0,1,1,.75,.9*bulge);g.add_color_stop_rgba(.7,1,.75,.1,.5*bulge);g.add_color_stop_rgba(1,.6,.3,0,0);c.set_source(g);circ(c,bx,by,92);c.fill()
    # patch: it is an old umbrella
    c.save();c.translate(196,196);c.rotate(-.5);rr(c,-38,-34,76,68,10);col(c,"#35a7a0");c.fill();c.set_line_width(6);c.set_dash([11,9]);col(c,"#ffffff");rr(c,-30,-26,60,52,8);c.stroke();c.set_dash([]);c.restore()
    c.restore();c.new_path()
    for m in(-1,1):ell(c,m*122,196,27,17);col(c,"#ff7a4a",.6);c.fill()
    face(c,0,140,1.02,gap=62,**f)
    if arms:
        for m,h in zip((-1,1),arms):
            if h:line_(c,[(m*262,190),(m*340,260),(h[0]+m*40,h[1]+90),h],YEL2,24,10);circ(c,h[0],h[1],32);both(c,"#ffffff",16)
    c.restore();c.restore();c.new_path()
def closed(c,x,y,s,t,rot=0,**f):
    """the same umbrella folded, hanging by its crook; origin = the crook"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);hook(c,-52,330,40)
    c.translate(-52,0)
    poly(c,[(-10,1010),(10,1010),(5,1100),(-5,1100)]);both(c,"#dfe6ee",15)
    c.new_path();c.move_to(-40,300);c.curve_to(-190,420,-180,620,-20,1030);c.line_to(20,1030);c.curve_to(180,620,190,420,40,300);c.close_path();both(c,YEL,24)
    for a_ in(-1,1):
        c.new_path();c.move_to(a_*36,312);c.curve_to(a_*176,430,a_*166,620,a_*18,1020);c.curve_to(a_*90,640,a_*120,470,a_*36,312);col(c,YEL2);c.fill()
    rr(c,-142,700,284,44,18);both(c,"#35a7a0",16);circ(c,50,722,15);both(c,"#ffffff",9)
    for m in(-1,1):ell(c,m*100,582,24,15);col(c,"#ff7a4a",.6);c.fill()
    face(c,0,510,.98,gap=54,**f);c.restore();c.new_path()
def dada(c,x,y,s,t,arms=(None,None),wet=1,tilt=0,foot=800,**f):
    """front view of दादाजी: round glasses, white moustache, white hair (flat when wet), maroon waistcoat over a white kurta; origin = chin"""
    c.save();c.translate(x,y);c.scale(s,s)
    for m in(-1,1):
        rr(c,m*78-52,500,104,foot-500,30);both(c,"#f4ead2",20)
        if not wet:ell(c,m*88,foot+4,76,36);both(c,"#7a4a2c",18)
    c.new_path();c.move_to(-80,10);c.curve_to(-180,24,-214,90,-218,210);c.line_to(-232,620);c.line_to(232,620);c.line_to(218,210);c.curve_to(214,90,180,24,80,10);c.close_path();both(c,"#fff8e8",22)
    for m in(-1,1):
        c.new_path();c.move_to(m*66,8);c.curve_to(m*170,22,m*192,90,m*196,200);c.line_to(m*200,430);c.line_to(m*14,430);c.line_to(m*14,130);c.close_path();both(c,"#8c2f4b",18)
    for i in range(3):circ(c,-36,200+i*78,11);both(c,YEL,8)
    rr(c,-46,-34,92,84,24);both(c,SKN2)
    c.save();c.rotate(tilt)
    for m in(-1,1):ell(c,m*166,-112,30,40);both(c,SKN)
    for m in(-1,1):
        for X,Y,q in((150,-190,44),(166,-140,36)):circ(c,m*X,Y,q);both(c,"#f4f4f8",16)
    ell(c,0,-130,164,154);both(c,SKN,20)
    c.new_path()
    if wet:
        c.move_to(-166,-150);c.curve_to(-160,-310,160,-310,166,-150);c.curve_to(120,-200,110,-170,84,-196);c.curve_to(64,-160,44,-170,26,-204);c.curve_to(6,-166,-22,-168,-40,-204);c.curve_to(-60,-166,-90,-170,-102,-200);c.curve_to(-126,-170,-140,-190,-166,-150)
    else:
        c.move_to(-166,-160);c.curve_to(-196,-300,-90,-350,-40,-322);c.curve_to(10,-366,110,-350,126,-296);c.curve_to(184,-280,176,-200,166,-160);c.curve_to(120,-236,-110,-240,-166,-160)
    c.close_path();both(c,"#f4f4f8",16)
    for m in(-1,1):ell(c,m*108,-74,26,17);col(c,"#ff7a5e",.5);c.fill()
    face(c,0,-128,1.05,gap=62,**f)
    c.set_line_width(11);col(c,"#2b3a6b")
    for m in(-1,1):circ(c,m*65,-128,56);c.stroke()
    c.move_to(-10,-132);c.line_to(10,-132);c.stroke()
    ell(c,0,-84,22,17);col(c,SKN2);c.fill()
    for m in(-1,1):c.new_path();c.move_to(0,-64);c.curve_to(m*40,-82,m*84,-60,m*110,-34);c.curve_to(m*70,-26,m*30,-26,0,-44);c.close_path();both(c,"#f4f4f8",10)
    if wet:
        for i,X in enumerate((-120,-62,40,104,150)):
            q=(t*1.3+i*.31)%1;Y=-180+q*210;col(c,"#bfeaff",.95*(1-q*.5));ell(c,X,Y,9,15);c.fill()
    c.restore()
    for m,h in zip((-1,1),arms):
        if h:
            bx,by=(m*190+h[0])/2+m*56,(110+h[1])/2+70;line_(c,[(m*178,104),(bx,by),(bx,by),h],"#fff8e8",64,11);circ(c,h[0],h[1],44);both(c,SKN,20)
    c.restore();c.new_path()
CAT=(("#f58b3c","#c75f1c"),("#8d97ad","#5e6880"),("#fffaf0","#3b3550"))
def cat(c,x,y,s,t,i=0,rot=0,paws=1,sleep=0,body=0,look=(0,0),mood=1):
    """kitten head (and paws); origin = chin"""
    k,k2=CAT[i];c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    if body:ell(c,0,70,92,100);both(c,k,18);line_(c,[(70,120),(170,130),(190,40+20*sin(t*4+i)),(150,0)],k,26,9)
    for m in(-1,1):
        poly(c,[(m*40,-176),(m*112,-236+8*(sin(t*5+i)>.92)),(m*124,-118)]);both(c,k,18);poly(c,[(m*66,-170),(m*104,-208),(m*108,-136)]);col(c,"#ff9db0");c.fill()
    ell(c,0,-92,130,104);both(c,k,18);c.save();ell(c,0,-92,121,95);c.clip();col(c,k2)
    if i==2:ell(c,78,-150,76,66);c.fill()
    else:
        for q in(-34,0,34):rr(c,q-9,-196,18,52,9);c.fill()
        for m in(-1,1):rr(c,m*118-28,-96,56,14,7);c.fill();rr(c,m*118-28,-66,56,14,7);c.fill()
    c.restore();c.new_path();ell(c,0,-52,46,30);col(c,"#fffaf0");c.fill()
    for m in(-1,1):
        if sleep or blink(t,i*.7):c.new_path();c.set_line_width(9);c.set_line_cap(1);col(c,INK);c.arc_negative(m*54,-98,22,pi*.9,pi*.1);c.stroke()
        else:
            ell(c,m*54,-96,33,38);col(c,INK);c.fill();circ(c,m*54+look[0]*8+8,-108+look[1]*8,12);col(c,"#ffffff");c.fill();circ(c,m*54-10+look[0]*6,-82+look[1]*6,6);c.fill()
        ell(c,m*92,-54,17,11);col(c,"#ff8aa0",.7);c.fill()
    poly(c,[(-11,-70),(11,-70),(0,-57)]);col(c,"#ff6f8d");c.fill();c.set_line_width(7);col(c,INK);c.set_line_cap(1)
    c.move_to(-20,-48);c.curve_to(-16,-36,-4,-38,0,-52);c.curve_to(4,-38,16,-36,20,-48);c.stroke()
    if paws:
        for m in(-1,1):ell(c,m*66,8,31,25);both(c,k if i<2 else "#fffaf0",15)
    c.restore();c.new_path()
def q_marks(c,t,x,y,n=3):
    for i in range(n):text(c,"?",x+(i-1)*190,y-36*abs(sin(t*5+i*1.1))-(40 if i==1 else 0),150,300,fg="#ffffff",st="#17324a",stroke=18,scale=1+.08*sin(t*7+i))
def s1(c,t):
    """flooded lane: soaked grandfather wades with the umbrella upside down, the letterbox stares"""
    p=u(t,1);paint(c,street());zoom(c,1.0+.05*ease(p),540,1000);b=9*sin(t*6);X=lerp(-22,26,p)
    dada(c,262+X,900+b*.6,.86,t,arms=(None,(330,-20)),look=(.7,.5),brow=-.6,mood=.6)
    box_(c,918,1372,.86,t,rot=-.05+.03*sin(t*8),talk=max(lip(t,"B"),.7 if t<.12 else 0),look=(-1,.1),brow=-.7,mood=0)
    canopy(c,548+X,1040+b,.72,t,rot=.05*sin(t*4),shaft=250,look=(.9,-.3),brow=-.2,mood=.5,blink=blink(t,.6))
    hx,hy=262+X+330*.86,900+b*.6-20*.86;circ(c,hx,hy,39);both(c,SKN,18)
    grad(c,0,1270,0,1560,[(0,"#4f93a0"),(1,"#2d6a80")]);c.push_group();grad(c,0,1290,0,H,[(0,"#4f93a0"),(.35,"#2d6a80"),(1,"#173c56")]);c.rectangle(0,1318,W,700);c.fill();c.pop_group_to_source();c.paint_with_alpha(.82)
    waterline(c,262+X,1324,170,t);waterline(c,548+X,1320,110,t,2);waterline(c,918,1324,165,t,4);ripples(c,t);rain(c,t)
    c.identity_matrix();c.save();c.translate(540,300);c.rotate(-.045);rr(c,-470,-118,940,236,46);both(c,YEL,26);c.restore()
    c.save();c.translate(542,338);c.rotate(-.045);text(c,"छाता उल्टा क्यों?",0,0,134,980,fg="#1b1a2b",st="#ffe58a",stroke=8);c.restore()
def s2(c,t):
    """close: the umbrella hushes, something moves inside"""
    p=u(t,2);e=t-ST[2];paint(c,street(),0,-160,1.7,540,900);col(c,"#173c56",.35);c.paint();zoom(c,1+.07*ease(p),540,960);b=10*sin(t*6)
    k=ease((e-.9)/.2);canopy(c,540+10*k*sin(t*34),760+b,1.42,t,rot=.05*sin(t*5)+.03*k*sin(t*27),shaft=560,bulge=k,arms=(None,(40,330) if 0 else None),look=(.2*sin(t*3),-1 if e>.9 else 0),brow=-.5,mood=.4,talk=lip(t,"C")*.8)
    # hushing finger
    hh=ease(e/.2);line_(c,[(1010,1330),(1000,1200),(880,1230),(760-20*hh,1140)],YEL2,40,13);circ(c,735,1130,50);both(c,"#ffffff",22);rr(c,672,1020,40,110,20);both(c,"#ffffff",18)
    if k>0:
        for m in(-1,1):
            for j in range(3):a=-pi/2+m*(.35+.28*j);c.set_line_width(13);c.set_line_cap(1);col(c,"#fff3b0",k);c.move_to(540+560*cos(a),800+390*sin(a));c.line_to(540+(640+20*sin(t*20))*cos(a),800+470*sin(a));c.stroke()
    rain(c,t,50,.4)
def s3(c,t):
    """the letterbox stretches to look in; behind him the grandfather drips"""
    p=u(t,3);e=t-ST[3];paint(c,street(),0,-120,1.35,540,900);zoom(c,1+.05*p,540,900)
    dada(c,790,690,1.12,t,foot=900,arms=(None,None),look=(-.7,.6) if e<1 else (0,-.8),brow=-.7,mood=.3,blink=blink(t,.3),tilt=.04*sin(t*3))
    up=-40*abs(sin(t*7))*(e<.8);box_(c,310,1560+up,1.42,t,rot=-.06+.05*ease((e-.6)/.3),talk=lip(t,"B"),look=(.3,.9) if e<.6 else (1,-.4),brow=-.9,mood=0)
    c.push_group();grad(c,0,1290,0,H,[(0,"#3f8494"),(.35,"#2d6a80"),(1,"#173c56")]);c.rectangle(-50,1535,1200,600);c.fill();c.pop_group_to_source();c.paint_with_alpha(.86)
    waterline(c,310,1540,270,t);waterline(c,790,1540,190,t,3);rain(c,t,80,.6)
    for i in range(7):
        q=(t*1.7+i*.143)%1;col(c,"#bfeaff",1-q);a=-pi+i*pi/6;ell(c,790+(240+70*q)*cos(a),420+(250+60*q)*sin(a),9,15);c.fill()
    if e<.75:q_marks(c,t,300,470)
def cupboard():
    if "cb" in BG:return BG["cb"]
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);grad(c,0,0,W,0,[(0,"#2a1430"),(.5,"#4b2340"),(1,"#25102a")]);c.paint();c.set_line_width(6);col(c,"#1b0c20",.7)
    for i in range(7):c.move_to(i*180,0);c.line_to(i*180,H)
    c.stroke();c.set_line_width(64);col(c,INK);c.move_to(0,200);c.line_to(W,200);c.stroke();c.set_line_width(38);col(c,"#9a6a3c");c.move_to(0,200);c.line_to(W,200);c.stroke()
    for X,w,k,k2,l in((30,230,"#3d5a8c","#2b4069",1250),(215,170,"#7a3f6b","#5a2b50",1120),(905,200,"#3f7a6a","#2c5a4e",1200),(1060,200,"#8c5a3a","#6b4229",1290)):
        c.new_path();c.set_line_width(12);col(c,"#c9ced8");c.move_to(X,190);c.line_to(X,290);c.stroke();c.move_to(X-30,290);c.curve_to(X-w*.6,310,X-w*.6,360,X-w*.5,l);c.line_to(X+w*.5,l);c.curve_to(X+w*.6,360,X+w*.6,310,X+30,290);c.close_path();both(c,k,20);c.set_line_width(9);col(c,k2)
        for d in(-.2,.15):c.move_to(X+w*d,420);c.line_to(X+w*d*1.3,l-20);c.stroke()
    for x,y,w,h,k in((-20,1640,420,300,"#7a5b8c"),(700,1600,420,340,"#8c5a3a")):rr(c,x,y,w,h,20);both(c,k,22);c.rectangle(x+w*.42,y,50,h);col(c,"#e8c07a",.6);c.fill()
    col(c,"#1a0a22",.3);c.paint();BG["cb"]=s;return s
def s4(c,t):
    """inside the cupboard, two years in the dark; second line: closer, a spider has moved in"""
    g=gs(4);e=t-ST[4];two=t>=g[1]["t"]-.08;e2=t-g[1]["t"]+.08;zoom(c,(1.0+.05*e/2) if not two else 1.5+.05*e2,500,760)
    paint(c,cupboard());c.push_group();poly(c,[(880,0),(960,0),(560,H),(60,H)]);col(c,"#ffdf9a",.20);c.fill();c.pop_group_to_source();c.paint()
    closed(c,592,210,1.12,t,rot=.035*sin(t*2.2),look=(.8,-.4) if not two else (.5*sin(t*2),.7),brow=-.9,mood=-.6,talk=lip(t,"C")*.8,blink=blink(t,.1))
    # cobweb to the crook and its spider
    c.set_line_width(4);col(c,"#ffffff",.5)
    for i in range(5):c.move_to(760,232);c.line_to(590+i*38,470-i*16)
    for j in range(3):
        c.move_to(lerp(760,590,.3+.3*j),lerp(232,470,.3+.3*j))
        for i in range(1,5):c.line_to(lerp(760,590+i*38,.3+.3*j),lerp(232,470-i*16,.3+.3*j)+6)
    c.stroke()
    sy=560+40*sin(t*2.5);c.set_line_width(4);col(c,"#ffffff",.7);c.move_to(790,232);c.line_to(790,sy);c.stroke()
    for m in(-1,1):
        for j in range(3):c.set_line_width(8);col(c,INK);c.move_to(790,sy);c.curve_to(790+m*40,sy-40+j*22,790+m*50,sy-20+j*22,790+m*(56),sy+18+j*20);c.stroke()
    circ(c,790,sy,32);both(c,"#8a6bd0",12)
    for m in(-1,1):circ(c,790+m*12,sy-4,10);col(c,"#ffffff");c.fill();circ(c,790+m*12-4,sy-2,5);col(c,INK);c.fill()
    for i in range(18):r=random.Random(i);col(c,"#ffe9b8",.5*r.uniform(.3,1));circ(c,(r.random()*W+20*sin(t+i))%W,(r.random()*1500+t*26)%1500,r.uniform(3,6));c.fill()
    c.identity_matrix()
    if not two:badge(c,"2 साल",e,x=540,y=150) if 0 else None
def s5(c,t):
    """low over the water: a cardboard box drifts in, six eyes shine in the dark of it"""
    p=u(t,5);e=t-ST[5];paint(c,street(),0,-330,1.5,540,900);col(c,"#132f48",.38);c.paint();zoom(c,1+.1*ease(p),540,1040)
    x=lerp(900,520,ease(p*1.1));y=1060+14*sin(t*4);c.save();c.translate(x,y);c.rotate(.07*sin(t*3.1)-.04)
    for m in(-1,1):poly(c,[(m*300,-210),(m*430,-130+12*sin(t*6)),(m*400,-60),(m*290,-130)]);both(c,"#d9a566",20)
    rr(c,-300,-230,600,420,12);both(c,"#c48a4c",24);rr(c,-250,-186,500,250,22);both(c,"#2b1626",16)
    for i,X in enumerate((-150,0,150)):
        if not blink(t,i*.5):
            for m in(-1,1):circ(c,X+m*30,-62+(i%2)*26,19);col(c,("#ffe14d","#8ff0c0","#ffb35c")[i]);c.fill();ell(c,X+m*30,-62+(i%2)*26,6,15);col(c,INK);c.fill()
    c.set_line_width(10);col(c,"#9a6430");c.move_to(-60,110);c.line_to(-60,160);c.move_to(-90,130);c.line_to(-60,104);c.line_to(-30,130);c.stroke();c.restore()
    c.push_group();grad(c,0,1180,0,H,[(0,"#4f93a0"),(1,"#173c56")]);c.move_to(-60,H+60)
    for X in range(-60,W+81,20):c.line_to(X,1196+15*sin(X/85+t*5)+8*sin(X/37-t*4))
    c.line_to(W+80,H+60);c.close_path();c.fill();c.pop_group_to_source();c.paint_with_alpha(.95)
    for j in range(5):
        c.new_path();c.set_line_width(10-j);c.set_line_cap(1);col(c,"#d8f3ff",.55-.08*j);X=((j*310+t*240)%1500)-200;c.move_to(X,1300+j*90);c.curve_to(X+60,1276+j*90,X+120,1324+j*90,X+190,1300+j*90);c.stroke()
    ripples(c,t,1260,1880,18);rain(c,t,110,.75,2900)
def s6(c,t):
    """straight from above: three kittens in the umbrella, which floats like a round boat"""
    p=u(t,6);e=t-ST[6];grad(c,0,0,W,H,[(0,"#3f8c9e"),(1,"#1f5670")]);c.paint();ripples(c,t,0,H,34)
    z=lerp(1.5,1,ease(e/.35))*(1+.04*p);zoom(c,z,540,790);c.translate(540,800);c.rotate(-.1+.2*p+.03*sin(t*4))
    for j in range(3):c.new_path();c.set_line_width(12-3*j);col(c,"#d8f3ff",.55-.15*j);circ(c,0,0,530+j*44+10*sin(t*4+j));c.stroke()
    R_=490;P=[(R_*cos(i*pi/4+pi/8),R_*sin(i*pi/4+pi/8)) for i in range(8)]
    def rim():
        c.new_path();c.move_to(*P[0])
        for i in range(8):a=i*pi/4+pi/4;c.curve_to(R_*.93*cos(a-.13),R_*.93*sin(a-.13),R_*.93*cos(a+.13),R_*.93*sin(a+.13),*P[(i+1)%8])
        c.close_path()
    rim();both(c,YEL,30)
    for i in range(0,8,2):c.new_path();c.move_to(0,0);c.line_to(*P[i]);a=i*pi/4+pi/4;c.curve_to(R_*.93*cos(a-.13),R_*.93*sin(a-.13),R_*.93*cos(a+.13),R_*.93*sin(a+.13),*P[(i+1)%8]);c.close_path();col(c,YEL2);c.fill()
    for q in P:c.set_line_width(13);col(c,"#8a4a14");c.move_to(0,0);c.line_to(*q);c.stroke();circ(c,*q,15);both(c,"#dfe6ee",12)
    # grandfather's checked towel under them
    c.save();c.rotate(.2);rr(c,-330,-300,660,600,90);both(c,"#e9484f",22);rr(c,-320,-290,640,580,84);c.clip();col(c,"#ffffff",.5)
    for i in range(-4,5):c.rectangle(i*84-12,-320,24,640);c.fill();c.rectangle(-340,i*84-12,680,24);c.fill()
    c.restore();c.new_path();hp=[-16*abs(sin(t*6+i*1.1)) for i in range(3)]
    cat(c,-168,-10+hp[1],1.2,t,1,rot=-.14,look=(.2,-.6));cat(c,172,0+hp[2],1.2,t,2,rot=.14,look=(-.2,-.6))
    line_(c,[(0,-70),(20,-200),(60,-330),(100,-420)],"#dfe6ee",18,9);line_(c,[(100,-420),(128,-500),(240,-500),(226,-400)],"#9a5a2e",42,12)
    cat(c,0,262+hp[0],1.36,t,0,look=(0,-.6))
    c.identity_matrix()
    for i in range(6):q=(e*.5+i*.17)%1;heart(c,150+i*156+24*sin(t*2+i),620-q*520,30*sin(pi*q)+4,("#ff3f6c","#ffffff")[i%2])
    rain(c,t,34,.3)
def inside_cats(t,sl=0):
    def f(c):
        cat(c,-176,26,.98,t,1,rot=-.08,sleep=sl,look=(.5,0));cat(c,182,26,.98,t,2,rot=.08,look=(-.5,-.3));cat(c,6,40,1.06,t,0,sleep=sl,look=(0,-.8))
    return f
def s7(c,t):
    """after the rain: rainbow, grandfather dry in a shawl of sunlight, kittens lean out of the umbrella"""
    p=u(t,7);e=t-ST[7];paint(c,street("clear"));c.save();rays(c,540,420,t,.2);c.restore();zoom(c,1.0+.06*ease(p),540,900)
    dada(c,540,640,1.16,t,wet=0,foot=900,arms=((-330,300),(330,300)),look=(.2*sin(t*2),1),brow=-.1,mood=1,tilt=.05*sin(t*2.4),blink=blink(t,.4))
    canopy(c,540,1010+6*sin(t*4),1.16,t,shaft=60,inside=inside_cats(t),look=(0,.0) if e<1 else (.1,-.9),brow=-.1,mood=1,talk=lip(t,"C"))
    for m in(-1,1):circ(c,540+m*392,1010,54);both(c,SKN,22)
    for i in range(10):r=random.Random(i);q=(t*.35+r.random())%1;col(c,"#ffffff",.9*sin(pi*q));X,Y=r.random()*W,300+r.random()*900;poly(c,[(X,Y-22),(X+6,Y-6),(X+22,Y),(X+6,Y+6),(X,Y+22),(X-6,Y+6),(X-22,Y),(X-6,Y-6)]);c.fill()
def s8(c,t):
    """a hand posts a letter; the old letterbox lights up, a kitten sits on his hat"""
    p=u(t,8);e=t-ST[8];paint(c,street("clear"),115,-60,1.3,540,900);zoom(c,1+.06*ease(p),540,900);k=ease((e-.1)/.75);in_=e>.9
    hop=-34*abs(sin((e-.9)*8))*(in_ and e<1.8);sh=6*sin(t*40)*(.85<e<1.05)
    c.save();c.translate(0,hop)
    ell(c,500,1480-hop,330,40);col(c,"#3b2440",.35);c.fill()
    cat(c,500,505+6*sin(t*5),.98,t,0,look=(.3,.9),body=0,paws=1)
    box_(c,500+sh,1470,1.5,t,rot=.03*sin(t*6),talk=(.75 if .25<e<.95 else max(.45 if in_ else 0,lip(t,"B"))),look=(1,.2) if e<.9 else (.1,-.5),brow=-.1,mood=1,arms=None if not in_ else ((-272,-470+20*sin(t*16)),(272,-470-20*sin(t*16))))
    c.restore()
    if e<1.25:
        q=ease((e-.95)/.25);lx=lerp(1120,690,k)+520*q;ly=lerp(1180,1060,k)+60*q
        if not in_:
            c.save();c.translate(lx-80,ly);c.rotate(-.12);rr(c,-120,-74,240,148,12);both(c,"#fff6e0",18);c.set_line_width(9);col(c,INK);c.move_to(-112,-66);c.line_to(0,14);c.line_to(112,-66);c.stroke();heart(c,0,16,22);c.restore()
        line_(c,[(lx+520,ly+330),(lx+360,ly+230),(lx+240,ly+110),(lx+60,ly+20)],"#fff8e8",104,15);circ(c,lx+40,ly+12,62);both(c,SKN,22)
    if in_:
        for i in range(9):
            q=clamp((e-.9)*.5)
            if q>.97 or q<.05:continue
            a=-pi/2+(i-4)*.36;heart(c,500+(330+330*q)*cos(a),800+(420+240*q)*sin(a),34*sin(pi*clamp(q*1.05)) +3,("#ff3f6c","#ffe14d","#ffffff")[i%3])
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
