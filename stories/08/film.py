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
        if g["t"]-.08<=t<g["t"]+g["d"]+.22:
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
# ---- story 08: नहाया ही नहीं! (deo, soap, bucket in a freezing bathroom)
INK="#22161c";SKIN="#c98a5e";SK2="#b5774d"
def u(t,sc):return (t-ST[sc])/(EN[sc]-ST[sc])
def blink(t,o=0):return (t+o)%2.3<.11
def room(warm=False,frost=True):
    k=("room",warm)
    if k in BG:return BG[k]
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s)
    grad(c,0,0,0,H,[(0,"#0f5d6e"),(.65,"#2f9aa3"),(1,"#1c6f7d")] if not warm else [(0,"#8a3b52"),(.6,"#e08a5b"),(1,"#9c4a4a")]);c.paint()
    r=random.Random(5);sz=135
    for i in range(-1,9):
        for j in range(0,10):
            x,y=i*sz,j*sz+15;v=r.random();col(c,"#ffffff" if v>.5 else "#06303c",.03+.07*abs(v-.5)*2);rr(c,x+5,y+5,sz-10,sz-10,14);c.fill()
            col(c,"#ffffff",.13);rr(c,x+16,y+15,42,9,4);c.fill()
    col(c,"#0b3d49" if not warm else "#5e2338");c.rectangle(0,1340,W,H);c.fill()
    for i in range(-3,9):col(c,"#ffffff",.05);poly(c,[(i*190,1340),(i*190+95,1340),(i*190+20,H),(i*190-150,H)]);c.fill()
    BG[k]=s;return s
def window(c,x,y,t,s=1):
    c.save();c.translate(x,y);c.scale(s,s);col(c,"#e9f3f5");rr(c,-150,-130,300,260,18);c.fill()
    grad(c,0,-115,0,115,[(0,"#8fb6d6"),(1,"#dfeaf2")]);c.rectangle(-132,-112,264,224);c.fill_preserve();c.save();c.clip()
    col(c,"#ffffff",.9);r=random.Random(2)
    for i in range(26):circ(c,-132+(r.random()*264+t*22)%264,-112+(r.random()*224+t*(70+40*r.random()))%224,r.uniform(3,7));c.fill()
    c.restore();c.new_path();col(c,"#e9f3f5");c.rectangle(-7,-112,14,224);c.rectangle(-132,-7,264,14);c.fill()
    for i in range(-3,4):poly(c,[(i*44-12,128),(i*44+12,128),(i*44,165+15*(i%2))]);c.fill()
    c.restore()
def noodle(c,x,y,bx,by,ex,ey,k,w=20):
    c.set_line_cap(1);c.set_line_width(w+10);col(c,INK);c.move_to(x,y);c.curve_to(bx,by,bx,by,ex,ey);c.stroke();c.set_line_width(w);col(c,k);c.move_to(x,y);c.curve_to(bx,by,bx,by,ex,ey);c.stroke()
    col(c,INK);circ(c,ex,ey,31);c.fill();col(c,"#ffffff");circ(c,ex,ey,25);c.fill()
def shadow(c,x,y,w):
    c.save();c.translate(x,y);c.scale(w,w*.13);circ(c,0,0,1);c.restore();col(c,"#04222b",.4);c.fill()
def deo(c,x,y,s,t,arms=0,squash=0,**f):
    """origin = bottom centre. arms: 0 down, 1 thrown up"""
    c.save();c.translate(x,y);c.scale(s*(1+squash*.5),s*(1-squash))
    for m in(-1,1):
        w=14*sin(t*17+m);c.set_line_cap(1)
        noodle(c,m*125,-210,m*(230),lerp(-120,-190,arms),m*(205+w*.4),lerp(-60,-400+w,arms),"#ff8a1f")
        c.set_line_width(26);col(c,INK);c.move_to(m*55,-10);c.line_to(m*60,38);c.stroke();c.save();c.translate(m*72,46);c.scale(1,.5);circ(c,0,0,40);c.restore();c.fill()
    rr(c,-138,-420,276,425,58);col(c,INK);c.fill()
    grad(c,-128,0,128,0,[(0,"#ffb347"),(.35,"#ff8a1f"),(1,"#d9520f")]);rr(c,-128,-410,256,405,50);c.fill()
    c.save();rr(c,-128,-410,256,405,50);c.clip();col(c,"#fff3d6");c.rectangle(-130,-105,260,62);c.fill();c.restore();c.new_path()
    text(c,"ताज़गी",0,-66,46,240,stroke=0,fg="#b23a0a")
    col(c,INK);rr(c,-92,-470,184,66,18);c.fill();col(c,"#ffd98a");rr(c,-82,-461,164,50,12);c.fill()
    col(c,INK);rr(c,-62,-535,124,76,22);c.fill();col(c,"#ffffff");rr(c,-52,-526,104,62,16);c.fill();col(c,INK);circ(c,-30,-497,9);c.fill()
    col(c,"#ffffff",.4);rr(c,-108,-385,22,250,11);c.fill()
    face(c,0,-290,1.12,**f);c.restore()
def spider(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);c.set_line_width(6);c.set_line_cap(1);col(c,INK)
    for m in(-1,1):
        for i in range(4):
            a=-.7+i*.45+.12*sin(t*14+i);c.move_to(m*20,0);c.line_to(m*(62),-34+60*a*.7);c.line_to(m*78,14+52*a)
    c.stroke();col(c,"#4b2a63");circ(c,0,0,40);c.fill()
    for m in(-1,1):col(c,"#ffffff");circ(c,m*15,-4,14);c.fill();col(c,INK);circ(c,m*15+3,0,7);c.fill()
    c.set_line_width(5);c.new_sub_path();c.arc(0,14,11,.2,pi-.2);c.stroke();c.restore()
def web(c,x,y,r,m=1,a=.85):
    c.save();c.translate(x,y);c.scale(m,1);c.set_line_width(5);col(c,"#ffffff",a)
    for i in range(6):q=i*pi/2/5;c.move_to(0,0);c.line_to(r*cos(q),r*sin(q))
    for k in(.3,.52,.74,.94):
        for i in range(5):
            q=i*pi/10;q2=q+pi/10;qm=(q+q2)/2;c.move_to(r*k*cos(q),r*k*sin(q));c.curve_to(r*k*.86*cos(qm),r*k*.86*sin(qm),r*k*.86*cos(qm),r*k*.86*sin(qm),r*k*cos(q2),r*k*sin(q2))
    c.stroke();c.restore()
def soap(c,x,y,s,t,arms=0,dust=True,squash=0,dish=True,**f):
    """origin = bottom centre of the soap"""
    c.save();c.translate(x,y);c.scale(s,s)
    if dish:
        c.save();c.scale(1,.2);circ(c,0,60,330);c.restore();col(c,INK);c.fill();c.save();c.scale(1,.2);circ(c,0,40,318);c.restore();col(c,"#fff0c9");c.fill();c.save();c.scale(1,.16);circ(c,0,20,275);c.restore();col(c,"#dcc48d");c.fill()
    c.scale(1+squash*.5,1-squash)
    for m in(-1,1):
        w=12*sin(t*15+m);noodle(c,m*225,-130,m*330,lerp(-60,-150,arms),m*(300+w*.3),lerp(-20,-330+w,arms),"#ff7fae")
    rr(c,-250,-300,500,312,120);col(c,INK);c.fill()
    grad(c,0,-290,0,5,[(0,"#ffb3d1"),(.6,"#ff7fae"),(1,"#e2558b")]);rr(c,-239,-289,478,290,110);c.fill()
    col(c,"#ffffff",.35);c.set_line_width(9);rr(c,-208,-260,416,232,85);c.stroke();col(c,"#ffffff",.65);rr(c,-160,-272,120,20,10);c.fill()
    if dust:
        r=random.Random(8);col(c,"#8d7b86",.5)
        for i in range(26):circ(c,r.uniform(-205,205),r.uniform(-268,-30),r.uniform(3,8));c.fill()
    face(c,0,-175,1.15,gap=60,**f);c.restore()
def bucket(c,x,y,s,t,shake=0,wave=1,**f):
    """origin = bottom centre"""
    c.save();c.translate(x+shake*sin(t*60),y);c.scale(s,s)
    c.set_line_width(20);col(c,INK);c.move_to(-285,-440);c.curve_to(-250,-760,250,-760,285,-440);c.stroke();c.set_line_width(9);col(c,"#dfe7ea");c.move_to(-285,-440);c.curve_to(-250,-760,250,-760,285,-440);c.stroke()
    p=[(-300,-450),(300,-450),(225,0),(-225,0)];c.set_line_join(1);poly(c,p);col(c,INK);c.set_line_width(26);c.stroke_preserve();grad(c,-300,0,300,0,[(0,"#6fa8ff"),(.4,"#3b74ea"),(1,"#2148ad")]);c.fill()
    col(c,"#1b3c94",.55);poly(c,[(-232,-46),(232,-46),(226,-10),(-226,-10)]);c.fill()
    c.save();c.translate(0,-450);c.scale(1,.24);circ(c,0,0,318);c.restore();col(c,INK);c.fill()
    c.save();c.translate(0,-450);c.scale(1,.23);circ(c,0,0,303);c.restore();col(c,"#8fc0ff");c.fill()
    c.save();c.translate(0,-442);c.scale(1,.2);circ(c,0,0,272);c.restore();col(c,"#c9f2ff");c.fill()
    for i,(a,b,r) in enumerate(((-170,-452,.3),(-40,-468,-.2),(95,-446,.15),(190,-462,-.4))):
        c.save();c.translate(a,b+5*wave*sin(t*4+i*2));c.rotate(r+.08*sin(t*3+i));col(c,"#6fc7e8");rr(c,-38,-34,76,62,12);c.fill();col(c,"#f2fdff");rr(c,-34,-31,62,48,10);c.fill();c.restore()
    col(c,"#ffffff",.35);poly(c,[(-262,-380),(-236,-380),(-205,-80),(-222,-80)]);c.fill()
    face(c,0,-250,1.35,gap=62,**f);c.restore()
def stink(c,x,y,t,s=1,a=.85):
    c.set_line_cap(1)
    for i in range(4):
        q=(t*.6+i*.25)%1;xx=x+i*85*s
        for w,k in((34,"#5d7d1f"),(20,"#b6d94c")):
            c.set_line_width(w*s);col(c,k,a*sin(pi*q));c.move_to(xx,y-q*170)
            for j in range(1,16):c.line_to(xx+32*s*sin(j*.62+t*4+i),y-q*170-j*15*s)
            c.stroke()
def forearm(c,x,y,rot,s=1,grip=0,sleeve="#7a3fb0"):
    """hand reaching along +y (down) from above; origin = fingertips"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.set_line_cap(1);c.set_line_join(1)
    def shape(o,k):
        col(c,k);c.set_line_width(118+o);c.move_to(0,-330);c.line_to(0,-900);c.stroke();c.set_line_width(150+o);c.move_to(0,-235);c.line_to(0,-265);c.stroke()
        for i,(dx,l) in enumerate(((-58,-40),(-20,0),(19,-8),(56,-44))):
            c.set_line_width(37+o);c.move_to(dx,-200);c.curve_to(dx,-120,dx*(1-grip*.3),-80,dx*(1-grip*.5),l-18);c.stroke()
        c.set_line_width(42+o);c.move_to(62,-255);c.curve_to(125,-220,130,-170,112-40*grip,-125);c.stroke()
    shape(18,INK);shape(0,SKIN)
    col(c,INK);rr(c,-104,-920,208,440,30);c.fill();col(c,sleeve);rr(c,-94,-920,188,430,24);c.fill();col(c,"#ffd23f");c.rectangle(-94,-570,188,38);c.fill();c.restore()
KID=dict(shirt="#7a3fb0",sh2="#5f2d8f",pants="#3a4a63",skin=SKIN,sk2=SK2,hair="#2a1a1f",shoe="#5b3427",stripe="#5f2d8f")
def drops(c,x,y,t,n=6,spread=160,k="#c9f2ff"):
    for i in range(n):
        q=(t*1.5+i/n)%1;xx=x+(i/(n-1)-.5)*spread;yy=y+q*q*230;col(c,k,1-q*.7);c.move_to(xx,yy-22);c.curve_to(xx+17,yy,xx+10,yy+15,xx,yy+15);c.curve_to(xx-10,yy+15,xx-17,yy,xx,yy-22);c.fill()
def lines(c,x,y,r0,t,k="#ffffff",a=.35,n=18):
    col(c,k,a);r=random.Random(int(t*12))
    for i in range(n):
        q=2*pi*i/n+r.uniform(-.06,.06);d=.035;R0=r0+r.uniform(0,90);poly(c,[(x+R0*cos(q),y+R0*sin(q)),(x+1500*cos(q-d),y+1500*sin(q-d)),(x+1500*cos(q+d),y+1500*sin(q+d))]);c.fill()
def s1(c,t):
    e=t-ST[1];p=t/EN[1];c.save();zoom(c,1+.1*ease(p),560,900);paint(c,room());window(c,900,740,t,.9)
    person(c,255,1660,2.35,1,KID,arms=(-14,6,148+5*sin(t*9),165+8*sin(t*9)),smile=1,brow=-.2,look=(.7,0),head=-6+3*sin(t*7),eye=1 if t%1.9>.12 else .1)
    stink(c,40,820,t,1.1);stink(c,60,1290,t+.4,1.0)
    j=9*sin(t*34);x,y=775+j,1330
    q=(t*2.2)%1
    for i in range(12):
        z=(i/12+t*1.6)%1;col(c,"#ffffff",.6*(1-z));circ(c,x-90-z*330,y-640+(i%5-2)*70*z,18+58*z);c.fill()
    deo(c,x,y,1.3,t,arms=1,squash=.03*sin(t*22),mood=-1,brow=-1,look=(-.9,.1+.2*sin(t*5)),talk=max(lip(t,"D"),.35 if t<.3 else 0),tear=t%1+.01)
    c.restore();text(c,"नहाया ही नहीं!",540,415,160,1000,fg="#ffd23f",stroke=18)
def s2(c,t):
    p=u(t,2);e=t-ST[2];c.save();zoom(c,1.02+.1*ease(p),540,900);paint(c,room());web(c,-20,-70,680);web(c,1100,-70,520,-1)
    col(c,"#7a4d2f");c.rectangle(-60,1150,1200,60);c.fill();col(c,"#a56f45");c.rectangle(-60,1140,1200,34);c.fill()
    soap(c,540,1120,1.4,t,arms=.15,mood=-.8,brow=-.7,look=(.4,-.7) if e>.75 else (0,0),talk=lip(t,"S"),blink=blink(t))
    web(c,215,745,250,1,.8);web(c,880,800,200,-1,.7)
    d=ease((e-.5)/.35);yy=lerp(120,560,d)+18*sin(e*7)*d;c.set_line_width(5);col(c,"#ffffff",.9);c.move_to(700,0);c.line_to(700,yy);c.stroke();spider(c,700,yy,1.45,t);c.restore()
def s3(c,t):
    p=u(t,3);e=t-ST[3];c.save();zoom(c,1.12-.1*ease(p),540,900);paint(c,room());window(c,240,430,t,1.05)
    # tap
    col(c,INK);rr(c,800,330,320,86,30);c.fill();rr(c,790,340,92,160,30);c.fill();col(c,"#dfe7ea");rr(c,810,340,320,64,22);c.fill();rr(c,800,350,72,140,22);c.fill();col(c,"#ff5a5a");circ(c,965,320,40);c.fill()
    poly(c,[(806,490),(866,490),(840,590)]);col(c,"#d8f6ff");c.fill()
    for i in range(9):
        q=(t*.45+i/9)%1;col(c,"#ffffff",.35*(1-q));circ(c,250+i*72+25*sin(t*2+i),720-q*200,40+45*q);c.fill()
    shadow(c,540,1345,430);bucket(c,540,1330,1.32,t,shake=3,mood=.7,brow=.7 if e>.9 else .3,look=(.5*sin(t*3),0),talk=lip(t,"B"),blink=blink(t,.4));c.restore()
def s4(c,t):
    p=u(t,4);e=t-ST[4];o=ease((e-.25)/.5);c.save();zoom(c,1+.05*p,540,900);paint(c,room())
    # door
    col(c,INK);c.rectangle(330,235,430,1105);c.fill();grad(c,330,0,760,0,[(0,"#fff3c0"),(1,"#ffc861")]);c.rectangle(345,250,400,1090);c.fill()
    glow(c,545,800,560,"#fff3c0",.55*o)
    if o>.05:
        c.save();c.rectangle(345,250,400,1090);c.clip();x=545;c.set_line_cap(1);col(c,"#3a1c40")
        yy=700+ (1-o)*60+8*sin(e*16);circ(c,x,yy-150,105);c.fill();rr(c,x-120,yy-50,240,420,80);c.fill();c.set_line_width(72);c.move_to(x-45,yy+300);c.line_to(x-50,1340);c.move_to(x+45,yy+300);c.line_to(x+50,1340);c.stroke()
        c.set_line_width(52);c.move_to(x-95,yy+10);c.line_to(x-150,yy+220);c.move_to(x+95,yy+10);c.line_to(x+150,yy+220);c.stroke();c.restore()
    c.new_path();w=lerp(400,70,o);col(c,"#8a4b2a");poly(c,[(345,250),(345+w,250-40*o*0),(345+w,1340),(345,1340)]);c.fill();col(c,"#6b3620");c.rectangle(345+w*.15,330,w*.7,380);c.rectangle(345+w*.15,790,w*.7,440);c.fill();col(c,"#ffd23f");circ(c,345+w*.88,800,16);c.fill()
    hop=-30*abs(sin(clamp(e/.35)*pi))
    shadow(c,200,1345,210);shadow(c,870,1345,270)
    bucket(c,880,1325+hop,.74,t,mood=-.3,brow=-.5,look=(-.8,-.8),blink=False)
    soap(c,545,1300+hop,.62,t,arms=.6,mood=.7,brow=-.6,look=(0,-1))
    deo(c,195,1290+hop,.98,t,arms=.45,mood=-.6,brow=-.8,look=(.9,-.6),talk=lip(t,"D"));c.restore()
def s5(c,t):
    p=u(t,5);e=t-ST[5];c.save();zoom(c,1+.08*ease(p),540,950);paint(c,room(True));rays(c,540,950,t*4,.16)
    col(c,"#7a4d2f");c.rectangle(-60,1250,1200,70);c.fill();col(c,"#a56f45");c.rectangle(-60,1240,1200,34);c.fill()
    y=1215-85*abs(sin(e*6))*(1-ease((e-1.5)/.3));dn=ease((e-1.35)/.7)
    c.save();c.translate(540,1235);c.scale(1.32,1.32);c.save();c.scale(1,.2);circ(c,0,60,330);c.restore();col(c,INK);c.fill();c.save();c.scale(1,.2);circ(c,0,40,318);c.restore();col(c,"#fff0c9");c.fill();c.restore()
    soap(c,540,y,1.32,t,arms=1,dust=False,dish=False,mood=1,brow=0,look=(0,-.9 if e>1.2 else -.2),talk=max(lip(t,"S"),.3 if e>1.9 else 0))
    r=random.Random(3)
    for i in range(16):
        q=(t*.5+i/16)%1;x=r.uniform(40,1040);yy=1250-q*1000;rad=r.uniform(16,46);col(c,"#ffffff",.28*(1-q));circ(c,x,yy,rad);c.fill();c.set_line_width(4);col(c,"#ffffff",.85*(1-q));circ(c,x,yy,rad);c.stroke();circ(c,x-rad*.35,yy-rad*.35,rad*.18);c.fill()
    if e<.6:spider(c,850+e*420,640+e*e*1500,1.2,t*2)
    if dn>0:forearm(c,560,lerp(-60,690,dn),.06,1.15)
    c.restore()
def s6(c,t):
    e=t-ST[6]
    if e<1.05:
        c.save();zoom(c,1.03+.05*e,540,900);paint(c,room());window(c,860,420,t,.9)
        d=ease(e/.28)-ease((e-.62)/.3)
        shadow(c,540,1345,430)
        bucket(c,540,1330,1.32,t,shake=4 if e>.3 else 0,mood=-1,brow=-1,look=(0,-1),talk=lip(t,"B"))
        forearm(c,540,lerp(420,765,d),0,.95)
        if .25<e<.75:
            q=(e-.25)/.5
            for i in range(10):a=-pi*(.12+.76*i/9);col(c,"#e8fbff",1-q);circ(c,540+cos(a)*300*q*1.3,740+sin(a)*300*q+260*q*q,17-7*q);c.fill()
        if e>.62:drops(c,540,lerp(420,765,d),t,4,110)
        c.restore()
    else:
        k=e-1.05;c.save();zoom(c,1.05+.05*k,540,850);paint(c,room());window(c,190,470,t,.9)
        m,f=person(c,520,1960,3.1,1,KID,arms=(-12,8,150+6*sin(t*22),215+6*sin(t*22)),smile=1,brow=-.2,look=(.5,-.2),head=5*sin(t*9))
        c.set_line_cap(1)
        for i in range(5):
            x=390+i*72;c.set_line_width(16);col(c,"#bfeeff",.95);c.move_to(x,640+abs(i-2)*26);c.line_to(x+10,690+abs(i-2)*26);c.stroke()
        drops(c,540,700,t,5,420);
        c.save();c.translate(905,1100);c.rotate(.05*sin(t*30));bucket(c,0,300,.62,t,mood=-1,brow=1,look=(-1,-.8),talk=lip(t,"B"));c.restore();c.restore()
def s7(c,t):
    p=u(t,7);e=t-ST[7];c.save();zoom(c,1+.07*ease(p),420,1000);paint(c,room())
    col(c,INK);c.rectangle(560,300,440,1040);c.fill();grad(c,560,0,1000,0,[(0,"#fff3c0"),(1,"#ffc861")]);c.rectangle(575,315,410,1025);c.fill()
    person(c,790+60*p,1335,1.75,1,KID,arms=(-10,6,150,170+10*sin(t*12)),legs=(18*sin(t*11),0,-18*sin(t*11),0),smile=1,brow=-.2,look=(.8,0),bob=-6*abs(sin(t*11)))
    b=ease((e-.55)/.2)
    if b>0:
        c.save();c.translate(700,400);c.scale(b,b);col(c,INK);rr(c,-262,-112,524,214,90);c.fill();poly(c,[(40,80),(150,90),(120,190)]);c.fill();col(c,"#ffffff");rr(c,-250,-100,500,190,80);c.fill();poly(c,[(58,80),(138,84),(116,165)]);c.fill();text(c,"नहा लिया, माँ!",0,12,72,480,stroke=0,fg="#7a3fb0");c.restore()
    col(c,"#7a4d2f");c.rectangle(-60,1310,1200,H);c.fill();col(c,"#a56f45");c.rectangle(-60,1300,1200,34);c.fill()
    soap(c,350,1290,.95,t,arms=0,dust=False,mood=-1,brow=-1,look=(.7,-.3) if e<.9 else (0,.1),talk=lip(t,"S"),tear=e*1.2%1+.01);c.restore()
def s8(c,t):
    p=u(t,8);e=t-ST[8];g=ease(e/.3);c.save();zoom(c,1+.16*ease(p),540,850);paint(c,room());lines(c,540,850,520,t)
    y=lerp(1390,1300,ease((e-.35)/.7));j=10*sin(t*36)
    stink(c,20,900,t,1.1,.85*ease((e-.5)/.4))
    deo(c,540+j,y,1.55,t,arms=1,squash=.03*sin(t*24),mood=-1,brow=-1,look=(-.5*(1-g)-.2,-.7+.6*g),talk=max(lip(t,"D"),.3),tear=t%1+.01)
    # fingers closing round the body from the right
    x=lerp(1500,735,g)+j;yy=y-165
    c.set_line_cap(1)
    for o,k in((22,INK),(0,SKIN)):
        col(c,k);c.set_line_width(170+o);c.move_to(x+140,yy);c.line_to(x+700,yy+130);c.stroke()
        for i in range(4):c.set_line_width(62+o);c.move_to(x+110,yy-80+i*58);c.line_to(x-105+abs(i-1.3)*22,yy-84+i*66);c.stroke()
    col(c,SKIN);c.set_line_width(190);c.move_to(x+130,yy);c.line_to(x+190,yy+12);c.stroke()
    c.restore()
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
