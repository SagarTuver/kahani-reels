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
# ---- story 23: माँ छुपकर क्या लिखती है? (midnight, a quilt tent, a torch; a mother learns her letters so that she can write शाबाश in her daughter's copy)
SUBY={1:1560,2:1560,3:1560,4:1560,5:1570,6:1570,7:1580,8:1570}
INK="#22143a"
def u(t,sc):return (t-ST[sc])/(EN[sc]-ST[sc])
def blink(t,o=0):return (t+o)%2.3<.11
def ell(c,x,y,rx,ry,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(rx,ry);circ(c,0,0,1);c.restore()
def both(c,k,w=18):
    c.set_line_join(1);c.set_line_width(w);col(c,INK);c.stroke_preserve();col(c,k);c.fill()
def line_(c,pts,k,w,o=9):
    c.set_line_cap(1);c.set_line_join(1)
    for ww,q in((w+o*2,INK),(w,k)):
        c.new_path();c.move_to(*pts[0])
        for i in range(1,len(pts),3):c.curve_to(*pts[i],*pts[i+1],*pts[i+2])
        c.set_line_width(ww);col(c,q);c.stroke()
SKN="#b9794c";SKN2="#995c36";HAIR="#1f1530";TQ="#16c2b0";TQ2="#0b8f8a";PNK="#ff8fa8";PNK2="#e8688a";BLU="#3457e0";PAPER="#fff8e6"
def letter(c,s,x,y,sz,rot=0,flip=False,k="#3a3550",a=1,sq=1):
    """pencil handwriting; flip = mirrored, as beginners do"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(-1 if flip else 1,sq);text(c,s,0,0,sz,1000,a=a,stroke=0,fg=k);c.restore();c.new_path()
def star_(c,x,y,r,k):
    poly(c,[(x+(r if i%2==0 else r*.4)*sin(i*pi/4),y-(r if i%2==0 else r*.4)*cos(i*pi/4)) for i in range(8)]);col(c,k);c.fill()
def eyes2(c,x,y,s,gap,look=(0,0),brow=0,shut=False,happy=False):
    c.save();c.translate(x,y);c.scale(s,s);c.set_line_cap(1)
    for m in(-1,1):
        if shut or happy:
            c.set_line_width(10);col(c,INK);c.new_path();(c.arc_negative if not happy else c.arc)(m*gap,-4 if not happy else 14,26,pi*.9 if not happy else pi*1.12,pi*.1 if not happy else pi*1.88);c.stroke()
        else:ell(c,m*gap,0,32,39);both(c,"#ffffff",9);circ(c,m*gap+look[0]*13,look[1]*16,18);col(c,INK);c.fill();circ(c,m*gap+look[0]*13+6,look[1]*16-7,7);col(c,"#ffffff");c.fill()
        c.set_line_width(12);col(c,INK);c.move_to(m*(gap-24),-56+brow*14);c.line_to(m*(gap+26),-56-brow*13);c.stroke()
    c.restore();c.new_path()
def mouth(c,x,y,s,talk=0,mood=.5):
    c.save();c.translate(x,y);c.scale(s,s)
    if talk>.06:ell(c,0,4,26+6*(1-talk),10+28*talk);both(c,"#6b1a2c",9);ell(c,0,4+17*talk,16,10*talk);col(c,"#ff8b92");c.fill()
    else:c.set_line_cap(1);c.set_line_width(10);col(c,INK);c.move_to(-28,-mood*7);c.curve_to(-12,mood*22,12,mood*22,28,-mood*7);c.stroke()
    c.restore();c.new_path()
def pencil(c,x,y,s,L=430,rot=0,talk=0,mood=.5,arms=None,**f):
    """पेंसिल: origin = the point, the body goes up; L = body length (gets shorter with use)"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);w=78
    poly(c,[(0,0),(-w,-130),(w,-130)]);both(c,"#f3c98d",20);poly(c,[(0,0),(-26,-43),(26,-43)]);col(c,INK);c.fill()
    c.new_path();c.move_to(-w,-130)
    for i in range(3):X=-w+i*2*w/3;c.curve_to(X+12,-104,X+2*w/3-12,-104,X+2*w/3,-130)
    c.line_to(w,-130-L);c.line_to(-w,-130-L);c.close_path();both(c,TQ,20)
    col(c,"#5fe6d4");c.rectangle(-w+9,-122-L+8,30,L-22);c.fill();col(c,TQ2);c.rectangle(w-36,-122-L+8,27,L-22);c.fill()
    rr(c,-w-6,-130-L-34,2*w+12,54,12);both(c,"#ffd23f",18);c.new_path();c.move_to(-w+4,-164-L);c.curve_to(-w+4,-230-L,w-4,-230-L,w-4,-164-L);c.close_path();both(c,"#ff6b5e",18)
    fy=-130-L*.64;eyes2(c,0,fy,.98,39,**f);mouth(c,0,fy+76,.9,talk,mood)
    for m in(-1,1):ell(c,m*56,fy+60,13,10);col(c,"#ff8b92",.8);c.fill()
    if arms:
        for m,h in zip((-1,1),arms):
            if h:line_(c,[(m*w,fy+120),(m*(w+70),fy+150),(h[0]+m*10,h[1]+80),h],TQ2,15,8);circ(c,h[0],h[1],25);both(c,"#ffffff",14)
    c.restore();c.new_path()
def rubber(c,x,y,s,hh=1,rot=0,talk=0,mood=.5,arms=None,**f):
    """रबर: pink slanted block in a blue paper sleeve; origin = bottom centre; hh = how much is left (1 new .. .35 stub)"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);w=128;h=150+190*hh
    c.new_path();c.move_to(-w,-12);c.curve_to(-w,2,-w+10,4,-w+20,4);c.line_to(w-22,4);c.curve_to(w,4,w+2,-10,w,-26);c.line_to(w-4,-h+34);c.curve_to(w-10,-h-12,w-40,-h-16,w-70,-h-10);c.line_to(-w+40,-h+18);c.curve_to(-w+6,-h+26,-w+2,-h+50,-w,-h+70);c.close_path();both(c,PNK,22)
    c.save();c.clip() if False else None;c.restore()
    rr(c,-w-10,-96,2*w+20,104,14);both(c,BLU,20);col(c,"#ffffff");c.rectangle(-w,-74,2*w,13);c.fill();c.rectangle(-w,-30,2*w,13);c.fill()
    ell(c,-w+44,-h+56,20,10,-.5);col(c,"#ffffff",.7);c.fill()
    fy=-h*.5-62;eyes2(c,0,fy,1.05,52,**f);mouth(c,0,fy+66,1,talk,mood)
    for m in(-1,1):ell(c,m*92,fy+46,18,12);col(c,PNK2,.9);c.fill()
    if arms:
        for m,hd in zip((-1,1),arms):
            if hd:line_(c,[(m*w,-120),(m*(w+70),-90),(hd[0]+m*30,hd[1]+90),hd],PNK2,18,8);circ(c,hd[0],hd[1],28);both(c,"#ffffff",14)
    c.restore();c.new_path()
def crumbs(c,x,y,n,w,seed=3):
    r=random.Random(seed)
    for i in range(int(n)):ell(c,x+r.gauss(0,w),y+r.uniform(-12,16),r.uniform(7,15),6,r.uniform(-1,1));both(c,PNK,6)
def amma(c,x,y,s,t,tilt=0,talk=0,mood=.5,sari="#ffb627",tongue=0,body=1,tear=0,**f):
    """माँ from the front: centre parting, a low bun, small nose pin, marigold sari; origin = chin"""
    c.save();c.translate(x,y);c.scale(s,s)
    if body:
        c.new_path();c.move_to(-70,14);c.curve_to(-200,34,-236,120,-250,300);c.line_to(-262,1400);c.line_to(262,1400);c.line_to(250,300);c.curve_to(236,120,200,34,70,14);c.close_path();both(c,"#c2336b",22)
        c.new_path();c.move_to(-196,70);c.curve_to(-110,30,-40,60,10,130);c.curve_to(110,270,200,420,262,560);c.line_to(262,1400);c.line_to(-262,1400);c.line_to(-250,300);c.curve_to(-240,170,-226,110,-196,70);c.close_path();both(c,sari,20)
        c.new_path();c.move_to(-60,60);c.curve_to(10,110,130,300,258,520);c.set_line_width(20);col(c,"#e5484d");c.stroke()
        rr(c,-44,-36,88,92,26);both(c,SKN2)
    c.save();c.rotate(tilt)
    circ(c,152,-26,72);both(c,HAIR,18)
    for i in range(5):a=-.7+i*.5;circ(c,152+66*cos(a),-26+66*sin(a),14);both(c,"#ffffff",7)
    ell(c,0,-158,176,178);both(c,HAIR,20)
    for m in(-1,1):ell(c,m*156,-112,26,34);both(c,SKN2,16);circ(c,m*164,-74,13);both(c,"#ffd23f",9)
    ell(c,0,-124,152,142);col(c,SKN);c.fill()
    c.save();ell(c,0,-158,168,170);c.clip()
    for m in(-1,1):c.new_path();c.move_to(0,-274);c.curve_to(m*20,-206,m*110,-190,m*158,-110);c.line_to(m*190,-340);c.line_to(0,-340);c.close_path();col(c,HAIR);c.fill()
    c.restore();c.new_path();c.set_line_width(5);col(c,"#6b5a86");c.move_to(0,-328);c.line_to(0,-272);c.stroke()
    for m in(-1,1):ell(c,m*98,-66,26,17);col(c,"#ff6f61",.5);c.fill()
    eyes2(c,0,-124,1.12,58,**f);ell(c,0,-78,18,14);col(c,SKN2);c.fill();circ(c,15,-76,6);col(c,"#ffe98a");c.fill()
    mouth(c,0,-32,1.05,talk,mood)
    if tongue:ell(c,20,-16,15,18);both(c,"#ff7f8e",7)
    if tear:
        for m in(-1,1):q=(t*.6+(m>0)*.45)%1;ell(c,m*(72+10*q),-74+70*q,10,14);col(c,"#a8ebff",1-q*.6);c.fill()
    c.restore();c.restore();c.new_path()
def munni(c,x,y,s,t,tilt=0,talk=0,mood=.8,body=1,asleep=0,night=0,**f):
    """मुन्नी: short bob, yellow hairband, round red glasses (off when asleep), school pinafore; origin = chin"""
    S1="#c98a5a";S2="#a86a40";c.save();c.translate(x,y);c.scale(s,s)
    if body:
        c.new_path();c.move_to(-64,12);c.curve_to(-160,26,-186,100,-196,230);c.line_to(-204,1200);c.line_to(204,1200);c.line_to(196,230);c.curve_to(186,100,160,26,64,12);c.close_path();both(c,"#ffffff",20)
        rr(c,-124,130,248,1100,26);both(c,"#2f6fd6",18)
        for m in(-1,1):line_(c,[(m*96,150),(m*100,110),(m*100,70),(m*92,40)],"#2f6fd6",34,8)
        poly(c,[(-60,14),(0,84),(60,14),(0,30)]);both(c,"#ffffff",13);rr(c,-38,-34,76,70,22);both(c,S2,16)
    c.save();c.rotate(tilt)
    c.new_path();c.move_to(-190,-20);c.curve_to(-240,-340,-90,-352,0,-350);c.curve_to(90,-352,240,-340,190,-20);c.curve_to(150,20,110,-10,100,-60);c.line_to(-100,-60);c.curve_to(-110,-10,-150,20,-190,-20);c.close_path();both(c,"#3a1f2c",20)
    ell(c,0,-130,150,138);col(c,S1);c.fill()
    c.save();c.new_path();c.move_to(-156,-130);c.curve_to(-150,-196,-60,-200,-10,-196);c.curve_to(60,-200,150,-196,156,-130);c.line_to(176,-300);c.line_to(-176,-300);c.close_path();col(c,"#3a1f2c");c.fill();c.restore()
    c.new_path();c.move_to(-180,-214);c.curve_to(-120,-338,120,-338,180,-214);c.set_line_width(44);col(c,INK);c.stroke_preserve();c.set_line_width(26);col(c,"#ffd23f");c.stroke()
    for m in(-1,1):ell(c,m*100,-66,26,17);col(c,"#ff6f61",.55);c.fill()
    eyes2(c,0,-124,1.06,62,shut=asleep,**f)
    if not asleep:
        for m in(-1,1):circ(c,m*66,-124,62);c.set_line_width(24);col(c,INK);c.stroke_preserve();c.set_line_width(12);col(c,"#ff4b4b");c.stroke()
        c.set_line_width(12);col(c,"#ff4b4b");c.move_to(-10,-126);c.line_to(10,-126);c.stroke()
    ell(c,0,-80,15,12);col(c,S2);c.fill();mouth(c,0,-36,1.0,talk,mood);c.restore();c.restore();c.new_path()
def abba(c,x,y,s,t,tilt=0,talk=0,mood=.2,**f):
    """पापा: side-parted hair, full moustache, striped night shirt; origin = chin"""
    S1="#a96a40";S2="#8a5030";c.save();c.translate(x,y);c.scale(s,s)
    c.new_path();c.move_to(-76,14);c.curve_to(-210,34,-256,120,-270,300);c.line_to(-280,1400);c.line_to(280,1400);c.line_to(270,300);c.curve_to(256,120,210,34,76,14);c.close_path();both(c,"#e9f3ff",22)
    col(c,"#5b8fe8")
    for i in(-3,-2,-1,1,2,3):c.rectangle(i*62-8,110+abs(i)*14,16,1300);c.fill()
    poly(c,[(-84,8),(0,120),(84,8)]);both(c,S2,14);rr(c,-52,-36,104,84,26);both(c,S2)
    c.save();c.rotate(tilt)
    for m in(-1,1):ell(c,m*164,-122,30,40);both(c,S2,17)
    c.new_path();c.move_to(-164,-150);c.curve_to(-180,-60,-120,26,0,26);c.curve_to(120,26,180,-60,164,-150);c.curve_to(160,-320,-160,-320,-164,-150);both(c,S1,20)
    c.new_path();c.move_to(-170,-150);c.curve_to(-206,-380,-40,-352,-10,-338);c.curve_to(120,-380,206,-300,172,-150);c.curve_to(150,-226,110,-232,60,-226);c.curve_to(0,-214,-60,-230,-90,-250);c.curve_to(-110,-220,-150,-210,-170,-150);c.close_path();both(c,HAIR,18)
    eyes2(c,0,-124,1.1,62,**f);ell(c,0,-78,26,19);col(c,S2);c.fill()
    c.new_path();c.move_to(0,-58);c.curve_to(40,-74,110,-50,128,-14);c.curve_to(80,-26,40,-16,0,-32);c.curve_to(-40,-16,-80,-26,-128,-14);c.curve_to(-110,-50,-40,-74,0,-58);c.close_path();col(c,HAIR);c.fill();mouth(c,0,0,.8,talk,mood)
    c.restore();c.restore();c.new_path()
PATCH=["#e5484d","#7a3fd0","#ff8a3c","#2a9d8f","#d6337c","#3457e0","#f2b134"]
def tent(c,t,top=470):
    """the quilt pulled over the head like a tent, patchwork outside, warm torch light inside"""
    if "room" not in BG:
        s=C.ImageSurface(C.FORMAT_RGB24,W,H);q=C.Context(s);grad(q,0,0,0,H,[(0,"#0d1140"),(1,"#2c2672")]);q.paint();r=random.Random(8)
        rr(q,800,90,240,330,18);both(q,"#3d4bb0",18);col(q,"#fff3c4");circ(q,930,210,54);q.fill();col(q,"#3d4bb0");circ(q,954,194,48);q.fill()
        for i in range(8):star_(q,820+r.random()*200,110+r.random()*290,10,"#ffffff")
        q.set_line_width(12);col(q,INK);q.move_to(920,95);q.line_to(920,415);q.stroke();BG["room"]=s
    paint(c,BG["room"])
    def dome(o):
        c.new_path();c.move_to(-120-o,2000);c.curve_to(-60-o,1100,90-o,top+40-o,420,top-o);c.curve_to(560,top-30-o,640,top-20-o,720,top+10-o);c.curve_to(1010+o,top+120-o,1130+o,1150,1200+o,2000);c.close_path()
    dome(0);both(c,"#7a3fd0",26);c.save();dome(-6);c.clip()
    r=random.Random(5)
    for j in range(14):
        for i in range(10):
            x,y=-60+i*125,top-60+j*125;k=r.choice(PATCH);rr(c,x,y,125,125,6);col(c,k);c.fill();z=r.randrange(3);col(c,"#ffffff",.5)
            if z==0:
                for a in range(4):circ(c,x+38+50*(a%2),y+38+50*(a//2),11);c.fill()
            elif z==1:star_(c,x+62,y+62,38,"#ffe9b0")
            else:c.set_line_width(9);c.move_to(x+14,y+110);c.line_to(x+110,y+14);c.stroke()
            c.set_line_width(5);col(c,INK,.5);c.set_dash([14,12]);rr(c,x,y,125,125,6);c.stroke();c.set_dash([])
    col(c,"#1a1050",.38);c.paint();c.restore();c.new_path()
    c.new_path();c.move_to(60,2000);c.curve_to(80,1300,190,top+190,500,top+120);c.curve_to(620,top+95,700,top+130,780,top+210);c.curve_to(960,top+420,1010,1400,1030,2000);c.close_path();both(c,"#7c3a50",26)
    c.save();c.new_path();c.move_to(60,2000);c.curve_to(80,1300,190,top+190,500,top+120);c.curve_to(620,top+95,700,top+130,780,top+210);c.curve_to(960,top+420,1010,1400,1030,2000);c.close_path();c.clip();glow(c,540,1300,900,"#ffc65c",.95);glow(c,540,1250,520,"#fff2b0",.8);c.restore();c.new_path()
def torch(c,x,y,s,rot):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    poly(c,[(80,-50),(900,-330),(900,330),(80,50)]);g=C.LinearGradient(80,0,900,0);g.add_color_stop_rgba(0,1,.96,.7,.6);g.add_color_stop_rgba(1,1,.96,.7,0);c.set_source(g);c.fill()
    rr(c,-220,-36,230,72,20);both(c,"#e5484d",18);poly(c,[(0,-38),(84,-66),(84,66),(0,38)]);both(c,"#c9cfe0",18);ell(c,86,0,18,62);both(c,"#fffbe0",13);rr(c,-130,-46,50,20,8);both(c,"#ffd23f",10);c.restore();c.new_path()
def copyb(c,x,y,w,h,rot=0,lines=True):
    """an open page of the school copy, origin = centre"""
    c.save();c.translate(x,y);c.rotate(rot);rr(c,-w/2-16,-h/2-10,w+32,h+30,18);both(c,"#c2336b",20);rr(c,-w/2,-h/2,w,h,10);both(c,PAPER,10)
    if lines:
        c.set_line_width(4);col(c,"#8fb8ea",.9);n=int(h//74)
        for i in range(1,n):c.move_to(-w/2+8,-h/2+i*74);c.line_to(w/2-8,-h/2+i*74)
        c.stroke();col(c,"#ff8b92");c.rectangle(-w/2+64,-h/2+6,5,h-12);c.fill()
    c.restore();c.new_path()
def fist(c,x,y,s,rot,k=SKN,k2=SKN2,sleeve="#c2336b",to=(400,700),bang=True):
    """a writing hand over the pencil, with its sleeve going to `to`"""
    ex,ey=to[0]+70,lerp(y,to[1],.1)+120   # elbow
    line_(c,[(ex,ey),(ex-40,ey+10),(x+120*s,y+90*s),(x+30*s,y+20*s)],k,80*s,10)
    line_(c,[to,(to[0]+60,to[1]+40),(ex+40,ey-90),(ex,ey),(ex-20,ey+14),(ex-40,ey+8),(ex-60,ey)],sleeve,118*s,11)
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-76,-62,160,132,58);both(c,k,20)
    for i in range(4):rr(c,-98,-62+i*33,96,34,17);both(c,k,12)
    rr(c,-60,-84,110,42,21);both(c,k,14);c.restore();c.new_path()
def zzz(c,x,y,t):
    for i in range(3):
        q=(t*.5+i/3)%1;c.save();c.translate(x+90*q+14*sin(q*8),y-190*q);c.scale(.5+.7*q,.5+.7*q);c.set_line_width(15);c.set_line_join(1);c.set_line_cap(1);col(c,"#bcd0ff",sin(pi*q));c.move_to(-24,-26);c.line_to(24,-26);c.line_to(-24,26);c.line_to(24,26);c.stroke();c.restore()
def s1(c,t):
    """midnight: माँ under the quilt with a torch, writing; the pencil in her fist looks at us"""
    p=u(t,1);tent(c,t,545);zoom(c,1+.05*ease(p),540,1100)
    amma(c,530,1060,1.12,t,tilt=.05*sin(t*2.4)-.03,look=(.25,.9) if not 1.25<t<1.75 else (-.95,-.1),brow=-.25,mood=.35,tongue=1)
    copyb(c,480,1420,760,330,-.02);torch(c,175,1235,.72,.42)
    w=sin(t*15);X,Y=590+26*w,1420+9*sin(t*30);letter(c,"श",360,1400,150,.1,True,a=.9)
    pencil(c,X,Y,.94,L=430,rot=.40+.03*w,talk=max(lip(t,"P"),.7 if t<.12 else 0),mood=.1,look=(-.5,.1),brow=-.7)
    fist(c,X+64,Y-132,.82,.4,to=(752,1215))
    c.identity_matrix();text(c,"क्या लिखती है?",540,452,140,1060,fg="#ffffff",st="#4a0f5c",stroke=22);text(c,"माँ छुपकर",470,255,160,1060,fg="#ffe14d",st="#4a0f5c",stroke=22)
def s2(c,t):
    """the eraser warns us: मुन्नी sleeps right beside"""
    p=u(t,2);e=t-ST[2];grad(c,0,0,0,H,[(0,"#151a5c"),(1,"#4a3aa0")]);c.paint();glow(c,120,1300,900,"#ffc65c",.55)
    rr(c,120,470,1100,620,150);both(c,"#9fc0ff",26);c.set_line_width(8);col(c,"#6f92e0")
    for i in range(5):c.move_to(250+i*190,520);c.curve_to(230+i*190,600,270+i*190,660,250+i*190,740);c.stroke()
    c.save();c.translate(720,800+6*sin(t*2.5));c.rotate(.12);munni(c,0,120,1.34,t,asleep=1,body=0,mood=.5);c.restore()
    c.new_path();c.move_to(330,1160);c.curve_to(500,900,980,880,1200,960);c.line_to(1200,2000);c.line_to(200,2000);c.close_path();both(c,"#d6337c",26)
    for i in range(12):star_(c,420+(i%4)*210+(i//4)*40,1150+(i//4)*190,40,"#ffc2dc")
    zzz(c,930,520,t);k=ease(e/.22)
    rubber(c,290,lerp(1900,1440,k)-18*sin(pi*clamp((e-.18)/.3)),1.42,1,rot=-.05+.02*sin(t*8),talk=lip(t,"R"),look=(.0,0) if e<.9 else (.9,-.5),brow=.35,mood=.1,arms=(None,(40,-95+5*sin(t*16))))
def page(c,t,z=1):
    """from above: the page fills the picture, warm torch circle"""
    col(c,"#3a1d4e");c.paint();copyb(c,520,960,960,1700,-.05);glow(c,500,900,980,"#ffd36b",.35)
def dark(c,x=500,y=900):
    g=C.RadialGradient(x,y,420,x,y,1150);g.add_color_stop_rgba(0,*rgb("#1a0f45",0));g.add_color_stop_rgba(1,*rgb("#1a0f45",.88));c.set_source(g);c.paint()
def s3(c,t):
    """from above: the letter comes out mirrored, the pencil is ashamed"""
    p=u(t,3);e=t-ST[3];zoom(c,1+.05*ease(p),500,900);page(c,t);k=ease(e/.35)
    c.save();c.rectangle(0,0,lerp(120,760,k),H);c.clip();letter(c,"श",380,800,640,.12,True);c.restore();c.new_path()
    dark(c);X=lerp(250,690,k);pencil(c,X,1120-30*sin(k*9),1.35,L=420,rot=.30+(.05*sin(t*26) if k>=1 else .1*sin(t*30)),talk=lip(t,"P"),look=(-.9,.5),brow=-.95,mood=-.7)
    if k>=1:
        for i in range(3):q=(t*1.2+i/3)%1;X2=900+60*q;ell(c,X2,470-120*q+i*40,12,18,.5);col(c,"#9fe3ff",1-q*.5);c.fill()
def s4(c,t):
    """the eraser slides over it like a skater, the letter disappears, crumbs fly"""
    p=u(t,4);e=t-ST[4];page(c,t);q=clamp(e/1.25);n=4
    x=540+215*sin(q*n*pi+1.57)*(1 if q<1 else 1);y=lerp(560,1130,q)
    c.save();c.rectangle(0,y+10,W,H);c.clip();letter(c,"श",380,800,640,.12,True);c.restore();c.new_path();letter(c,"श",380,800,640,.12,True,a=.10)
    crumbs(c,500,1230,4+26*q,210);dark(c)
    for i in range(3):
        if q<1:c.set_line_width(12);col(c,"#ffffff",.6);c.set_line_cap(1);dx=-cos(q*n*pi+1.57);s=1 if dx>0 else -1;c.move_to(x+s*210,y-220+i*80);c.line_to(x+s*300,y-220+i*80);c.stroke()
    rubber(c,x if q<1 else lerp(x,540,ease((e-1.25)/.2)),y+150,1.35,lerp(1,.86,q),rot=.16*cos(q*n*pi+1.57) if q<1 else 0,talk=lip(t,"R"),look=(.2,0),brow=.1,mood=1,happy=e>1.3,arms=((-215,-250+20*sin(t*12)),(215,-250-20*sin(t*12))))
def s5(c,t):
    """nights fly past behind the window; letters get straight, pencil and eraser get short"""
    p=u(t,5);e=t-ST[5];D=EN[5]-ST[5];q=clamp(e/(D*.62))
    grad(c,0,0,0,H,[(0,"#2a2f8a"),(1,"#6a3fa8")]);c.paint();rr(c,70,170,940,560,30);both(c,"#8a5cc4",24);c.save();rr(c,104,204,872,492,16);c.clip();grad(c,0,200,0,700,[(0,"#0b1040"),(1,"#3b4bb8")]);c.paint();r=random.Random(3)
    for i in range(46):col(c,"#ffffff",.5+.5*sin(t*5+i));circ(c,104+r.random()*872,204+r.random()*492,r.uniform(2,6));c.fill()
    m=(q*5)%1 if q<1 else .5;mx,my=lerp(60,1020,m),620-330*sin(pi*m);glow(c,mx,my,190,"#fff3c4",.7);circ(c,mx,my,66);col(c,"#fff3c4");c.fill()
    nn=min(4,int(q*5)) if q<1 else 4;col(c,"#0b1040");circ(c,mx+[70,46,24,8,200][nn],my-10,60);(c.fill() if nn<4 else c.new_path())
    c.restore();c.new_path();c.set_line_width(20);col(c,"#8a5cc4");c.move_to(540,200);c.line_to(540,700);c.stroke()
    copyb(c,540,960,820,760,.0)
    R_=[(340,760,.30,True,210,.8),(590,770,-.28,False,230,1.15),(835,760,.16,False,190,.85),(350,990,-.10,False,200,1),(595,990,.05,False,200,1),(835,985,0,False,205,1)]
    for i,(X,Y,a,fl,sz,sq) in enumerate(R_):
        k=ease((q*6.2-i)/.5)
        if k>0:c.save();c.translate(X,Y);c.scale(.6+.4*k,.6+.4*k);letter(c,"श",0,0,sz,a,fl,sq=sq,a=.55 if i<3 else 1);c.restore()
    if q>=1:
        k=ease((e-D*.62)/.2)
        for i in range(3):star_(c,470+i*245,900-20*abs(sin(t*6+i)),30*k,"#ffb627")
    col(c,INK);c.rectangle(0,1326,W,12);c.fill();grad(c,0,1338,0,H,[(0,"#a8623e"),(1,"#6a3434")]);c.rectangle(0,1338,W,H);c.fill();crumbs(c,760,1400,10+40*q,120)
    hop=18*abs(sin(t*10))*(q<1)
    L_=lerp(430,250,q);pencil(c,lerp(275,165,q),1440,1.02,L=L_,rot=-.06+.03*sin(t*6),talk=lip(t,"P"),look=(.9,.1),brow=-.9 if e<1.7 else -.3,mood=-.2 if e<1.7 else 1,arms=None)
    rubber(c,790,1440-hop,1.08*lerp(1,.80,q),lerp(.86,.12,q),talk=lip(t,"R"),look=(-.8,-.2) if e<1.7 else (-.5,-.9),brow=-.2,mood=1,arms=(None,None) if e<1.7 else ((-250,-300+14*sin(t*12)),None))
def kitchen():
    if "kt" in BG:return BG["kt"]
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);grad(c,0,0,0,H,[(0,"#fff0b0"),(1,"#ffc978")]);c.paint();col(c,"#ffffff",.45)
    for j in range(13):
        for i in range(8):X,Y=i*150+(j%2)*75,j*150+40;[(ell(c,X+24*cos(a*pi/2),Y+24*sin(a*pi/2),20,10,a*pi/2),c.fill()) for a in range(4)]
    rr(c,690,300,330,1900,20);both(c,"#2a9d8f",26);rr(c,732,342,246,1900,10);both(c,"#175f63",16)
    rr(c,60,330,420,40,10);both(c,"#a8623e",18)
    for X,k,h in((120,"#e5484d",110),(240,"#3457e0",140),(370,"#c9cfe0",95)):rr(c,X-45,326-h,90,h,16);both(c,k,16);rr(c,X-50,310-h,100,30,10);both(c,"#ffffff",13)
    BG["kt"]=s;return s
def s6(c,t):
    """morning: मुन्नी opens her copy: शाबाश, in pencil; माँ peeps round the door"""
    p=u(t,6);e=t-ST[6];paint(c,kitchen());zoom(c,1+.06*ease(p),500,1000)
    c.save();c.rectangle(735,350,240,1700);c.clip();amma(c,892+30*(1-ease(e/.5)),800,.86,t,tilt=-.12,look=(-1,.3),brow=-.7,mood=.7,blink=False) if False else amma(c,892+40*(1-ease(e/.5)),800,.86,t,tilt=-.12,look=(-1,.3),brow=-.7,mood=.7);c.restore();c.new_path()
    for i in range(4):rr(c,962-4,790+i*30,66,28,14);both(c,SKN,11)
    b=-14*abs(sin(t*9));munni(c,410,860+b,1.38,t,tilt=.04*sin(t*5),talk=lip(t,"M"),look=(0,.9) if e<.55 else (.95,-.2),brow=-.6,mood=1)
    c.save();c.translate(470,1230+b);c.rotate(-.03);copyb(c,0,0,840,520)
    letter(c,"7 × 8 = 56",-60,-170,104,k="#3457e0") if False else None
    c.set_line_width(20);c.set_line_cap(1);c.set_line_join(1);col(c,"#e5303f");c.move_to(240,-205);c.line_to(270,-172);c.line_to(335,-240);c.stroke()
    letter(c,"शाबाश, मुन्नी!",18,-48,136,-.02);letter(c,"माँ",250,138,140,.05)
    c.set_line_width(9);col(c,"#3a3550");c.move_to(95,140);c.line_to(165,137);c.stroke();star_(c,-280,-190,42,"#ffb627");star_(c,-190,-205,26,"#ffb627")
    c.restore()
    for m,X in((-1,60),(1,876)):
        for i in range(4):rr(c,X-36,1170+b+i*36,80,36,18);both(c,"#c98a5a",13)
def s7(c,t):
    """they hug; the little eraser stands on the copy in front of them"""
    p=u(t,7);e=t-ST[7];paint(c,kitchen(),0,0,1.5,300,800);glow(c,540,760,900,"#fff6d0",.85);zoom(c,1+.07*ease(p),540,1100)
    sw=.02*sin(t*2.4);amma(c,380,830,1.32,t,tilt=.13+sw,happy=True,brow=-.5,mood=1,tear=1)
    munni(c,725,930,1.12,t,tilt=-.14+sw,happy=True,brow=-.5,mood=1)
    line_(c,[(190,980),(150,1240),(560,1260),(850,1120)],"#c2336b",96,12);circ(c,866,1112,54);both(c,SKN,20)
    for i in range(3):rr(c,880,1076+i*30,64,30,15);both(c,SKN,11)
    c.new_path();c.move_to(-40,1390);c.line_to(1120,1340);c.line_to(1120,2000);c.line_to(-40,2000);c.close_path();both(c,PAPER,24);c.set_line_width(5);col(c,"#8fb8ea")
    for i in range(7):c.move_to(0,1460+i*74);c.line_to(W,1412+i*74);c.stroke()
    k=ease(e/.25);glow(c,540,1330,330,"#fff3b0",.9);rubber(c,540,1470-26*sin(pi*clamp(e/.4)),1.12*(.8+.2*k),.12,talk=lip(t,"R"),look=(0,0),brow=-.3,mood=1,arms=((-205,-130+12*sin(t*5)),(205,-130-12*sin(t*5))))
    for i in range(6):
        q=(e*.4+i/6)%1;X=150+i*160+30*sin(t*2+i);star_(c,X,1000-q*760,30*sin(pi*q),"#ffffff")
def s8(c,t):
    """night again: now पापा sits under the quilt, माँ holds the torch and teaches; the eraser counts what is left of him"""
    p=u(t,8);e=t-ST[8];D=EN[8]-ST[8];tent(c,t,330);zoom(c,1+.05*ease(p),540,1100)
    amma(c,265,960,.86,t,tilt=.12,look=(.8,.6),brow=-.3,mood=1,happy=e>1.6);abba(c,665,960,1.12,t,tilt=.05*sin(t*2.6),look=(-.3,.95) if e<1.5 else (-.8,.9),brow=-.5,mood=.15)
    copyb(c,560,1420,800,330,.02);torch(c,120,1240,.66,.36);letter(c,"प",480,1385,170,-.25,True)
    w=sin(t*15);X,Y=690+22*w,1425+8*sin(t*30);pencil(c,X,Y,.90,L=230,rot=.34+.03*w,talk=lip(t,"P"),look=(-.8,0),brow=-.7,mood=.7)
    k=ease((e-1.35)/.2);rubber(c,215,1490-34*abs(sin(t*9))*k,.92,.10,rot=.05*sin(t*18)*k,talk=lip(t,"R"),look=(0,-.1),brow=-.9,mood=-.2,arms=((-200,-240+24*sin(t*16)),(200,-240-24*sin(t*16))) if k>.5 else None)
    fist(c,X+56,Y-118,.74,.34,"#a96a40","#8a5030","#e9f3ff",to=(905,1120))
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
