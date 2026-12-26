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
        if g["t"]-.08<=t<g["t"]+g["d"]+.22 and g["sc"]!=8:
            w=[x.strip("।,") if x[-1]!='?' else x for x in g["text"].split()];L=[len(x)+1.5 for x in w];q=(t-g["t"])/g["d"]*sum(L);a=0;act=-1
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

MAA=dict(BOY,shirt="#b3476b",sh2="#8f3353",pants="#8f3353",border="#f0c04a",pallu="#d9688a",skin="#b97c54",sk2="#a56b46",hair="#6a6470",shoe="#5b3427",lady=True)
MAY=dict(MAA,shirt="#4f8a6a",sh2="#3b6d52",pants="#3b6d52",pallu="#6fae8a",hair="#241a20")
SON=dict(BOY,shirt="#2f7fb0",sh2="#24658f",stripe="#f4f1e6",pants="#39404f",skin="#c08357",sk2="#aa7049",hair="#241a20",shoe="#2b2226")
KID=dict(BOY,shirt="#f0a63a",sh2="#cf8a28",stripe="#ffffff",pants="#5a4a7c",skin="#c08357",sk2="#aa7049")
KAKA=dict(BOY,shirt="#8a9a5b",sh2="#6d7c45",stripe="#a9b877",pants="#4a4238",skin="#a86d48",sk2="#935c3b",hair="#b9b5b8",shoe="#3a2c28",mus=True)
def notes(c,x,y,s=1,rot=0):
    c.save();c.translate(x,y);c.rotate(R(rot));c.scale(s,s)
    for i in range(5):
        c.save();c.translate(0,-i*4);c.rotate(R((i-2)*5));rr(c,-58,-28,116,56,5);col(c,("#7fae9a","#a9c9b4")[i%2]);c.fill();c.set_line_width(2.5);col(c,"#ffffff",.8);rr(c,-51,-21,102,42,3);c.stroke();circ(c,0,0,13);c.stroke();c.restore()
    col(c,"#c8443a");c.save();c.translate(0,-16);c.rotate(R(10));c.rectangle(-34,-29,12,58);c.fill();c.restore();c.restore()
def machine(c,x,y,s,t=0,on=0,dust=0,cloth=None):
    """hand sewing machine, wooden base sits on y, needle left, wheel right"""
    c.save();c.translate(x,y);c.scale(s,s);nd=10*sin(t*26)*on
    col(c,"#7a4a2c");rr(c,-175,-40,350,40,8);c.fill();col(c,"#94603a");rr(c,-175,-40,350,12,6);c.fill()
    if cloth:
        o=(t*60*on)%40;col(c,cloth);c.move_to(-330,-20);c.curve_to(-260,-66,-200,-52,-150,-52);c.line_to(-20,-52);c.line_to(-20,-42);c.line_to(-190,-38);c.curve_to(-250,-34,-270,20,-320,30);c.close_path();c.fill()
        c.set_line_width(3);col(c,"#ffffff",.85);c.set_dash([10,8],o);c.move_to(-290,-24);c.curve_to(-240,-52,-200,-47,-96,-47);c.stroke();c.set_dash([])
    k,k2="#23242e","#3a3c4a"
    col(c,k);rr(c,-160,-52,320,14,5);c.fill()
    # needle bar
    c.set_line_width(5);col(c,"#c9d0d8");c.move_to(-94,-100);c.line_to(-94,-66+nd);c.stroke();c.set_line_width(2.5);c.move_to(-94,-68+nd);c.line_to(-94,-48+nd*.4);c.stroke();c.set_line_width(4);c.move_to(-80,-100);c.line_to(-80,-56);c.line_to(-92,-54);c.stroke()
    # body
    c.move_to(-122,-100);c.line_to(-122,-188);c.curve_to(-122,-214,-100,-216,-80,-212);c.curve_to(-10,-190,30,-200,70,-214);c.curve_to(112,-220,126,-196,124,-160);c.curve_to(122,-120,130,-80,146,-52);c.line_to(34,-52);c.curve_to(58,-86,62,-120,44,-146);c.curve_to(10,-160,-40,-158,-66,-146);c.line_to(-66,-100);c.close_path();col(c,k);c.fill_preserve()
    c.save();c.clip();c.set_line_width(10);col(c,k2);c.move_to(-118,-200);c.curve_to(-30,-190,30,-190,110,-212);c.stroke();c.restore()
    c.set_line_width(4);c.set_line_cap(1);col(c,"#e3b54a");c.move_to(-106,-176);c.curve_to(-50,-160,10,-196,60,-176);c.stroke();c.move_to(84,-180);c.curve_to(112,-150,72,-120,104,-72);c.stroke()
    for px,py in((-60,-182),(-14,-176),(34,-190),(92,-100)):circ(c,px,py,5);c.fill()
    circ(c,-94,-128,9);c.fill()
    # spool and thread
    col(c,"#e8483f");rr(c,18,-246,30,34,4);c.fill();col(c,"#c9a06a");c.rectangle(13,-250,40,6);c.rectangle(13,-214,40,6);c.fill();c.set_line_width(2);col(c,"#e8483f");c.move_to(20,-232);c.line_to(-90,-216);c.line_to(-94,-100);c.stroke()
    # wheel
    a=t*9*on;c.set_line_width(13);col(c,"#454857");circ(c,158,-160,50);c.stroke();c.set_line_width(3);col(c,"#e3b54a");circ(c,158,-160,50);c.stroke();c.set_line_width(7);col(c,"#454857")
    for i in range(4):q=a+i*pi/2;c.move_to(158,-160);c.line_to(158+46*cos(q),-160+46*sin(q));c.stroke()
    col(c,"#8b8f98");circ(c,158,-160,12);c.fill();hx,hy=158+42*cos(a+.7),-160+42*sin(a+.7);col(c,"#b5713f");circ(c,hx,hy,12);c.fill()
    if dust:
        r=random.Random(5);col(c,"#cbb99a",.5*dust)
        for _ in range(34):circ(c,r.uniform(-120,150),r.uniform(-212,-60),r.uniform(1.5,5));c.fill()
    c.restore()
def table(c,x,y,w,h=170,k="#8a5a38",k2="#6b4229"):
    col(c,k2);c.rectangle(x-w/2+22,y,26,h);c.rectangle(x+w/2-48,y,26,h);c.rectangle(x-w/2+30,y+20,w-60,26);c.fill();col(c,k);rr(c,x-w/2,y-8,w,34,8);c.fill()
def lamp(c,x,y,s,t):
    glow(c,x,y-60*s,520*s,"#ffc05a",.55+.05*sin(t*9));c.save();c.translate(x,y);c.scale(s,s);c.set_line_width(6);col(c,"#7a5a34");c.new_sub_path();c.arc(0,-120,34,pi,0);c.stroke();col(c,"#b5853f");rr(c,-34,-28,68,28,6);c.fill();rr(c,-26,-126,52,14,5);c.fill();col(c,"#fff0c0",.55);rr(c,-28,-114,56,88,22);c.fill();h=44+5*sin(t*11);c.move_to(-12,-34);c.curve_to(-16,-54,-2,-60,2*sin(t*7),-34-h);c.curve_to(6,-60,16,-54,12,-34);c.close_path();col(c,"#ff9a2e");c.fill();c.restore()
_R={}
def home(kind):
    if kind in _R:return _R[kind]
    P={"day":("#8fcfc0","#c9e8d3","#b86f4a","#9b5939","#5b8f86",("#8fd0ee","#fdf3cf")),"old":("#2a2350","#5b4078","#3c2a50","#2d1f40","#1f1a3e",("#0f1538","#38387a")),"eve":("#d98a5a","#f6c987","#93543c","#76412f","#a85d3f",("#2b2a66","#c56a7a"))}[kind]
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);grad(c,0,0,0,1200,[(0,P[0]),(1,P[1])]);c.paint();col(c,P[4],.35);c.rectangle(0,1010,W,190);c.fill()
    grad(c,0,1200,0,H,[(0,P[2]),(1,P[3])]);c.rectangle(0,1200,W,H);c.fill();col(c,P[3]);c.rectangle(0,1200,W,14);c.fill()
    for y in(1310,1450,1640):c.rectangle(0,y,W,4)
    c.fill()
    # window with curtains
    col(c,"#6b4230");rr(c,90,590,330,330,10);c.fill();c.save();c.rectangle(110,610,290,290);c.clip();grad(c,0,610,0,900,[(0,P[5][0]),(1,P[5][1])]);c.paint()
    if kind!="day":
        col(c,"#fff6d0");circ(c,330,680,26);c.fill()
        r=random.Random(1);[(circ(c,r.uniform(115,395),r.uniform(615,820),2.5),c.fill()) for _ in range(16)]
    c.restore();col(c,"#6b4230");c.rectangle(249,610,12,290);c.rectangle(110,750,290,12);c.fill()
    for m,x0 in((1,84),(-1,426)):
        c.move_to(x0,580);c.line_to(x0+m*120,580);c.curve_to(x0+m*100,740,x0+m*40,800,x0+m*50,960);c.line_to(x0,960);c.close_path();col(c,"#e2a13c" if kind!="old" else "#5a4a80");c.fill()
    # shelf, pots, calendar
    col(c,"#6b4230");c.rectangle(650,760,340,18);c.fill()
    for x,r_,k in((700,38,"#c9793f"),(790,30,"#b9c2ca"),(870,42,"#c9793f"),(950,28,"#b9c2ca")):
        col(c,k,1 if kind!="old" else .6);circ(c,x,760-r_*.85,r_);c.fill();c.rectangle(x-r_*.55,760-r_*1.95,r_*1.1,14);c.fill()
    col(c,"#fbf3e2",.95 if kind!="old" else .4);c.rectangle(760,830,130,150);c.fill();col(c,"#c8443a",.9 if kind!="old" else .5);c.rectangle(760,830,130,34);c.fill();col(c,"#8d8370",.8)
    for i in range(4):
        for j in range(5):c.rectangle(772+j*22,880+i*23,13,11)
    c.fill()
    s.flush();_R[kind]=s;return s
def shop():
    if "shop" in _R:return _R["shop"]
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);grad(c,0,0,0,1200,[(0,"#1f3a3c"),(1,"#3f6257")]);c.paint();grad(c,0,1200,0,H,[(0,"#6e5138"),(1,"#46321f")]);c.rectangle(0,1200,W,H);c.fill();col(c,"#3a2a1c");c.rectangle(0,1200,W,14);c.fill()
    for y in(560,820,1070):
        col(c,"#000000",.22);c.rectangle(0,y+20,W,26);c.fill();col(c,"#7a5535");c.rectangle(0,y,W,22);c.fill()
    # radio
    def radio(x,y,s_):
        c.save();c.translate(x,y);c.scale(s_,s_);col(c,"#8f4f2e");rr(c,-90,-110,180,110,14);c.fill();col(c,"#e7cf9d");rr(c,-78,-98,96,84,8);c.fill();c.set_line_width(4);col(c,"#8f6a44");[(c.move_to(-72,-88+i*13),c.line_to(12,-88+i*13)) for i in range(6)];c.stroke();col(c,"#f4e6c2");circ(c,52,-72,20);c.fill();circ(c,52,-28,14);c.fill();c.restore()
    def clock(x,y,r):
        col(c,"#6b3f25");circ(c,x,y,r+12);c.fill();col(c,"#f6ecd2");circ(c,x,y,r);c.fill();c.set_line_width(6);col(c,"#33241c");c.move_to(x,y);c.line_to(x,y-r*.7);c.move_to(x,y);c.line_to(x+r*.45,y+r*.2);c.stroke()
    def trunk(x,y,w,h,k):
        col(c,k);rr(c,x,y-h,w,h,8);c.fill();col(c,"#000000",.2);c.rectangle(x,y-h*.62,w,6);c.fill();col(c,"#d9b25a");rr(c,x+w/2-14,y-h*.72,28,30,4);c.fill()
    def jug(x,y,k):col(c,k);circ(c,x,y-38,38);c.fill();c.rectangle(x-14,y-108,28,50);c.fill();c.rectangle(x-24,y-114,48,12);c.fill()
    def fan(x,y):
        c.set_line_width(8);col(c,"#4f7f8a");circ(c,x,y-88,62);c.stroke();c.rectangle(x-8,y-30,16,30);c.rectangle(x-36,y-8,72,8);c.fill()
        for i in range(3):c.save();c.translate(x,y-88);c.rotate(i*2*pi/3);c.scale(.5,1);circ(c,0,-28,26);c.restore();col(c,"#8fb8bf");c.fill()
    radio(130,560,1);clock(330,480,58);trunk(440,560,190,100,"#5a6f94");jug(720,560,"#c9793f");fan(870,560);jug(1010,560,"#a8b2b8")
    jug(70,820,"#a8b2b8");trunk(140,820,170,120,"#94523f");fan(420,820);radio(620,820,.85);jug(770,820,"#c9793f");clock(920,740,62)
    glow(c,540,300,800,"#ffcf7a",.35);s.flush();_R["shop"]=s;return s
def lane(c,off):
    """old-town lane that scrolls sideways"""
    grad(c,0,0,0,H,[(0,"#ff9e6a"),(.35,"#ffd49a"),(.62,"#fff0cf")]);c.paint();glow(c,820,430,460,"#fff4c8",.8);r=random.Random(8);x=-off
    cols=("#d9727a","#7fa8c9","#e6b45a","#8fb58a","#c88fb5","#e08a5a")
    for i in range(12):
        w=r.randint(230,330);h=r.randint(430,640);k=cols[i%6]
        if -w<x<W:
            col(c,k);c.rectangle(x,1210-h,w+1,h);c.fill();col(c,"#000000",.12);c.rectangle(x,1210-h,w,18);c.rectangle(x+w-14,1210-h,14,h);c.fill()
            col(c,"#5a3a34");rr(c,x+w*.5-48,1020,96,190,10);c.fill();col(c,"#fff2c4",.85)
            for q in(.14,.6):rr(c,x+w*q,1210-h+70,62,90,8);c.fill()
            col(c,"#5a3a34");[c.rectangle(x+w*q+28,1210-h+70,6,90) for q in(.14,.6)];c.fill()
        x+=w
    grad(c,0,1200,0,H,[(0,"#c79a78"),(.6,"#8a6250")]);c.rectangle(0,1200,W,H);c.fill();col(c,"#7a5546",.3)
    for i in range(16):
        X=(i*150-off*1.15)%2400-200;rr(c,X,1300+(i*97)%420,90,12,6);c.fill()
def walk(t,f=7,a=20):return dict(legs=(a*sin(t*f),a*sin(t*f)-10*max(0,cos(t*f)),-a*sin(t*f),-a*sin(t*f)-10*max(0,-cos(t*f))),bob=-4*abs(cos(t*f)))
def talk(g,t,f=0,e=1):return (.15+.5*abs(sin(t*10)))*(g["t"]+g["d"]*f<t<g["t"]+g["d"]*e)
def shirt_i(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);col(c,"#e8483f");poly(c,[(-24,-60),(24,-60),(76,-26),(54,10),(38,0),(38,66),(-38,66),(-38,0),(-54,10),(-76,-26)]);c.fill();c.set_line_width(6);col(c,"#ffffff");c.new_sub_path();c.arc(0,-62,20,0,pi);c.stroke();c.restore()
def watch_i(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);col(c,"#5a3a34");rr(c,-20,-78,40,156,10);c.fill();col(c,"#e3b54a");circ(c,0,0,42);c.fill();col(c,"#ffffff");circ(c,0,0,32);c.fill();c.set_line_width(6);col(c,"#23242e");c.move_to(0,-20);c.line_to(0,0);c.line_to(14,8);c.stroke();c.restore()
def bag_i(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.set_line_width(9);col(c,"#24658f");c.new_sub_path();c.arc(0,-50,20,pi,0);c.stroke();col(c,"#2f7fb0");rr(c,-50,-54,100,120,24);c.fill();col(c,"#ffd23f");rr(c,-34,4,68,46,10);c.fill();c.restore()
def s1(c,t):
    g=gs(1)[0];paint(c,home("day"),z=1.1,cy=1200);q=ease((t-.55)/.5);zoom(c,1+.025*t,540,1080);glow(c,540,1000,420,"#fff2c0",.6)
    # she pushes the money back to him
    sn,_=person(c,265,1400,1.62,1,SON,arms=(lerp(62,48,q),lerp(96,104,q),lerp(56,42,q),lerp(92,98,q)),smile=lerp(.4,-.5,q),brow=lerp(-.1,-.8,q),look=(.9,.3),head=-3*q,open_=.4*ease((t-1.1)/.2)*(t<2.2),eye=1 if t%1.9<1.75 else 0)
    mn,_=person(c,lerp(830,770,q),1400,1.55,-1,MAA,arms=(lerp(50,66,q),lerp(80,92,q),lerp(36,58,q),lerp(56,86,q)),smile=.35,brow=-.4,look=(.8,.3),head=4+4*sin(t*7)*(.9<t<2.2))
    notes(c,lerp(mn[0]-40,sn[0]+48,q),lerp(mn[1],sn[1],q)-6+5*sin(t*16)*(q>.95)*(t<1.5),1.5,-6)
    text(c,["पहली","कमाई"],540,330,170,1000,fg="#ffd23f",stroke=15);text(c,["लौटा","दी!"],540,505,190,1000,fg="#ffd23f",stroke=15,scale=1+.02*sin(t*4))
def s2(c,t):
    g=gs(2)[0];u=t-ST[2];paint(c,home("day"),z=1.55,cx=850,cy=1050);zoom(c,1+.03*u,600,1000)
    person(c,700,1560,2.3,-1,MAA,arms=(40,118,34,110),smile=.6,brow=-.35,look=(.8,.1),head=3+3*sin(t*3),open_=talk(g,t)*.8,eye=1 if u%1.7<1.55 else 0)
    for i,(f,x,y) in enumerate(((shirt_i,230,420),(watch_i,540,330),(bag_i,850,420))):
        e=ease((u-.55-i*.55)/.25)
        if e>0:
            y+=10*sin(t*3+i*2);col(c,"#ffffff",.96);circ(c,x,y,128*e);c.fill();c.set_line_width(8);col(c,"#ffd23f");circ(c,x,y,128*e);c.stroke();f(c,x,y,1.12*e)
def front(c,t):
    """the junk shop from outside"""
    lane(c,900);col(c,"#33595a");c.rectangle(130,560,820,650);c.fill();col(c,"#142a2c");c.rectangle(190,790,700,420);c.fill();glow(c,540,960,420,"#ffcf7a",.7)
    col(c,"#7a5535");c.rectangle(200,960,680,16);c.fill();col(c,"#c9793f");circ(c,290,918,40);c.fill();c.rectangle(276,850,28,50);c.fill();col(c,"#8f4f2e");rr(c,390,860,150,100,12);c.fill();col(c,"#e7cf9d");circ(c,435,910,34);c.fill();col(c,"#94523f");rr(c,600,850,210,110,8);c.fill();col(c,"#d9b25a");c.rectangle(692,878,26,30);c.fill()
    n=12
    for i in range(n):
        q=860/n;x=110+i*q;col(c,"#e8a23a" if i%2 else "#fbf0d8");c.rectangle(x,720,q+1,70);c.fill();circ(c,x+q/2,790,q/2);c.fill()
    col(c,"#5b2f22");rr(c,190,580,700,124,14);c.fill();col(c,"#f7e2b0");rr(c,202,592,676,100,10);c.fill();text(c,"पुराना सामान",540,660,88,680,stroke=0,fg="#7a2f22")
def s3(c,t):
    g=gs(3)[0];u=t-ST[3];k=g["t"]+g["d"]*.42
    if t<k:
        lane(c,60+u*330);zoom(c,1.02+.02*u,540,1100)
        n,f=person(c,650,1420,1.65,1,SON,**walk(t),arms=(-18*sin(t*7)+8,10,-50,-58),smile=.7,look=(-.3,.1),head=-2);person(c,350,1425,1.55,1,MAA,**walk(t+.3,7,13),arms=(52,60,10,20),smile=.1,brow=-.6,look=(.9,-.1),head=-4,open_=.25*(sin(t*6)>0))
        text(c,["?"],350,640+10*sin(t*5),170,200,a=ease((u-.35)/.2),fg="#ffd23f",stroke=13)
    else:
        z=t-k;front(c,t);e=ease(z/1.1);zoom(c,1+.10*ease(z/2),540,900)
        person(c,lerp(130,330,e),1430,1.5,1,MAA,**(walk(t,7,13) if e<.98 else {}),arms=(12,30,10,20),smile=0,brow=-.6,look=(.8,-.6),head=-6);person(c,lerp(480,700,e),1430,1.6,1 if e<.9 else -1,SON,**(walk(t) if e<.98 else {}),arms=(20,40,lerp(20,150,ease((z-1)/.3)) if e<.9 else 20,60),smile=.8,look=(.6,0))
def s4(c,t):
    g=gs(4)[0];u=t-ST[4];k=g["t"]+g["d"]*.60;paint(c,shop(),z=1.15,cy=1200)
    if t<k:
        e=ease((u-.2)/1.5);zoom(c,lerp(1,1.3,e),540,1120);table(c,540,1290,560,190);glow(c,540,1160,520,"#ffe2a0",.7*ease(u/.8));rays(c,540,1130,t,.10*e);machine(c,520,1284,1.45,t,0,1)
        for i in range(12):p=(t*.12+i*.083)%1;col(c,"#fff0c4",.6*sin(pi*p));circ(c,240+(i*173)%620,1250-420*p,4+i%3);c.fill()
    else:
        z=t-k;q=ease(z/.25);zoom(c,1.12-.1*q+.03*z,540,950);glow(c,430,1100,700,"#ffe2a0",.4)
        person(c,520,1560,2.35,1,MAA,arms=(50,150,30,140),smile=-.2,brow=-.9,look=(.6,.5),open_=.45,eye=1.15,head=-3)
        machine(c,1010,1600,1.5,t,0,1)
def s5(c,t):
    a,b,d=gs(5);c1=b["t"]-.15;c2=d["t"]-.15
    if t<c1:
        u=t-ST[5];paint(c,home("old"),z=1.05,cy=1200);zoom(c,1+.05*u,540,1100);lamp(c,860,1268,1.0,t)
        table(c,640,1275,600,170,"#7a4f38","#553426");lamp(c,870,1268,.95,t);machine(c,590,1268,1.2,t,1,0,"#e6b45a")
        person(c,265,1400,1.55,1,MAY,**dict(SIT,hip=95,legs=(80,0,72,-4)),arms=(56,84,52,80),smile=.3,brow=-.2,look=(.7,.7),head=9+2*sin(t*5),lean=6)
        col(c,"#553426");rr(c,180,1268,150,24,8);c.fill();c.rectangle(195,1290,18,130);c.rectangle(298,1290,18,130);c.fill()
        rr_book(c,800,1610,t)
    elif t<c2:
        # she carries it away before dawn
        u=t-c1;grad(c,0,0,0,H,[(0,"#1b1a4a"),(.4,"#5b3f86"),(.62,"#ee8f7a")]);c.paint();glow(c,760,1080,500,"#ffc49a",.7);town(c,1180,"#3a2a62","#ffcf70",5);col(c,"#54407c");c.rectangle(0,1200,W,H);c.fill()
        x=lerp(330,640,u/3);D="#120d2a";zoom(c,1.1,540,1200);m=C
        c.push_group();person(c,x,1400,1.6,1,MAY,**walk(t,5.5,14),arms=(58,92,54,88),eye=0,head=12,lean=5);machine(c,x+190,1230,.85,0,0);p=c.pop_group();col(c,D);c.mask(p)
        c.set_line_width(5);col(c,"#ffcf9a",.0)
        q=ease((u-1.1)/.35)
        if q>0:
            c.save();c.translate(790,470);c.scale(q,q);col(c,"#fbf3e2");c.rotate(R(-4));rr(c,-190,-120,380,240,14);c.fill();col(c,"#2f7fb0");rr(c,-190,-120,380,70,14);c.fill();text(c,"स्कूल फ़ीस",0,-72,58,360,stroke=0,fg="#ffffff");c.restore()
            c.save();c.translate(790,515);c.scale(q,q);notes(c,0,20,1.35,-8);c.restore()
    else:
        u=t-c2;paint(c,home("old"),z=1.05,cy=1200);glow(c,540,1000,700,"#ffb45a",.3);zoom(c,1+.03*u,540,1100);table(c,640,1275,520,170,"#7a4f38","#553426")
        c.set_line_width(6);c.set_dash([18,14],-t*30);col(c,"#ffe9b0",.85);rr(c,470,1040,340,222,20);c.stroke();c.set_dash([]);text(c,["?"],640,1160,150,200,fg="#ffd23f",stroke=10,scale=1+.05*sin(t*5))
        person(c,300,1420,1.1,1,KID,arms=(72,92,10,20),smile=-.4,brow=-.7,look=(.5,-.7),head=-8,open_=.3*(u<1))
        person(c,865,1420,1.55,-1,MAY,arms=(20,30,-8,4),smile=.5,brow=-.9,look=(-.6,.6),head=6,open_=talk(d,t,.3)*.7,tear=0 if u<1.6 else (t*.5)%1)
def rr_book(c,x,y,t):
    # the boy asleep on his notebook
    col(c,"#c9b592");rr(c,x-200,y+34,360,26,10);c.fill();col(c,"#fff8df");rr(c,x-110,y+8,150,26,5);c.fill()
    c.save();c.translate(x-40,y+36);c.rotate(R(0));person(c,150,24,1.02,-1,KID,hip=34,legs=(100,60,96,50),arms=(70,60,60,50),lean=42,head=18,eye=0,smile=.4);c.restore()
def s6(c,t):
    g=gs(6)[0];u=t-ST[6];k=g["t"]+g["d"]*.55;paint(c,shop(),z=1.1,cy=1200);q=ease((t-k)/.3);zoom(c,1+.02*u+.05*q,540,1100);glow(c,540,1100,700,"#ffd98a",.4)
    if q>0:rays(c,540,1130,t,.16*q)
    person(c,545,1330,1.35,1,KAKA,arms=(10,20,10,20),smile=.8,look=(-.3,.2),head=3*sin(t*3));table(c,540,1330,560,170);machine(c,540,1324,1.25,t,0,1-q)
    sn,_=person(c,185,1450,1.65,1,SON,arms=(lerp(20,60,ease((u-.2)/.3)),lerp(40,92,ease((u-.2)/.3)),10,20),smile=.8,look=(.9,-.1),open_=talk(g,t,.05)*.8);notes(c,sn[0]+20,sn[1]-6,1.15,-8)
    person(c,885,1450,1.5,-1,MAA,arms=(46,150,40,144),smile=lerp(-.3,.9,q),brow=-.9,look=(.8,.2),tear=(t*.55)%1,head=4)
    if q>0:
        c.save();c.translate(560,400);c.rotate(R(-7));c.scale(lerp(1.7,1,q),lerp(1.7,1,q));rr(c,-250,-95,500,190,26);col(c,"#c8322f",q);c.fill();c.set_line_width(8);col(c,"#ffffff",q);rr(c,-234,-79,468,158,18);c.stroke();text(c,["घर","चलेगी!"],0,24,112,480,a=q,stroke=0);c.restore()
def s7(c,t):
    a,b=gs(7);k=b["t"]-.12
    if t<k:
        u=t-ST[7];grad(c,0,0,0,H,[(0,"#c9764a"),(.6,"#f2bd78"),(.61,"#8a5a38"),(1,"#5e3924")]);c.paint();glow(c,540,850,800,"#ffe2a0",.6);on=ease((u-.35)/.4);zoom(c,1+.04*u,480,900)
        machine(c,500,1270,2.3,t+0,on,0,"#d9688a")
        # her hands guide the cloth
        for x,k_ in((120,"sk2"),(200,"skin")):
            c.set_line_cap(1);c.set_line_width(74);col(c,MAA["sh2"]);c.move_to(x-230,1420);c.line_to(x-90,1270);c.stroke();c.set_line_width(56);col(c,MAA[k_]);c.move_to(x-90,1270);c.line_to(x+4*sin(t*9)*on,1165);c.stroke();col(c,"#ffd23f");c.set_line_width(10);c.move_to(x-92,1222);c.line_to(x-44,1262);c.stroke()
        for i in range(3):
            p=(t*.7+i/3)%1;text(c,["टक","टक"][i%2:i%2+1],240+i*290,560-120*p,96,260,a=on*sin(pi*p),fg="#ffffff",stroke=9)
    else:
        u=t-k;paint(c,home("eve"),z=1.05,cy=1200);rays(c,540,980,t,.10);zoom(c,1+.03*u,540,1080);lamp(c,890,1268,.95,t);table(c,620,1275,620,170);lamp(c,870,1268,.95,t);machine(c,590,1268,1.2,t,1 if u<.7 else 0,0,"#d9688a")
        l=ease((u-.7)/.3);person(c,885,1440,1.62,-1,SON,arms=(20,40,10,20),smile=1,look=(.8,0),eye=1 if u%1.5<1.35 else 0)
        col(c,"#6b4229");rr(c,205,1268,150,24,8);c.fill();c.rectangle(220,1290,18,140);c.rectangle(323,1290,18,140);c.fill()
        person(c,290,1400,1.55,1,MAA,**dict(SIT,hip=95,legs=(80,0,72,-4)),arms=(lerp(56,40,l),lerp(84,120,l),52,80),smile=1,brow=-.3,look=(.8,.4*(1-l)),head=lerp(8,-8+4*sin(t*9),l),open_=.9*l*(.7+.3*abs(sin(t*9))),eye=0 if l>.5 and u%2<1.6 else 1,lean=lerp(6,-3,l))
        for i in range(3):heart(c,430+i*110,900-90*((u*.6+i*.3)%1),1.0*l*sin(pi*((u*.6+i*.3)%1)),1)
def heart(c,x,y,s,a,k="#e8483f"):
    if s<=0:return
    c.save();c.translate(x,y);c.scale(s,s);c.move_to(0,30);c.curve_to(-50,-5,-30,-42,0,-16);c.curve_to(30,-42,50,-5,0,30);col(c,k,a);c.fill_preserve();c.set_line_width(4);col(c,"#ffffff");c.stroke();c.restore()
def s8(c,t):
    g=gs(8)[0];u=t-ST[8];paint(c,home("eve"),z=1.05+.02*u,cy=1200);c.save();c.rectangle(0,0,W,H);col(c,"#2a1230",.55);c.fill();c.restore();glow(c,540,1150,600,"#ffcf7a",.55)
    table(c,540,1290,440,150);machine(c,530,1284,1.05,t,.5);person(c,190,1440,1.35,1,SON,smile=.9,look=(.7,0),arms=(10,18,40,70));person(c,890,1440,1.3,-1,MAA,smile=.9,look=(.7,0),arms=(10,18,40,70))
    w=g["text"].replace("।","").replace(",","").split();L=[len(x)+1.5 for x in w];q=(t-g["t"]+.1)/g["d"]*sum(L);rows=[(w[:3],124),(w[3:6],142),(w[6:],150)];i=0;ac=0
    for r_,(ws,sz) in enumerate(rows):
        a=clamp((q-ac)/4);ac+=sum(L[i:i+len(ws)]);i+=len(ws);text(c,ws,540,(330,500,670)[r_]+26*(1-ease(a)),sz,1040,a=ease(a),fg="#ffd23f" if r_==1 else "#ffffff",stroke=11)
def s9(c,t):
    u=t-ST[9];paint(c,bg("dusk",townon=False));glow(c,540,640,620,"#ffcf8a",.5)
    e=ease(u/.45);logo(c,540,620,.56*(.75+.25*e),t*1.5);c.set_line_width(12);col(c,"#fff2c4");circ(c,540,620,280*(.75+.25*e));c.stroke()
    text(c,"कहानी से हौसला",540,1035,118,1040,a=e,stroke=12);text(c,"हर शाम एक नई कहानी",540,1165,62,1000,a=ease((u-.3)/.4),fg="#ffe9a8",stroke=7)
SC={i:globals()[f"s{i}"] for i in range(1,10)}
def frame(sc,t,surf=None):
    s=surf or C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);c.save();SC[sc](c,t);c.restore()
    subs(c,t,1415 if sc!=9 else 1370);s.flush();return s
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
