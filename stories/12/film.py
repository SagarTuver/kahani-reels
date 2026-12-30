import json,sys,subprocess,os
from lib import *
J=json.load(open("tl.json"));G=J["segs"];T=J["T"];FPS=30
first={}
for g in G:first.setdefault(g["sc"],g["t"])
ST={k:(0 if k==1 else first[k]-.18) for k in first};EN={k:ST.get(k+1,T) for k in ST}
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
            w=[x.strip("।,") for x in g["text"].split()];L=[len(x)+1.5 for x in w];q=(t-g["t"])/g["d"]*sum(L);a=0;act=-1
            for i,l in enumerate(L):
                if a<=q<a+l:act=i
                a+=l
            text(c,w,540,y,78,900,active=act,scale=lerp(.9,1,ease((t-g["t"]+.08)/.16)))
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
# ---- story 12: खा लो मुझे! (last laddoo, green chilli, old fridge bulb; father, son and mother without lines)
INK="#22161c";SKIN="#c08457"
PAPA=dict(BOY,shirt="#3f7f6b",sh2="#2f6353",pants="#4d5566",stripe="#58a089",skin="#b97c54",sk2="#a56b46",mus=True,hair="#231a1c")
SON=dict(BOY,shirt="#3f7fff",sh2="#2b5fd0",pants="#3a4a63",stripe="#ffd23f",hair="#2a1a1f")
MAA=dict(BOY,shirt="#8b2fa8",sh2="#6c2184",pants="#6c2184",border="#ffd23f",pallu="#b455cf",skin="#bd8259",sk2="#a86e48",hair="#2a1d20",shoe="#5b3427",lady=True)
def u(t,sc):return (t-ST[sc])/(EN[sc]-ST[sc])
def blink(t,o=0):return (t+o)%2.3<.11
def ell(c,x,y,rx,ry):
    c.save();c.translate(x,y);c.scale(rx,ry);circ(c,0,0,1);c.restore()
def noodle(c,x,y,bx,by,ex,ey,k,w=20,glove="#ffffff"):
    c.set_line_cap(1)
    for o,q in((10,INK),(0,k)):c.set_line_width(w+o);col(c,q);c.move_to(x,y);c.curve_to(bx,by,bx,by,ex,ey);c.stroke()
    col(c,INK);circ(c,ex,ey,31);c.fill();col(c,glove);circ(c,ex,ey,25);c.fill()
def shadow(c,x,y,w):ell(c,x,y,w,w*.13);col(c,"#0a2030",.35);c.fill()
def lines(c,x,y,r0,t,k="#ffffff",a=.35,n=18):
    col(c,k,a);r=random.Random(int(t*12))
    for i in range(n):
        q=2*pi*i/n+r.uniform(-.06,.06);d=.035;R0=r0+r.uniform(0,90);poly(c,[(x+R0*cos(q),y+R0*sin(q)),(x+1500*cos(q-d),y+1500*sin(q-d)),(x+1500*cos(q+d),y+1500*sin(q+d))]);c.fill()
def heart(c,x,y,s,k="#ff3f6c",o=10):
    for w,q in((o,INK),(0,k)):
        c.new_path();c.move_to(x,y+s*.9);c.curve_to(x-s*1.5,y-s*.1,x-s*.8,y-s*1.1,x,y-s*.35);c.curve_to(x+s*.8,y-s*1.1,x+s*1.5,y-s*.1,x,y+s*.9);c.close_path();col(c,q)
        if w:c.set_line_width(w*2);c.set_line_join(1);c.stroke()
        else:c.fill()
def star(c,x,y,r,k="#fff3a8"):
    c.new_path();col(c,k);poly(c,[(x,y-r),(x+r*.24,y-r*.24),(x+r,y),(x+r*.24,y+r*.24),(x,y+r),(x-r*.24,y+r*.24),(x-r,y),(x-r*.24,y-r*.24)]);c.fill()
def ball(seed=0):
    """boondi texture of the laddoo, radius 200 units drawn at 1.8x"""
    k="ball%d"%seed
    if k in BG:return BG[k]
    s=C.ImageSurface(C.FORMAT_ARGB32,800,800);c=C.Context(s);c.translate(400,400);c.scale(1.8,1.8);r=random.Random(seed)
    col(c,INK);circ(c,0,0,212);c.fill()
    for i in range(46):q=i*2*pi/46;circ(c,205*cos(q),205*sin(q),13+3*r.random());c.fill()
    col(c,"#e07a10");circ(c,0,0,200);c.fill()
    P=[]
    for i in range(520):
        q=r.uniform(0,2*pi);d=196*math.sqrt(r.random());P.append((d*cos(q),d*sin(q)))
    for x,y in P:
        l=clamp(.55-(x*.45+y*.75)/300+r.uniform(-.12,.12));k_=["#c9620c","#ee8a16","#ff9f22","#ffb63d","#ffcc5c"][int(l*4.99)]
        col(c,"#a84c08",.55);circ(c,x+1.5,y+2.5,14);c.fill();col(c,k_);circ(c,x,y,12.5);c.fill();col(c,"#fff0b8",.55*l);circ(c,x-4,y-4,3.4);c.fill()
    for x,y,a in((-120,-120,.5),(-40,-165,-.3),(70,-150,.8),(135,-95,-.7),(-160,30,1.2),(150,60,.4),(-90,140,-.5),(60,158,.2)):
        c.save();c.translate(x,y);c.rotate(a);ell(c,0,0,21,8);col(c,"#3d6b1c");c.fill();ell(c,0,-1,17,5.5);col(c,"#a9d64c");c.fill();c.restore()
    BG[k]=s;return s
def laddu(c,x,y,s,t,hands=None,rot=0,squash=0,feet=True,seed=0,fs=1.55,fy=-215,**f):
    """round laddoo, origin = bottom, 400 wide"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*(1+squash*.5),s*(1-squash))
    if feet:
        for m in(-1,1):ell(c,m*82,-8,54,25);col(c,INK);c.fill();ell(c,m*82,-11,44,17);col(c,"#c9620c");c.fill()
    b=ball(seed);c.save();c.translate(0,-215);c.scale(1/1.8,1/1.8);c.set_source_surface(b,-400,-400);c.get_source().set_filter(C.FILTER_BILINEAR);c.paint();c.restore()
    for m in(-1,1):ell(c,m*140,fy+62,32,20);col(c,"#ff4f5e",.5);c.fill()
    face(c,0,fy,fs,gap=50,**f)
    if hands:
        for (sx,sy),(hx,hy) in zip(((-190,-175),(190,-175)),hands):noodle(c,sx,sy,(sx+hx)/2+(35 if sx>0 else -35),(sy+hy)/2+40,hx,hy,"#e07a10",22,"#fff3d0")
    c.restore()
def chilli(c,x,y,s,t,hands=None,rot=0,squash=0,**f):
    """green chilli standing on two boots, origin = feet, about 230 wide, 640 high"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*(1+squash*.5),s*(1-squash));c.set_line_cap(1);c.set_line_join(1)
    for m in(-1,1):c.set_line_width(28);col(c,INK);c.move_to(m*34,-120);c.line_to(m*46,-18);c.stroke();ell(c,m*62,-14,48,24);c.fill();ell(c,m*62,-18,38,15);col(c,"#e8343f");c.fill()
    def body():
        c.new_path();c.move_to(-118,-500);c.curve_to(-140,-330,-120,-170,-30,-85);c.curve_to(20,-45,90,-40,140,-78);c.curve_to(95,-90,85,-120,92,-170);c.curve_to(118,-280,136,-400,118,-500);c.curve_to(80,-560,-80,-560,-118,-500);c.close_path()
    body();c.set_line_width(24);col(c,INK);c.stroke();body();grad(c,-130,0,130,0,[(0,"#8fe04a"),(.5,"#3fb234"),(1,"#187a2c")]);c.fill()
    c.set_line_width(16);col(c,"#e4ffb8",.75);c.move_to(-92,-440);c.curve_to(-100,-330,-88,-240,-60,-180);c.stroke()
    for w,k in((52,INK),(30,"#2c7a2a")):c.set_line_width(w);col(c,k);c.move_to(0,-545);c.curve_to(0,-610,30,-640,74,-660);c.stroke()
    for w,k in((20,INK),(0,"#2c7a2a")):
        c.new_path();c.move_to(-122,-488);c.curve_to(-100,-580,100,-580,122,-488);c.line_to(76,-516);c.line_to(40,-484);c.line_to(0,-516);c.line_to(-40,-484);c.line_to(-76,-516);c.close_path();col(c,k)
        if w:c.set_line_width(w);c.stroke()
        else:c.fill()
    if hands:
        for (sx,sy),(hx,hy) in zip(((-112,-270),(108,-270)),hands):noodle(c,sx,sy,(sx+hx)/2+(35 if sx>0 else -35),(sy+hy)/2+40,hx,hy,"#3fb234",22,"#ffffff")
    face(c,0,-385,1.12,gap=47,**f)
    # eyelashes
    if not f.get("blink"):
        c.set_line_width(8);col(c,INK)
        for m in(-1,1):
            for q in(0,16):c.move_to(m*(88+q*.2),-404+q);c.line_to(m*(112+q*.2),-416+q*1.5);c.stroke()
    c.restore()
def bulb(c,x,y,s,t,on=1,rot=0,**f):
    """fridge bulb hanging from the ceiling, origin = top of the socket"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);glow(c,0,300,560,"#fff2a0",.75*on)
    col(c,INK);rr(c,-92,-200,184,330,24);c.fill();col(c,"#f2f6f4");rr(c,-80,-200,160,318,16);c.fill()
    for i in range(3):col(c,INK);rr(c,-76,112+i*24,152,26,12);c.fill();col(c,"#c5d0da");rr(c,-66,117+i*24,132,15,7);c.fill()
    def g():
        c.new_path();c.move_to(-66,182);c.curve_to(-70,230,-160,250,-160,350);c.curve_to(-160,560,160,560,160,350);c.curve_to(160,250,70,230,66,182);c.close_path()
    g();c.set_line_join(1);c.set_line_width(24);col(c,INK);c.stroke();g();grad(c,0,180,0,510,[(0,"#fff6c0"),(.6,"#ffe26a"),(1,"#ffb92e")]);c.fill()
    c.set_line_width(16);c.set_line_cap(1);col(c,"#ffffff",.9);c.new_sub_path();c.arc(0,360,128,pi*.92,pi*1.18);c.stroke()
    face(c,0,335,1.3,gap=50,**f);c.restore()
def arm(c,x,y,rot,s=1,grip=0,sleeve="#3f7f6b",bangles=False,skin=SKIN):
    """hand reaching along +y; origin = fingertips"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.set_line_cap(1);c.set_line_join(1)
    def shape(o,k):
        col(c,k);c.set_line_width(112+o);c.move_to(0,-330);c.line_to(0,-1500);c.stroke();c.set_line_width(146+o);c.move_to(0,-235);c.line_to(0,-265);c.stroke()
        for i,(dx,l) in enumerate(((-58,-40),(-20,0),(19,-8),(56,-44))):c.set_line_width(36+o);c.move_to(dx,-200);c.curve_to(dx,-120,dx*(1-grip*.3),-80,dx*(1-grip*.5),l-18);c.stroke()
        c.set_line_width(40+o);c.move_to(62,-255);c.curve_to(125,-220,130,-170,112-40*grip,-125);c.stroke()
    shape(18,INK);shape(0,skin)
    if bangles:
        for i,k in enumerate(("#e8343f","#ffd23f","#2fb56b","#ffd23f","#e8343f")):col(c,INK);rr(c,-76,-462-i*30,152,28,14);c.fill();col(c,k);rr(c,-70,-458-i*30,140,20,10);c.fill()
    top=-1040 if bangles else -700
    col(c,INK);rr(c,-104,-1900,208,1900+top+380,30);c.fill();col(c,sleeve);rr(c,-94,-1900,188,1890+top+380,24);c.fill();c.restore()
def plate(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s);ell(c,0,0,345,64);col(c,INK);c.fill();ell(c,0,-6,332,53);grad(c,-332,0,332,0,[(0,"#8f9fb0"),(.3,"#ffffff"),(.6,"#b5c2cf"),(1,"#7d8c9c")]);c.fill();ell(c,0,-9,270,36);grad(c,-270,0,270,0,[(0,"#dfe7ee"),(.5,"#9fadbb"),(1,"#eef3f7")]);c.fill();c.restore()
def inside():
    """inside of the fridge: mint walls with ribs, upper shelf with milk, jar and bottle, lower glass shelf at y 1290"""
    if "in" in BG:return BG["in"]
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);grad(c,0,0,0,1300,[(0,"#d8fff4"),(.5,"#8fe6dc"),(1,"#49bfc6")]);c.paint()
    for i in range(9):col(c,"#2aa3ad",.20);c.rectangle(i*130+22,0,16,1300);c.fill();col(c,"#ffffff",.4);c.rectangle(i*130+38,0,6,1300);c.fill()
    # side walls
    for m in(0,1):poly(c,[(m*W,0),(m*W+(1-2*m)*70,0),(m*W+(1-2*m)*70,1290),(m*W,1330)]);col(c,"#ffffff",.45);c.fill()
    # upper shelf
    y=640
    col(c,INK);rr(c,95,y-245,170,245,14);c.fill();col(c,"#ffffff");rr(c,106,y-234,148,226,8);c.fill();col(c,"#3f7fff");c.rectangle(106,y-160,148,80);c.fill();text(c,"दूध",180,y-108,62,200,stroke=0)
    col(c,INK);rr(c,835,y-215,176,215,30);c.fill();col(c,"#c23a2a");rr(c,846,y-204,154,196,22);c.fill();col(c,"#ffd23f");rr(c,846,y-130,154,66,4);c.fill();text(c,"अचार",923,y-86,48,200,stroke=0,fg="#7a1f14");col(c,INK);rr(c,824,y-250,198,48,14);c.fill();col(c,"#2fb56b");rr(c,834,y-240,178,28,8);c.fill()
    col(c,INK);c.rectangle(0,y,W,30);c.fill();col(c,"#e9fffb");c.rectangle(0,y+7,W,16);c.fill()
    # lower shelf + drawer
    col(c,INK);c.rectangle(0,1262,W,H);c.fill();grad(c,0,1272,0,1400,[(0,"#ecfffb"),(1,"#a8ebe6")]);c.rectangle(0,1272,W,120);c.fill();col(c,INK);c.rectangle(0,1384,W,12);c.fill();grad(c,0,1396,0,H,[(0,"#2a98a8"),(1,"#0f4f66")]);c.rectangle(0,1396,W,H);c.fill()
    for i in range(6):col(c,"#ffffff",.14);poly(c,[(i*200+40,1396),(i*200+110,1396),(i*200-60,H),(i*200-130,H)]);c.fill()
    BG["in"]=s;return s
def night():
    """dark kitchen at night: tiles, window with moon, hanging ladles"""
    if "ni" in BG:return BG["ni"]
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);grad(c,0,0,0,1330,[(0,"#141043"),(1,"#3b2f86")]);c.paint()
    for i in range(8):
        for j in range(9):col(c,"#ffffff",.05+.03*((i+j)%2));rr(c,i*140+6,j*148+6,128,136,12);c.fill()
    col(c,INK);rr(c,60,420,330,360,24);c.fill();col(c,"#5a4fc0");rr(c,72,432,306,336,16);c.fill();grad(c,0,440,0,760,[(0,"#0d1b5e"),(1,"#2f49b0")]);c.rectangle(92,452,266,296);c.fill()
    col(c,"#fff3c0");circ(c,190,560,48);c.fill();r=random.Random(2)
    for i in range(16):col(c,"#ffffff",.9);circ(c,r.uniform(100,350),r.uniform(460,740),r.uniform(2,4));c.fill()
    col(c,"#5a4fc0");c.rectangle(217,452,14,296);c.fill()
    col(c,INK);c.rectangle(0,1318,W,H);c.fill();grad(c,0,1330,0,H,[(0,"#6a3fb0"),(1,"#241155")]);c.rectangle(0,1330,W,H);c.fill()
    BG["ni"]=s;return s
def cry(c,t,**k):
    """the opening picture: laddoo on its plate, arms wide open"""
    hop=26*abs(sin(t*8));shadow(c,540,1300,330);plate(c,540,1300,1.15)
    laddu(c,540,1300-hop,1.62,t,rot=.045*sin(t*8),hands=[(-262,-430+26*sin(t*15)),(262,-430-26*sin(t*15))],mood=-.9,brow=-1,talk=max(lip(t,"L"),.6 if t<.2 else 0),**k)
def s1(c,t):
    p=u(t,1);c.save();zoom(c,1+.08*ease(p),540,1000);paint(c,inside());rays(c,540,1000,t*3,.28)
    # a hand comes close, trembles, and goes away again
    a=ease(t/.55);b=ease((t-1.35)/.45);y=lerp(610,690,a)-760*b
    cry(c,t,look=(.55,-.9) if b<.6 else (.3,-1))
    arm(c,850+10*sin(t*20)*(1-b),y,.42,1.0,grip=.35*sin(t*9)*.5+.3);c.restore();text(c,"खा लो मुझे!",470,320,180,900,fg="#ffd23f",stroke=22)
def s2(c,t):
    e=t-ST[2];L=EN[2]-ST[2];c.save();zoom(c,1.0+.04*ease(e/L),540,950);paint(c,night())
    n=min(2,int(e/L*3));q=e/L*3-n;q=max(q,.12)
    # fridge
    col(c,INK);rr(c,492,330,560,1010,54);c.fill();col(c,"#ff5f57");rr(c,504,342,536,986,46);c.fill()
    c.save();rr(c,536,392,472,890,26);c.clip();col(c,"#d8fff4");c.paint();c.translate(772,1250);c.scale(.62,.62);c.translate(-540,-1290);paint(c,inside());c.restore();c.new_path();c.set_line_width(12);col(c,INK);rr(c,536,392,472,890,26);c.stroke()
    glow(c,772,560,430,"#fff6b8",.55)
    chilli(c,908,1236,.66,t,rot=.04*sin(t*9),hands=[(-190,-330+20*sin(t*12)),(180,-150)],mood=-.3,brow=.5,look=(-.7,-.1),talk=lip(t,"M"))
    plate(c,690,1236,.42);laddu(c,690,1236-14*abs(sin(t*9)),.62,t,hands=[(-250,-400+40*sin(t*16)),(250,-400-40*sin(t*16))],mood=-.2 if q>.5 else .8,brow=-.8,look=(-1,-.3),talk=0)
    # light on the floor and on the wall
    poly(c,[(536,520),(536,1330),(0,1560),(0,300)]);col(c,"#fff2b0",.16);c.fill()
    K=(PAPA,SON,MAA)[n];sc=(2.35,1.75,2.2)[n]
    out=q>.78;x=lerp(-260,255,ease(q/.22)) if not out else lerp(255,-330,(q-.78)/.22)
    w=run(t,4) if (q<.2 or out) else dict(legs=(6,0,-8,0),lean=12)
    person(c,x,1370,sc,-1 if out else 1,K,arms=(35,60,-20,-10) if out else (58,96,-14,-4),look=(.6,.2),smile=.2 if not out else -.3,brow=-.2,**w)
    c.restore()
def s3(c,t):
    p=u(t,3);e=t-ST[3];c.save();zoom(c,1.1+.1*ease(p),420,900);paint(c,inside(),z=1.15);lines(c,400,850,480,t,a=.25)
    k=ease(e/.2);poke=max(0,sin(e*11))
    plate(c,830,1335,.75);laddu(c,835+12*poke,1330,1.0,t,rot=.1+.05*poke,squash=.04*poke,mood=-.8,brow=-.9,look=(-1,-.4),hands=[(-150,-70),(225,-70)],talk=0)
    chilli(c,lerp(250,330,k),1370,1.45,t,rot=.13*k,hands=[(-175,-175),(215+22*poke,-300)],mood=-.4,brow=.9,look=(.95,.35),talk=lip(t,"M"));c.restore()
def s4(c,t):
    p=u(t,4);e=t-ST[4];c.save();zoom(c,1+.09*ease(p),540,1000);grad(c,0,0,0,H,[(0,"#d81e78"),(1,"#6a0f5c")]);c.paint();rays(c,540,1000,t*6,.32)
    proud=ease((e-.45)/.25)
    # ghee pot pours a golden shine behind him
    ell(c,540,1335,430,70);col(c,INK);c.fill();ell(c,540,1329,418,60);col(c,"#ffd23f");c.fill();ell(c,470,1318,180,18);col(c,"#fff6b8");c.fill()
    laddu(c,540,1318-20*abs(sin(e*8))*proud,1.75,t,rot=.05*sin(e*8)*proud,hands=[(-120,-95),(262,-400*proud-60+15*sin(t*10))],mood=lerp(-.6,1,proud),brow=-.8 if proud<.5 else .3,look=(0,-.3),talk=lip(t,"L"),blink=proud>.9 and e%.9<.13)
    for i,(a,b) in enumerate(((170,640),(910,620),(120,1010),(975,960),(540,440),(300,470),(790,450))):star(c,a,b,62*abs(sin(t*4+i*1.3))*proud)
    c.restore();badge(c,"100% घी!",e-.75,y=300)
def bubble(c,x,y,r,K,q,lady=0):
    e=ease(q/.22)
    if e<=0:return
    c.save();c.translate(x,y);c.scale(e,e)
    for a,b,w in((-r*.75,r*1.02,34),(-r*1.02,r*1.32,20)):col(c,INK);circ(c,a,b,w+9);c.fill();col(c,"#ffffff");circ(c,a,b,w);c.fill()
    col(c,INK);circ(c,0,0,r+12);c.fill();col(c,"#ffffff");circ(c,0,0,r);c.fill();c.save();circ(c,0,0,r-14);c.clip();grad(c,0,-r,0,r,[(0,"#ffe08a"),(1,"#ff9fb0")]);c.paint()
    s=1.62*r/200;person(c,-14,344*s+18,s,1,K,smile=1,eye=0,arms=(10,10,-10,-10));c.restore();c.new_path()
    heart(c,r*.72,r*.62,46,o=9);c.restore()
def think(c,t,sc,K,who,x,s,bx,by,flip=1,armrot=0):
    """seen from inside the fridge: a person leans in, wants the laddoo, thinks of someone else and pulls the hand back"""
    e=t-ST[sc];L=EN[sc]-ST[sc];p=e/L;c.save();zoom(c,1.02+.07*ease(p),540,900);paint(c,night());c.set_source_rgba(*rgb({5:"#1fa89a",6:"#ff8a1f",7:"#e0457b"}[sc],.55));c.paint();glow(c,540,850,900,"#fff0b0",.75)
    b=ease((e-.5)/.35);y=930+344*s
    person(c,x,y,s,flip,K,look=(.5,lerp(.8,-.5,b)),smile=lerp(.2,1,b),brow=-.35,open_=0,head=lerp(8,-3,b),arms=(6,4,-6,-4),eye=0 if e%1.7>1.58 else 1)
    # the arm comes up from behind the shelf next to the person and is pulled back
    lx=790 if flip>0 else 290;g=ease(e/.25)*(1-b)
    c.save();c.translate(lx-(150+230*(1-g))*flip,1195+110*(1-g)+8*sin(t*14)*g);c.scale(flip,1);arm(c,0,0,-1.72,.6,grip=.25,sleeve=K["shirt"],bangles=K is MAA,skin=K["skin"]);c.restore()
    # fridge frame + shelf in front
    c.set_fill_rule(1);c.rectangle(-200,-200,W+400,H+400);rr(c,52,150,W-104,1500,70);col(c,INK);c.fill();c.rectangle(-200,-200,W+400,H+400);rr(c,40,138,W-80,1524,80);col(c,"#d8fff4");c.fill();c.set_fill_rule(0)
    col(c,INK);c.rectangle(0,1262,W,H);c.fill();grad(c,0,1272,0,H,[(0,"#ecfffb"),(.12,"#a8ebe6"),(.13,"#2a98a8"),(1,"#0f4f66")]);c.rectangle(0,1272,W,H);c.fill()
    lx=790 if flip>0 else 290
    shadow(c,lx,1312,190);plate(c,lx,1310,.68);laddu(c,lx,1310,.86,t,hands=[(-215,-60),(215,-60)],mood=lerp(.3,-.4,b),brow=-.9,look=(-.6*flip,-1),talk=0,blink=blink(t,.4))
    bulb(c,(215 if flip>0 else 865),-10,.62,t,rot=.05*sin(t*3),mood=.6,brow=-.4,look=(.5*flip,.7),talk=lip(t,"B"))
    bubble(c,bx,by,185,who,e-.35);c.restore()
def s5(c,t):think(c,t,5,PAPA,SON,400,2.75,800,470)
def s6(c,t):think(c,t,6,SON,MAA,690,2.55,280,480,flip=-1)
def s7(c,t):think(c,t,7,MAA,PAPA,400,2.75,800,470)
def s8(c,t):
    p=u(t,8);e=t-ST[8];c.save();zoom(c,1+.12*ease(p),540,1000);paint(c,inside(),z=1.2);c.set_source_rgba(*rgb("#ff6f91",.42));c.paint()
    b=1+.09*max(0,sin(e*9))**3;c.save();c.translate(540,900);c.scale(b,b);heart(c,0,-20,430,k="#ff3f6c",o=14);c.restore()
    plate(c,540,1325,1.05);laddu(c,540,1325,1.5,t,rot=.03*sin(t*3),hands=[(-70,-60),(70,-60)],mood=.95,brow=-1,look=(.25*sin(t*2),-.5),talk=lip(t,"L"),tear=(t*.7)%1+.01)
    for i in range(6):
        q=(t*.45+i/6)%1;heart(c,130+i*165+30*sin(t*2+i),1250-1000*q,30+12*(i%2),k="#ffd0dc",o=6)
    bulb(c,540,-60,.72,t,rot=.04*sin(t*2.5),mood=1,brow=-.3,look=(0,.8),blink=e%1.3<.5)
    c.restore()
def heap(c,x,y,s,t,talk=0,mood=1,wake=1):
    """steel tray with a pyramid of laddoos, all with faces; origin = bottom"""
    c.save();c.translate(x,y);c.scale(s,s)
    k=0
    for row,(n,yy) in enumerate(((5,-520),(4,-350) ,(5,-190),(6,-40))):
        n=(2,3,4,5)[row]
        for i in range(n):
            k+=1;xx=(i-(n-1)/2)*235;laddu(c,xx,yy-8*abs(sin(t*10+k)),.62,t,feet=False,seed=k%3,rot=.06*sin(t*7+k),fs=1.7,mood=mood,brow=-.2,look=(.5*sin(k*2.1),.2),talk=(talk*(.7+.3*sin(k*3+t*20))) if talk else 0,blink=blink(t,k*.37))
    col(c,INK);rr(c,-640,-70,1280,112,50);c.fill();grad(c,-640,0,640,0,[(0,"#8f9fb0"),(.35,"#ffffff"),(.65,"#b5c2cf"),(1,"#7d8c9c")]);rr(c,-628,-58,1256,88,40);c.fill();c.restore()
def s9(c,t):
    p=u(t,9);e=t-ST[9];d=ease((e-.12)/.42);land=max(0,1-abs(e-.6)/.14);c.save();c.translate(0,14*land*sin(t*90));paint(c,inside());lines(c,620,850,560,t,a=.3)
    y=lerp(200,1322,d*d);out=ease((e-.75)/.4)
    heap(c,665,y,.76,t,mood=1)
    for m,x in((-1,300),(1,1030)):arm(c,x,y+20-1500*out,.0,.72,grip=.7,sleeve=MAA["shirt"],bangles=True,skin=MAA["skin"])
    j=ease((e-.45)/.12);hop=70*abs(sin(e*9))*j
    chilli(c,190,1385-hop,1.18,t,rot=-.1*j,hands=[(-190,-560+30*sin(t*20)),(200,-560-30*sin(t*20))],mood=-1,brow=-.9,look=(.9,-.4+.6*d),talk=lip(t,"M"));c.restore()
    badge(c,"20 और!",e-.8,x=640,y=300)
def s10(c,t):
    p=u(t,10);v=lip(t,"L");c.save();zoom(c,1.12-.12*ease(p),540,1000);paint(c,inside());rays(c,540,1000,t*3,.28)
    k=3
    for yy,xs,s in((640,(200,540,880),.86),(900,(60,1020),1.0),(1130,(110,970),1.05)):
        for x in xs:
            k+=1;laddu(c,x,yy-20*abs(sin(t*9+k)),s,t,feet=False,seed=k%3,rot=.07*sin(t*8+k),mood=-.6,brow=-.9,look=((540-x)/900,-.3),talk=v*(.75+.25*sin(k+t*17)),blink=False,hands=[(-240,-390+30*sin(t*15+k)),(240,-390-30*sin(t*15+k))])
    cry(c,t,look=(0,-.5));c.restore()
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
            for n in range(n0,n1):p.stdin.write(bytes(frame(sc,n/FPS,s).get_data()))
            p.stdin.close();assert p.wait()==0;os.rename(tmp,f"sc_{sc}.mp4");print(sc,n1-n0,flush=True)
