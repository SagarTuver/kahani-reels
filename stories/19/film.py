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
# ---- story 19: टेढ़ा पायदान किसने जोड़ा? (a library ladder: proud polished top rung, a crooked little plank tied on with a pink ribbon, a small boy and his big sister)
SUBY={1:1450,4:1480,5:1480,6:1490,7:1500,8:1480,9:1500}
INK="#22161c"
def u(t,sc):return (t-ST[sc])/(EN[sc]-ST[sc])
def blink(t,o=0):return (t+o)%2.3<.11
def ell(c,x,y,rx,ry):
    c.save();c.translate(x,y);c.scale(rx,ry);circ(c,0,0,1);c.restore()
def both(c,k,w=18):
    """ink outline + fill of the current path"""
    c.set_line_join(1);c.set_line_width(w);col(c,INK);c.stroke_preserve();col(c,k);c.fill()
def heart(c,x,y,s,k="#ff3f6c",o=8):
    for w,q in((o,INK),(0,k)):
        c.new_path();c.move_to(x,y+s*.9);c.curve_to(x-s*1.5,y-s*.1,x-s*.8,y-s*1.1,x,y-s*.35);c.curve_to(x+s*.8,y-s*1.1,x+s*1.5,y-s*.1,x,y+s*.9);c.close_path();col(c,q)
        if w:c.set_line_width(w*2);c.set_line_join(1);c.stroke()
        else:c.fill()
PNK="#ff4f9a";PNK2="#c9246c";OAK="#f5a93b";OAK2="#c9772a";PINE="#ffe0a3"
def shelves(h=H,veil=.38,seed=2):
    """wall of books in a teal shelf; h may be taller than the picture for camera moves"""
    q=f"sh{h}{veil}{seed}"
    if q in BG:return BG[q]
    s=C.ImageSurface(C.FORMAT_RGB24,W,h);c=C.Context(s);col(c,"#0c4a52");c.paint();r=random.Random(seed)
    for row in range(h//310+2):
        y=row*310+250;x=-20
        while x<W:
            w=r.randint(34,74);bh=r.randint(150,222)
            if r.random()<.1:x+=w*1.3;continue
            k=r.choice(["#e2574c","#f2a33c","#3c8fd0","#8a5cc4","#4fb07a","#f4dfb2","#d9487e","#2f6f9f","#e9c13b"])
            c.save();c.translate(x,y);c.rotate(.09 if r.random()<.1 else 0);rr(c,0,-bh,w-3,bh,6);both(c,k,7);col(c,"#ffffff",.5);c.rectangle(5,-bh+24,w-13,8);c.fill();c.rectangle(5,-bh+bh*.6,w-13,18);c.fill();c.restore();x+=w
        col(c,INK);c.rectangle(0,y-4,W,50);c.fill();col(c,"#1f8f8c");c.rectangle(0,y+4,W,34);c.fill();col(c,"#5fc9bd");c.rectangle(0,y+4,W,7);c.fill()
    col(c,"#0a3c48",veil);c.paint();BG[q]=s;return s
def room(tod=0):
    """reading room opposite the shelves: coral wall, tall arched window; tod 0 bright noon, 1 evening lamp"""
    if f"rm{tod}" in BG:return BG[f"rm{tod}"]
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s)
    grad(c,0,0,0,H,[(0,"#ff9d7a"),(1,"#ffcf9a")] if not tod else [(0,"#4a2a6a"),(1,"#a8486a")]);c.paint()
    col(c,"#ffffff",.13)
    for i in range(7):c.rectangle(i*170+20,0,70,H);c.fill()
    c.new_path();c.move_to(250,1180);c.line_to(250,470);c.curve_to(250,90,830,90,830,470);c.line_to(830,1180);c.close_path();both(c,"#fff6e0",26)
    c.new_path();c.move_to(290,1150);c.line_to(290,480);c.curve_to(290,140,790,140,790,480);c.line_to(790,1150);c.close_path();c.save();c.clip()
    grad(c,0,150,0,1150,[(0,"#4fb9ee"),(1,"#e6f8ff")] if not tod else [(0,"#14184a"),(1,"#5a3f8a")]);c.paint()
    if tod:
        r=random.Random(5)
        for _ in range(40):col(c,"#ffffff",.85);circ(c,290+r.random()*500,180+r.random()*700,r.uniform(2,5));c.fill()
        col(c,"#fff3c4");circ(c,660,400,58);c.fill();col(c,"#1c2054");circ(c,684,384,52);c.fill()
    else:
        cloud(c,420,420,1.2,"#ffffff",.9);cloud(c,690,620,1,"#ffffff",.8)
        for X,Y,R_ in((330,1120,150),(540,1160,170),(760,1110,160)):circ(c,X,Y,R_);both(c,"#46b86a",12)
    c.restore();c.new_path();c.set_line_width(20);col(c,"#fff6e0");c.move_to(540,170);c.line_to(540,1150);c.move_to(290,620);c.line_to(790,620);c.stroke()
    col(c,INK);c.rectangle(0,1330,W,12);c.fill();grad(c,0,1342,0,H,[(0,"#c8714a"),(1,"#8a4434")] if not tod else [(0,"#7a3a5c"),(1,"#45204a")]);c.rectangle(0,1342,W,H);c.fill()
    c.set_line_width(5);col(c,INK,.2)
    for i in range(9):c.move_to(540+(i-4)*170,1342);c.line_to(540+(i-4)*420,H)
    c.stroke();BG[f"rm{tod}"]=s;return s
def rail(c,x0,y0,x1,y1,w=56):
    c.set_line_cap(1)
    for o,k in((22,INK),(0,OAK)):c.set_line_width(w+o);col(c,k);c.move_to(x0,y0);c.line_to(x1,y1);c.stroke()
    c.set_line_width(w*.2);col(c,"#ffd98a");c.move_to(x0-w*.24,y0);c.line_to(x1-w*.24,y1);c.stroke()
def rung(c,x,y,w,h=58):
    rr(c,x-w/2,y-h/2,w,h,h*.4);both(c,OAK2,18);col(c,"#f0a24e");rr(c,x-w/2+14,y-h/2+8,w-28,11,5);c.fill()
def bow(c,x,y,s,t=0,o=0):
    """ribbon lashing with a bow"""
    c.save();c.translate(x,y);c.scale(s,s)
    for m in(-1,1):
        c.save();c.rotate(m*(.5+.1*sin(t*4+o)));poly(c,[(-14,10),(14,10),(22,120),(0,98),(-22,120)]);both(c,PNK2,12);c.restore()
    for m in(-1,1):
        c.new_path();c.move_to(0,0);c.curve_to(m*40,-80,m*120,-70,m*108,0);c.curve_to(m*120,64,m*40,66,0,0);c.close_path();both(c,PNK,13)
        c.new_path();c.move_to(m*26,0);c.curve_to(m*50,-26,m*80,-26,m*78,0);c.curve_to(m*78,22,m*50,24,m*26,0);col(c,PNK2);c.fill()
    rr(c,-25,-27,50,54,18);both(c,"#ff86bd",12);c.restore();c.new_path()
def lash(c,x,y,h,s=1):
    for d in(-24,8):rr(c,x-44*s,y+d*s-h*0,88*s,26*s,10*s);both(c,PNK,11)
def noodle(c,x,y,bx,by,ex,ey,k,w=20,glove="#ffffff"):
    c.set_line_cap(1)
    for o,q in((12,INK),(0,k)):c.set_line_width(w+o);col(c,q);c.move_to(x,y);c.curve_to(bx,by,bx,by,ex,ey);c.stroke()
    circ(c,ex,ey,27);both(c,glove,13)
def top(c,x,y,s,t,rot=0,arms=None,**f):
    """ऊपर: wide polished mahogany rung, brass caps, moustache; origin = centre, 620 x 200"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    rr(c,-310,-104,620,208,66);both(c,"#9c2f3a",24);c.save();rr(c,-310,-104,620,208,66);c.clip();col(c,"#c94c50");rr(c,-320,-98,640,46,20);c.fill();c.set_line_width(7);col(c,"#7a1f2e",.7)
    for d in(40,74):c.move_to(-310,d);c.curve_to(-120,d-16,120,d+18,310,d);c.stroke()
    for m in(-1,1):c.rectangle(m*265-50,-110,100,220);col(c,"#ffc93c");c.fill();c.rectangle(m*252-8,-110,14,220);col(c,"#fff0a8");c.fill();c.rectangle(m*214-5,-110,10,220);col(c,INK);c.fill()
    c.restore();c.new_path()
    for m in(-1,1):ell(c,m*136,34,26,16);col(c,"#ff8a7a",.6);c.fill()
    face(c,0,-26,.98,gap=62,**f)
    col(c,"#2a1216");c.move_to(0,18);c.curve_to(30,8,70,22,92,16);c.curve_to(112,10,112,-8,98,-10);c.curve_to(130,-14,138,34,84,40);c.curve_to(50,44,20,38,0,28);c.curve_to(-20,38,-50,44,-84,40);c.curve_to(-138,34,-130,-14,-98,-10);c.curve_to(-112,-8,-112,10,-92,16);c.curve_to(-70,22,-30,8,0,18);c.fill()
    if arms:
        for m,h in zip((-1,1),arms):
            if h:noodle(c,m*205,40,(m*205+h[0])/2+m*70,(40+h[1])/2+40,h[0],h[1],"#9c2f3a",20,"#fff6e0")
    c.restore();c.new_path()
def plank(c,x,y,s,t,rot=-.07,ties=1,arms=None,w=560,**f):
    """नीचे: rough pale offcut, not straight, tied on with ribbons; origin = centre"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);h=w/2
    def p():
        c.new_path();c.move_to(-h,-78);c.line_to(-h*.3,-98);c.line_to(h*.55,-88);c.line_to(h,-96);c.line_to(h-22,-40);c.line_to(h+12,0);c.line_to(h-10,92);c.line_to(h*.2,104);c.line_to(-h*.6,92);c.line_to(-h-8,100);c.line_to(-h+20,30);c.close_path()
    p();both(c,PINE,24);c.save();p();c.clip();c.set_line_width(7);col(c,"#e0ad62")
    for d in(-62,-20,60,84):c.move_to(-h,d);c.curve_to(-h*.4,d+18,h*.3,d-20,h,d+6);c.stroke()
    ell(c,h*.63,40,30,20);col(c,"#e0ad62");c.fill();ell(c,h*.63,40,15,9);col(c,"#b9803e");c.fill();c.restore();c.new_path()
    for m in(-1,1):ell(c,m*122,40,24,15);col(c,"#ff8a7a",.65);c.fill()
    face(c,0,-22,1.0,gap=56,**f)
    if arms:
        for m,q in zip((-1,1),arms):
            if q:noodle(c,m*150,50,(m*150+q[0])/2+m*60,(50+q[1])/2+50,q[0],q[1],PINE,18,"#ffffff")
    if ties:
        for m in(-1,1):c.save();c.translate(m*(h-68),0);c.rotate(-rot);lash(c,0,-4,0,1.25);bow(c,0,-4,.78*ties,t,m);c.restore()
    c.restore();c.new_path()
SKN="#d39a68";SKN2="#b67c4c"
def legs_(c,y0,y1,w,k,sock):
    """two trouser legs and socks from y0 down to the soles at y1"""
    for m in(-1,1):
        ell(c,m*w*.56,y1-20,w*.4,34);both(c,sock,18)
    c.new_path();c.move_to(-w,y0);c.line_to(-w*.98,y1-44);c.line_to(-14,y1-44);c.line_to(0,min(y0+150,y1-90));c.line_to(14,y1-44);c.line_to(w*.98,y1-44);c.line_to(w,y0);c.close_path();both(c,k,20)
def body(c,k,hem):
    c.new_path();c.move_to(-76,14);c.curve_to(-165,26,-196,80,-206,190);c.line_to(-210-hem*.06,hem);c.line_to(210+hem*.06,hem);c.line_to(206,190);c.curve_to(196,80,165,26,76,14);c.close_path();both(c,k,22)
def arms_(c,arms,k,sk):
    for m,h in zip((-1,1),arms):
        if h:
            bx,by=(m*190+h[0])/2+m*50,(110+h[1])/2+50;c.set_line_cap(1)
            for w,q in((84,INK),(62,k)):c.set_line_width(w);col(c,q);c.move_to(m*170,110);c.curve_to(bx,by,bx,by,*h);c.stroke()
            circ(c,h[0],h[1],44);both(c,sk,20)
def chhotu(c,x,y,s,t,arms=(None,None),talk=0,tilt=0,foot=430,**f):
    """front view of छोटू: a cloud of curls, gap tooth, green dungarees on a white tee; origin = chin"""
    c.save();c.translate(x,y);c.scale(s,s);body(c,"#ffffff",min(330,foot-120));legs_(c,min(260,foot-170),foot,214,"#26a65b","#ff6b4a")
    rr(c,-132,110,264,min(240,foot-170),40);both(c,"#26a65b",18);col(c,"#26a65b");c.rectangle(-123,min(268,foot-162),246,90);c.fill()
    for m in(-1,1):
        c.set_line_cap(1)
        for w,q in((52,INK),(32,"#26a65b")):c.set_line_width(w);col(c,q);c.move_to(m*112,135);c.line_to(m*128,40);c.stroke()
        circ(c,m*104,146,17);both(c,"#ffd23f",10)
    star_(c,0,232,52,"#ffd23f")
    rr(c,-46,-34,92,72,24);both(c,SKN2)
    c.save();c.rotate(tilt)
    C_=[(-150,-150,56),(-166,-226,58),(-118,-292,62),(-44,-326,66),(40,-328,64),(116,-292,62),(164,-226,58),(150,-150,56)]
    for X,Y,q in C_:circ(c,X,Y,q);col(c,INK);c.fill()
    for X,Y,q in C_:circ(c,X,Y,q-10);col(c,"#5a3420");c.fill()
    for m in(-1,1):circ(c,m*166,-110,34);both(c,SKN2)
    ell(c,0,-128,164,148);both(c,SKN,20);col(c,"#5a3420")
    for X,Y,q in((-112,-234,44),(-50,-262,50),(20,-264,48),(88,-246,46)):circ(c,X,Y,q);c.fill()
    for m in(-1,1):ell(c,m*104,-72,28,18);col(c,"#ff7a5e",.6);c.fill()
    face(c,0,-122,1.12,gap=62,talk=talk,**f);ell(c,0,-82,19,14);col(c,SKN2);c.fill()
    if talk>.3:rr(c,-9,-52,18,13,4);col(c,"#ffffff");c.fill()
    c.restore();arms_(c,arms,"#ffffff",SKN);c.restore();c.new_path()
def star_(c,x,y,r,k):
    poly(c,[(x+(r if i%2==0 else r*.48)*sin(i*pi/5),y-(r if i%2==0 else r*.48)*cos(i*pi/5)) for i in range(10)]);both(c,k,12)
def didi(c,x,y,s,t,arms=(None,None),talk=0,tilt=0,foot=660,**f):
    """front view of दीदी: one plait still tied with the pink ribbon, the other side loose; origin = chin"""
    c.save();c.translate(x,y);c.scale(s,s);HR="#2b1a2e"
    # loose hair on her left (picture right)
    c.new_path();c.move_to(60,-330);c.curve_to(250,-320,210,-120,246,0);c.curve_to(270,90,200+10*sin(t*3),170,236,250);c.curve_to(170,260,110,180,96,60);c.close_path();both(c,HR,22)
    legs_(c,foot-200,foot,170,"#fff6e0","#ff8a3c");body(c,"#5b5be0",foot-130);col(c,"#ffe27a")
    for i in range(10):
        for j in range(int((foot-270)//62)+1):circ(c,-180+i*40+(j%2)*20,110+j*62,7);(c.fill() if abs(-180+i*40)<180 else c.new_path())
    poly(c,[(-80,8),(0,104),(80,8)]);both(c,SKN2,14)
    rr(c,-46,-34,92,80,24);both(c,SKN2)
    c.save();c.rotate(tilt)
    for m in(-1,1):circ(c,m*160,-116,31);both(c,SKN2)
    ell(c,0,-170,178,174);both(c,HR,20);ell(c,0,-122,154,138);col(c,SKN);c.fill()
    c.save();ell(c,0,-164,176,170);c.clip();c.new_path();c.move_to(-190,-120);c.curve_to(-140,-150,-50,-210,-20,-262);c.curve_to(30,-200,120,-170,190,-120);c.line_to(190,-360);c.line_to(-190,-360);c.close_path();col(c,HR);c.fill();c.restore();c.new_path()
    for m in(-1,1):ell(c,m*104,-70,26,17);col(c,"#ff7a5e",.55);c.fill()
    face(c,0,-122,1.1,gap=62,talk=talk,**f);ell(c,0,-82,17,13);col(c,SKN2);c.fill();c.restore()
    # plait on picture left, ribbon at its end
    for i,(X,Y) in enumerate(((-182,-60),(-196,0),(-204,60),(-206,118))):ell(c,X+4*sin(t*3+i*.4),Y,40-i*3,44);both(c,HR,16)
    for m in(-1,1):poly(c,[(-206,180),(-206+m*34,250),(-206,232)]);both(c,HR,12)
    bow(c,-206,172,.62,t);arms_(c,arms,"#5b5be0",SKN);c.restore();c.new_path()
def shoe(c,x,y,s,k,k2,leg,m=1):
    """big grown-up leg and shoe, side view, sole at y"""
    c.save();c.translate(x,y);c.scale(s*m,s);c.new_path();c.move_to(-120,-190);c.line_to(-130,-1500);c.line_to(130,-1500);c.line_to(104,-190);c.close_path();both(c,leg,24)
    c.new_path();c.move_to(-130,-20);c.curve_to(-150,-130,-130,-200,-100,-210);c.line_to(90,-210);c.curve_to(120,-130,240,-130,300,-90);c.curve_to(330,-60,330,-30,320,-20);c.close_path();both(c,k,24)
    rr(c,-140,-34,470,42,18);both(c,k2,18);c.set_line_width(13);col(c,"#ffffff")
    for i in range(3):c.move_to(70+i*44,-168+i*14);c.line_to(110+i*44,-120+i*8);c.stroke()
    c.restore();c.new_path()
def rays_(c,x,y,a0,a1,n,k,a):
    for i in range(n):
        q=lerp(a0,a1,(i+.5)/n);d=.05;poly(c,[(x,y),(x+2400*cos(q-d),y+2400*sin(q-d)),(x+2400*cos(q+d),y+2400*sin(q+d))]);col(c,k,a);c.fill()
def motes(c,t,n=22,k="#fff0b0",a=.8):
    for i in range(n):r=random.Random(i);col(c,k,a*r.uniform(.3,1));circ(c,(r.random()*W+30*sin(t+i))%W,(r.random()*H-t*40*r.uniform(.4,1.2))%H,r.uniform(3,8));c.fill()
def s1(c,t):
    """whole ladder before the books: polished rung on top, crooked thing at the bottom"""
    p=u(t,1);paint(c,shelves());rays_(c,1200,-200,2.0,2.7,4,"#fff2b0",.13);zoom(c,1+.06*ease(p),540,900)
    for m in(-1,1):rail(c,540+m*255,-60,540+m*330,1380,58)
    rung(c,540,600,620)
    top(c,540,360,1.12,t,rot=.03*sin(t*9),look=(0,1),brow=.5,mood=-.4,talk=max(lip(t,"U"),.7 if t<.12 else 0))
    plank(c,540,1165,1.12,t,rot=-.1+.02*sin(t*14),look=(.2*sin(t*5),-1),brow=-.7,mood=-.3,blink=blink(t,.4))
    c.identity_matrix();text(c,"टेढ़ा पायदान",540,705,160,1060,fg="#ffe14d",st="#7a0f4a",stroke=24);text(c,"किसने जोड़ा?",540,880,150,1060,fg="#ffffff",st="#7a0f4a",stroke=22)
def s2(c,t):
    """close on the little one; then last night: two hands, a torch, a ribbon"""
    p=u(t,2);e=t-ST[2];n=ease((e-.55)/.18)
    if n<1:
        paint(c,shelves(),0,-300,1.7,540,900);zoom(c,1+.05*p,540,900)
        for m in(-1,1):rail(c,540+m*400,-60,540+m*420,2000,96)
        plank(c,540,850,1.62,t,rot=-.05+.03*sin(t*18),arms=((-250,-170+10*sin(t*20)),(250,-170-10*sin(t*20))),look=(.8*sin(t*9),0),brow=-.8,mood=-.3,talk=lip(t,"L"))
    if n>0:
        c.identity_matrix();c.push_group();col(c,"#0b1038");c.paint();paint_a=.5;c.save();c.translate(540,900);c.scale(1.7,1.7);c.translate(-540,-900);c.set_source_surface(shelves());c.paint_with_alpha(.22);c.restore()
        for m in(-1,1):rail(c,340+m*400,-60,340+m*420,2000,96)
        col(c,"#0b1038",.55);c.paint();c.translate(-200,0);glow(c,760,860,620,"#fff0a8",.85)
        plank(c,540,880,1.62,t,rot=-.05,ties=0,blink=True,brow=-.1,mood=.1)
        c.save();c.translate(540,880);c.scale(1.62,1.62);lash(c,212,-4,0,1.25);q=ease((e-.7)/.7);bow(c,212,-4,.25+.6*q,t);c.restore()
        bx,by=884,874;d=70+130*q+8*sin(t*20)
        for m in(-1,1):
            hx,hy=bx+m*d,by-26+20*sin(t*9);c.set_line_cap(1)
            for w,k in((168,INK),(140,"#5b5be0")):c.set_line_width(w);col(c,k);c.move_to(bx+m*300,2050);c.curve_to(bx+m*330,1450,bx+m*240,1150,hx+m*30,hy+110);c.stroke()
            circ(c,hx,hy,72);both(c,SKN,22)
            for j in range(3):c.set_line_width(7);col(c,SKN2);c.move_to(hx-m*(50-j*6),hy-22+j*20);c.line_to(hx-m*18,hy-22+j*20);c.stroke()
        c.pop_group_to_source();c.paint_with_alpha(n)
def s3(c,t):
    """worm's eye: the top rung far up in a golden light, rails racing up"""
    p=u(t,3);e=t-ST[3];grad(c,0,0,0,H,[(0,"#ffdf6e"),(.5,"#ff9a3c"),(1,"#c23a4e")]);c.paint();rays(c,540,620,t*4,.38)
    # leaning shelves in perspective
    for m in(-1,1):
        poly(c,[(540+m*300,-20),(540+m*560,-20),(540+m*560,H),(540+m*520,H)]);col(c,"#14606a",.9);c.fill()
        for i in range(9):y=i*i*26+40;x0=lerp(300,520,y/H);col(c,("#e2574c","#f4dfb2","#3c8fd0")[i%3]);poly(c,[(540+m*(x0+14),y),(540+m*560,y-30),(540+m*560,y+i*30+6),(540+m*(x0+18),y+i*26+14)]);c.fill()
    for m in(-1,1):rail(c,540+m*330,560,540+m*620,2050,84)
    for y,w in((1130,840),(1640,1050)):rung(c,540,y,w,74+y*.02)
    z=1+.5*ease(e/.25);b=1.0*min(z,1.5)
    top(c,540,670-14*abs(sin(t*6)),b,t,rot=.04*sin(t*7),arms=((-130,170),(262,-210+20*sin(t*10))),look=(0,.7),brow=.45,mood=.9,talk=lip(t,"U"))
    for i in range(6):q=(t*.9+i*.17)%1;a=i*1.1;star_(c,540+440*cos(a),600+330*sin(a),(26)*sin(pi*q)+2,"#fff6c4")
def s4(c,t):
    """grown-up shoes step right over him"""
    p=u(t,4);e=t-ST[4];paint(c,shelves(),0,-200,1.5,540,900);col(c,"#06222e",.5);c.paint();col(c,INK);c.rectangle(0,1590,W,500);c.fill();col(c,"#5d3b46");c.rectangle(0,1604,W,500);c.fill()
    for m in(-1,1):rail(c,540+m*345,-60,540+m*360,1640,76)
    plank(c,540,1190,1.32,t,rot=-.08,look=(.7*cos(pi*p),-.9),brow=-1,mood=-.9,talk=lip(t,"L")*.6,tear=(t*.8)%1+.01)
    rung(c,540,700,800,84)
    for i,(k,k2,l) in enumerate((("#3a4a8c","#e9edf5","#6b7a8f"),("#8a4a2c","#3a2018","#3f5f52"))):
        q=clamp((e-.05-i*.72)/.85)
        if 0<q<1:
            x=lerp(-420,1350,q);y=1010-260*sin(pi*q);c.save();c.translate(x,y);c.rotate(-.28*cos(pi*q));shoe(c,0,0,1.15,k,k2,l);c.restore()
def s5(c,t):
    """floor level: a tiny star sock comes to the little plank"""
    p=u(t,5);e=t-ST[5];paint(c,room(0),0,-235,1.5,540,900);zoom(c,1.02+.06*ease(p),540,1000)
    for m in(-1,1):rail(c,540+m*345,-60,540+m*360,1700,76)
    k=ease((e-.15)/.7);fx=lerp(1250,640,k);fy=lerp(560,1008,ease(k*k))-60*sin(pi*k)
    plank(c,540,1180+10*ease((e-.85)/.1),1.32,t,rot=-.08+.07*ease((e-.85)/.15),look=(.8*(1-k)+.1,-1),brow=-.9,mood=.3+.7*k,talk=lip(t,"L"))
    c.save();c.translate(fx,fy);c.rotate(.3*(1-k));c.scale(.95,.95)
    c.new_path();c.move_to(-66,-190);c.line_to(-74,-1300);c.line_to(90,-1300);c.line_to(74,-190);c.close_path();both(c,"#26a65b",22)
    c.new_path();c.move_to(-66,-240);c.line_to(-72,-60);c.curve_to(-90,20,-20,38,40,38);c.curve_to(40,38,0,38,-170,38);c.curve_to(-240,30,-230,-60,-150,-70);c.curve_to(-100,-80,-66,-110,-66,-180);c.move_to(-66,-240)
    c.new_path();c.move_to(70,-240);c.line_to(76,-20);c.curve_to(78,34,40,40,0,40);c.line_to(-170,40);c.curve_to(-250,34,-246,-66,-150,-76);c.curve_to(-96,-84,-66,-120,-66,-240);c.close_path();both(c,"#fff6e0",22)
    rr(c,-84,-262,172,50,20);both(c,"#ff6b4a",18);star_(c,6,-96,40,"#ff6b4a")
    c.set_line_width(9);col(c,"#e0c9a0")
    for i in range(2):c.move_to(-190+i*36,-36);c.line_to(-186+i*36,-4);c.stroke()
    c.restore();c.new_path()
    if e>.85:
        for i in range(9):q=(e-.85)*2.2;a=pi+i*pi/8;col(c,"#fff2c0",max(0,1-q));circ(c,560+(190+240*q)*cos(a),1060+(50+150*q)*sin(a),12);c.fill()
def s6(c,t):
    """seen from between the books: छोटू stands on the little plank, दीदी holds the ladder"""
    p=u(t,6);e=t-ST[6];paint(c,room(0));rays_(c,540,300,.9,2.3,5,"#fff6c0",.2);zoom(c,1+.05*ease(p),540,900)
    up=ease(e/.3);didi(c,150,905,.88,t,arms=(None,(150,330)),look=(.9,-.2),brow=-.5,mood=1,blink=blink(t,.5),tilt=.06)
    chhotu(c,615,700+150*(1-up)-10*abs(sin(t*8)),1.06,t,arms=(None,(185,-330+20*sin(t*13))),talk=lip(t,"C"),look=(-.5,.1) if e<1 else (0,-.5),brow=-.15,mood=1,tilt=.05*sin(t*5))
    for m in(-1,1):rail(c,610+m*300,-60,610+m*330,1600,64)
    circ(c,285,1210,44);both(c,SKN,20)
    rung(c,610,975,660,64);circ(c,432,966,46);both(c,SKN,20)
    plank(c,610,1235,1.15,t,rot=-.05,look=(0,-1),brow=-.5,mood=1)
def s7(c,t):
    """the top rung leans down and sees: one plait without its ribbon"""
    p=u(t,7);e=t-ST[7];paint(c,room(0),0,0,1.5,540,700);zoom(c,1+.08*ease(p),540,1000)
    for m in(-1,1):rail(c,540+m*285,-60,540+m*300,1900,70)
    didi(c,540,1050,1.5,t,look=(.75,.5) if e<.8 else (0,-.9),brow=-.5,mood=.8,blink=.75<e<.9,tilt=.05*sin(t*3))
    top(c,540,lerp(40,330,ease(e/.25)),1.2,t,rot=.06*sin(t*6),arms=(None,None),look=(-.6+1.3*ease((e-.6)/.3),1),brow=-.9,mood=.3,talk=lip(t,"U"))
    # twinkle on the ribbon, question mark of dots where the other one should be
    q=ease(e/.2);c.set_line_width(13);c.set_dash([30,24],t*60);col(c,"#ffe14d");k=ease((e-.6)/.25);X,Y=lerp(231,862,k),lerp(1308,1290,k);circ(c,X,Y,150*q);c.stroke();c.set_dash([])
    if k>.9:c.push_group();bow(c,862,1282,.9,t);c.pop_group_to_source();c.paint_with_alpha(.62+.3*sin(t*14))
VH=3400
def s8(c,t):
    """the camera climbs with him from the lowest plank to the top"""
    p=u(t,8);e=t-ST[8];D=EN[8]-ST[8];k=ease((e-.35)/(D*.62));cam=lerp(VH-H,0,k)
    c.save();c.translate(0,-cam);c.set_source_surface(shelves(VH,.3,7));c.paint();rays_(c,540,-300,.9,2.3,5,"#fff3b0",.22)
    for m in(-1,1):rail(c,540+m*300,420,540+m*310,VH-140,62)
    Y0=VH-720
    # boy behind the ladder, climbing
    by=lerp(Y0-470,640,k);st=sin(k*26)
    R_=[1180,1540,1900,2260]
    chhotu(c,540,by-14*abs(st),1.05,t,arms=((-170,lerp(150,-60,.5+.5*st)),(170,lerp(150,-60,.5-.5*st))) if k<.97 else (None,(190,-330)),look=(0,-.8) if k<.97 else (.7,-.8),brow=-.3,mood=1,tilt=.05*st)
    for y in R_:rung(c,540,y,650,62)
    if k>.97:
        c.save();c.translate(760,300-20*ease((e-D*.7)/.3));c.rotate(.12+.05*sin(t*6));glow(c,0,0,330,"#fff3a0",.9);rr(c,-95,-130,190,250,16);both(c,"#e2403c",20);c.rectangle(-72,-126,12,242);col(c,"#ffb0a0");c.fill();star_(c,14,-10,56,"#ffd23f");c.restore();circ(c,748,412,46);both(c,SKN,20)
    top(c,540,815,1.15,t,look=(0,1) if k<.97 else (.1,-.6),brow=-.4,mood=1,talk=lip(t,"U"),blink=blink(t,.3))
    plank(c,540,Y0+60,1.15,t,rot=-.05,look=(0,-1),brow=-.5,mood=1)
    c.restore();motes(c,t)
def s9(c,t):
    """evening: the little plank is the book stand, between the two of them"""
    p=u(t,9);e=t-ST[9];paint(c,room(1));glow(c,540,930,760,"#ffc46a",.6);zoom(c,1+.06*ease(p),540,1000)
    for m in(-1,1):rail(c,540+m*235,-60,540+m*250,1560,58)
    rung(c,540,330,520,58);rung(c,540,640,530,58)
    didi(c,212,880,.84,t,look=(.9,.7),brow=-.3,mood=1,tilt=.07,blink=blink(t,.5),talk=.25+.4*abs(sin(t*7)) if e>1.9 else 0)
    chhotu(c,868,905,.82,t,foot=620,look=(-.9,.6),brow=-.5,mood=1,tilt=-.08,blink=blink(t,1.3))
    glow(c,540,1025,300,"#fff6c8",.7);plank(c,540,1235,1.2,t,rot=-.05+.02*sin(t*6),look=(0,-.9) if e>1.6 else (.2*sin(t*4),.1),brow=-.5,mood=1,talk=lip(t,"L"),blink=False)
    # open book standing on the plank
    c.save();c.translate(540,1085)
    poly(c,[(0,20),(-226,-16),(-226,-196),(0,-160),(226,-196),(226,-16)]);both(c,"#e2403c",22)
    for m in(-1,1):c.new_path();c.move_to(0,4);c.curve_to(m*70,-44,m*150,-44,m*206,-30);c.line_to(m*206,-206);c.curve_to(m*150,-220,m*70,-216,0,-172);c.close_path();both(c,"#fffaf0",13)
    for m in(-1,1):circ(c,m*214,-90,40);both(c,SKN,18)
    c.restore()
    for i in range(5):q=(e*.45+i*.2)%1;X=540+ (i-2)*80+30*sin(t*2+i);(heart(c,X,840-q*420,20*sin(pi*q)+4,o=6) if i%2 else star_(c,X,840-q*420,26*sin(pi*q)+2,"#ffe14d"))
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
