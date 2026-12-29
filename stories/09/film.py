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
# ---- story 09: छोड़ इसे, रजाई! (running shoe, quilt, old calendar)
INK="#22161c";SKIN="#b97a50";SK2="#a3683f"
MAN=dict(shirt="#2f8fd0",sh2="#2272aa",pants="#2f8fd0",skin=SKIN,sk2=SK2,hair="#1f1518",shoe=SKIN,stripe="#ffffff",mus=True)
def u(t,sc):return (t-ST[sc])/(EN[sc]-ST[sc])
def blink(t,o=0):return (t+o)%2.3<.11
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
def lines(c,x,y,r0,t,k="#ffffff",a=.35,n=18):
    col(c,k,a);r=random.Random(int(t*12))
    for i in range(n):
        q=2*pi*i/n+r.uniform(-.06,.06);d=.035;R0=r0+r.uniform(0,90);poly(c,[(x+R0*cos(q),y+R0*sin(q)),(x+1500*cos(q-d),y+1500*sin(q-d)),(x+1500*cos(q+d),y+1500*sin(q+d))]);c.fill()

def room():
    if "room" in BG:return BG["room"]
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s)
    grad(c,0,0,0,1300,[(0,"#ffcf7d"),(.6,"#ff9d6c"),(1,"#e9775f")]);c.paint()
    for i in range(0,12):
        for j in range(0,13):
            x,y=i*110+(j%2)*55-40,j*105+20;col(c,"#ffffff",.13);circ(c,x,y,9);c.fill()
            for q in range(5):circ(c,x+19*cos(q*1.257),y+19*sin(q*1.257),7);c.fill()
    col(c,"#7a3a4a");c.rectangle(0,1235,W,30);c.fill();grad(c,0,1265,0,H,[(0,"#6a3550"),(1,"#35182f")]);c.rectangle(0,1265,W,H);c.fill()
    c.save();c.translate(540,1500);c.scale(1,.3);circ(c,0,0,620);c.restore();col(c,"#2fa58f",.55);c.fill()
    BG["room"]=s;return s
def bed(c):
    col(c,INK);rr(c,-60,700,150,640,40);c.fill();col(c,"#8a4b2a");rr(c,-60,712,138,616,34);c.fill();col(c,"#a9643a");rr(c,-60,740,110,150,24);c.fill()
    col(c,INK);rr(c,-60,1120,960,175,36);c.fill();col(c,"#fff4e0");rr(c,-60,1132,948,80,28);c.fill();col(c,"#8a4b2a");rr(c,-60,1205,948,78,20);c.fill()
    col(c,INK);rr(c,55,1010,270,140,60);c.fill();col(c,"#ffffff");rr(c,67,1022,246,116,50);c.fill()
QC=["#7b3fb8","#e23e78","#3f51c9","#ff8f3c","#9a55d6","#c92f6a"]
def patches(c,x0,y0,x1,y1,sz=92):
    j=0;y=y0
    while y<y1:
        i=0;x=x0
        while x<x1:
            col(c,QC[(i*2+j*3+i*j)%6]);c.rectangle(x,y,sz+1,sz+1);c.fill()
            c.set_line_width(4);col(c,"#ffffff",.42);c.set_dash([12,9]);c.rectangle(x+9,y+9,sz-18,sz-18);c.stroke();c.set_dash([])
            if (i+j)%2==0:col(c,"#ffe27a",.8);circ(c,x+sz/2,y+sz/2,9);c.fill()
            x+=sz;i+=1
        y+=sz;j+=1
def quilt(c,x,y,s,t,hands=None,wob=1,**f):
    """origin = bottom centre, about 700 wide, 600 high"""
    c.save();c.translate(x,y);c.scale(s,s);a=8*sin(t*5)*wob
    def shape():
        c.new_path();c.move_to(-340,0);c.curve_to(-400,-180,-330-a,-330,-290,-430);c.curve_to(-250-a,-590,-90,-615+a,0,-600+a);c.curve_to(110,-620+a,250+a,-590,290,-430);c.curve_to(330+a,-330,400,-180,340,0);c.close_path()
    shape();c.set_line_join(1);col(c,INK);c.set_line_width(24);c.stroke();shape();c.save();c.clip();c.save();c.rotate(-.09);patches(c,-460,-700,460,120);c.restore()
    grad(c,-380,0,380,0,[(0,"#ffffff"),(1,"#ffffff")]);c.new_path()
    for i in(-1,1):
        g=C.LinearGradient(i*380,0,i*220,0);g.add_color_stop_rgba(0,*rgb("#24104a",.5));g.add_color_stop_rgba(1,*rgb("#24104a",0));c.set_source(g);c.paint()
    c.save();c.translate(0,-385);c.scale(1,.72);circ(c,0,0,205);c.restore();col(c,"#f6d6ff");c.fill();c.restore()
    c.new_path();shape();c.set_line_width(12);col(c,"#ffe27a");c.stroke()
    face(c,0,-405,1.3,gap=62,**f);c.restore()
def shoe(c,x,y,s,t,d=1,rot=0,hands=None,dust=False,leg=None,squash=0,armk="#d8ff5a",**f):
    """origin = sole centre, toe to the right when d=1. hands: two points in local units"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*d*(1+squash*.5),s*(1-squash))
    if leg:leg(c)
    def up():
        c.new_path();c.move_to(-250,-50);c.curve_to(-285,-170,-265,-290,-245,-385);c.curve_to(-235,-420,-60,-415,-50,-380);c.curve_to(-20,-320,60,-290,130,-272);c.curve_to(250,-245,300,-160,285,-50);c.close_path()
    c.set_line_join(1);up();col(c,INK);c.set_line_width(24);c.stroke();up();grad(c,0,-400,0,-40,[(0,"#c9f542"),(1,"#5fbf2a")]);c.fill()
    up();c.save();c.clip();col(c,"#ff4f7b");poly(c,[(-300,-430),(-190,-430),(-215,-40),(-300,-40)]);c.fill();c.save();c.translate(290,-40);c.scale(1,.95);circ(c,0,0,95);c.restore();col(c,"#ffffff",.92);c.fill();c.restore();c.new_path()
    c.save();c.translate(-148,-394);c.scale(1,.2);circ(c,0,0,93);c.restore();col(c,"#3a1c40");c.fill()
    c.set_line_cap(1)
    for i in range(3):
        a,b=-22+i*62,-345+i*27;c.set_line_width(24);col(c,INK);c.move_to(a,b);c.line_to(a+52,b-32);c.stroke();c.set_line_width(13);col(c,"#ffffff");c.move_to(a,b);c.line_to(a+52,b-32);c.stroke()
    rr(c,-288,-72,592,84,38);col(c,INK);c.fill();rr(c,-277,-61,570,62,30);col(c,"#ffffff");c.fill()
    col(c,"#ff4f7b");rr(c,-262,-25,540,15,7);c.fill()
    for i in range(9):col(c,INK);c.rectangle(-240+i*60,0,24,14);c.fill()
    if dust:
        r=random.Random(8)
        for i in range(60):col(c,"#a08a86",.6);circ(c,r.uniform(-240,240),r.uniform(-250,-20),r.uniform(3,9));c.fill()
    lk=f.pop("look",(0,0));face(c,20,-190,1.12,gap=52,look=(lk[0]*d,lk[1]),**f)
    if hands:
        for (sx,sy),(hx,hy) in zip(((-190,-150),(225,-170)),hands):noodle(c,sx,sy,(sx+hx)/2+(35 if sx>0 else -35),(sy+hy)/2+30,hx,hy,armk)
    c.restore()
def samosa(c,x,y,s,t=0,steam=True,rot=0,bite=False):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(rot);c.set_line_join(1)
    c.new_path();c.move_to(0,-95);c.curve_to(30,-60,85,30,95,60);c.curve_to(40,82,-40,82,-95,60);c.curve_to(-85,30,-30,-60,0,-95);c.close_path();col(c,INK);c.set_line_width(16);c.stroke_preserve();grad(c,-90,-90,90,70,[(0,"#ffcf6b"),(.6,"#e8962f"),(1,"#b8621a")]);c.fill()
    c.set_line_width(7);col(c,"#a8571a",.8);c.move_to(0,-80);c.curve_to(10,-30,-5,20,-30,66);c.stroke()
    for i in range(7):c.move_to(-78+i*26,50);c.line_to(-70+i*26,68)
    c.stroke();col(c,"#fff2c0",.7);circ(c,-30,5,8);c.fill();circ(c,38,22,6);c.fill()
    if steam:
        c.set_line_width(9);c.set_line_cap(1)
        for i in(-1,1):
            q=(t*.8+.5*i)%1;col(c,"#ffffff",.8*sin(pi*q));c.move_to(i*28,-105-q*60)
            for j in range(1,8):c.line_to(i*28+12*sin(j*.9+t*5),-105-q*60-j*11)
            c.stroke()
    c.restore()
def zzz(c,x,y,t):
    c.set_line_cap(1);c.set_line_join(1)
    for i in range(3):
        q=(t*.5+i/3)%1;z=18+34*q;a=x+60*q+12*sin(t*3+i);b=y-220*q
        for w,k in((20,INK),(10,"#ffffff")):c.set_line_width(w);col(c,k,sin(pi*q));c.move_to(a,b);c.line_to(a+z,b);c.line_to(a,b+z);c.line_to(a+z,b+z);c.stroke()
def sweat(c,x,y,t,s=1):
    for i in range(4):
        q=(t*1.8+i/4)%1;a=-pi*(.15+.7*i/3);X=x+cos(a)*(90+130*q)*s;Y=y+sin(a)*(90+110*q)*s+80*q*q;col(c,"#ffffff",1-q);circ(c,X,Y,(16-6*q)*s);c.fill()
def hand(c,x,y,s=1):
    col(c,INK);circ(c,x,y,42*s);c.fill();col(c,"#ffe27a");circ(c,x,y,33*s);c.fill()
def qarm(c,x0,y0,bx,by,x,y,w=52):
    c.set_line_cap(1)
    for o,k in((20,INK),(0,"#7b3fb8")):c.set_line_width(w+o);col(c,k);c.move_to(x0,y0);c.curve_to(bx,by,bx,by,x,y);c.stroke()
    hand(c,x,y,1.15)
def tug(c,t,eat=False):
    """quilt and shoe pull the sleeping man in two directions"""
    j=22*sin(t*9);paint(c,room());window(c,905,640,t,.85);bed(c)
    quilt(c,500-12*sin(t*9),1150,1.02,t,mood=-.4,brow=.9,look=(.9,.5),talk=lip(t,"R") or .22,blink=False)
    c.save();c.translate(905+j,1100);c.rotate(-pi/2);person(c,0,0,2.05,1,MAN,legs=(4+6*sin(t*9),0,-6,4),arms=(8,10,-8,-4),eye=1 if eat else 0,look=(.6,-.5),smile=1,open_=.25+.2*sin(t*3),head=6*sin(t*9));c.restore()
    c.save();c.new_path();c.move_to(345+j*.5,1190);c.curve_to(320+j,1100,330+j,985,400+j,975);c.curve_to(540,955,640,1010,745+j,1000);c.curve_to(790+j,1040,790+j,1140,775+j*.5,1190);c.close_path();col(c,INK);c.set_line_width(24);c.stroke_preserve();c.save();c.clip();patches(c,280,950,860,1200,80);c.restore();c.new_path()
    c.move_to(360+j*.5,1185);c.curve_to(332+j,1100,342+j,995,405+j,985);c.set_line_width(12);col(c,"#ffe27a");c.stroke();c.restore()
    qarm(c,215,900,150,1000,395+j,1050,40);qarm(c,785,880,870,930,700+j,1040,40)
    foot=(812+j,1080)
    sx,sy,ss=790+j*.6,1425,.98
    shoe(c,sx,sy,ss,t,d=-1,rot=.10+.05*sin(t*9),hands=[(-55,-395),(95,-392)] ,mood=-.6,brow=1,look=(-.7,-.7),talk=lip(t,"J"))
    sweat(c,860,1060,t,.9)
def s1(c,t):
    p=t/EN[1];c.save();zoom(c,1+.09*ease(p),600,1080);tug(c,t);c.restore();text(c,"छोड़ इसे!",540,400,190,1000,fg="#ffd23f",stroke=20)
def cuddle(c,t,eat=False,**f):
    quilt(c,540,1285,1.42,t,**f)
    c.save();c.rectangle(0,0,W,1400);c.clip();c.new_path();person(c,540,1858,2.1,1,MAN,arms=(-10,6,20,10) if not eat else (20,10,-20,-10),eye=0 if not eat else 1,look=(0,.2),smile=1,open_=.15+.15*sin(t*3) if not eat else .2+.35*abs(sin(t*9)),head=5*sin(t*2.4));c.restore()
    # folded edge of the quilt over his chest
    c.save();c.translate(0,42);c.new_path();c.move_to(110,1420);c.curve_to(160,1235,360,1215,540,1235);c.curve_to(720,1215,920,1235,970,1420);c.close_path();col(c,INK);c.set_line_width(26);c.stroke_preserve();c.clip();patches(c,60,1180,1020,1430,104);c.restore();c.save();c.translate(0,42);c.new_path();c.set_line_width(14);col(c,"#ffe27a");c.move_to(125,1400);c.curve_to(170,1240,360,1222,540,1242);c.curve_to(720,1222,910,1240,955,1400);c.stroke();c.restore()
def s2(c,t):
    p=u(t,2);e=t-ST[2];c.save();zoom(c,1.0+.1*ease(p),540,850);paint(c,room());window(c,900,430,t,1.1)
    c.save();c.translate(540,0);c.scale(1+.02*sin(t*8),1);c.translate(-540,0)
    cuddle(c,t,mood=.2,brow=.8,look=(.8*sin(e*4),.1),talk=lip(t,"R"),blink=blink(t));qarm(c,190,1080,170,1330,410,1300);qarm(c,890,1080,910,1330,670,1300);c.restore()
    for i in range(7):
        q=(t*1.1+i/7)%1;y=250+i*75;col(c,"#ffffff",.6*sin(pi*q));c.set_line_width(9);c.set_line_cap(1);x=1100-q*700;c.move_to(x,y);c.curve_to(x+60,y-30,x+120,y+30,x+190,y);c.stroke()
    c.restore();zzz(c,760,1010,t)
def s3(c,t):
    p=u(t,3);e=t-ST[3];c.save();zoom(c,1.02+.1*ease(p),540,1000)
    grad(c,0,0,0,H,[(0,"#1b1440"),(.6,"#3a2468"),(1,"#150d30")]);c.paint();o=ease((e-.1)/.3)
    # planks of the bed above and light through the open lid
    for i in range(6):col(c,"#0f0a28",.75);c.rectangle(0,i*62-20,W,44);c.fill()
    col(c,"#fff3b8",.22*o);poly(c,[(620,-50),(1000,-50),(980,1340),(110,1340)]);c.fill()
    col(c,INK);rr(c,95,850,890,500,20);c.fill();col(c,"#7a4d2f");rr(c,110,865,860,470,14);c.fill()
    hop=26*abs(sin(e*7));cough=ease((e-.3)/.2)
    shoe(c,540,1215-hop,1.42,t,d=1,dust=True,mood=-1,brow=-1,look=(0,-.3),talk=lip(t,"J"),tear=(t*.9)%1+.01,rot=.03*sin(t*20))
    # box front
    col(c,INK);rr(c,80,1130,920,330,20);c.fill();grad(c,0,1140,0,1450,[(0,"#ff9a4a"),(1,"#d8622a")]);rr(c,93,1143,894,304,14);c.fill();col(c,"#fff4e0");rr(c,330,1185,420,130,16);c.fill();text(c,"जनवरी 2026",540,1262,64,420,stroke=0,fg="#b23a0a")
    # lid
    c.save();c.translate(95,900);c.rotate(-.12-1.1*o);col(c,INK);rr(c,0,-90,900,96,16);c.fill();col(c,"#ffb066");rr(c,12,-78,876,72,12);c.fill();c.restore()
    r=random.Random(6)
    for i in range(34):
        q=(e*.55+r.random())%1;col(c,"#d8c8c0",.55*(1-q)*cough);circ(c,r.uniform(130,950),1120-q*800,r.uniform(5,24));c.fill()
    c.restore()
def calendar(c,x,y,s,t,rot=0,year="2026",**f):
    """origin = nail"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.set_line_width(8);col(c,INK);c.move_to(-110,120);c.line_to(0,0);c.line_to(110,120);c.stroke();circ(c,0,0,17);c.fill()
    for i in range(3):col(c,INK);rr(c,-262+i*9,130+i*13,524,700,18);c.fill();col(c,("#d9cdb8","#ece2cf","#fffaf0")[i]);rr(c,-252+i*9,140+i*13,504,680,12);c.fill()
    col(c,"#d8343f");rr(c,-234,166,504,150,12);c.fill();text(c,year,18,250,125,500,stroke=0,fg="#ffffff")
    for i in range(9):col(c,INK);circ(c,-205+i*56,170,12);c.fill()
    return
def s4(c,t):
    p=u(t,4);e=t-ST[4];c.save();zoom(c,1+.09*ease(p),540,800);paint(c,room());rot=.075*sin(e*5)
    # the new calendar waits beside him
    pk=ease((e-1.0)/.4);c.save();calendar(c,lerp(1330,925,pk),600,.56,t,rot=-.06,year="2027");face(c,18,520,1.7,mood=1,brow=-.2,look=(-1,0));c.restore();c.restore()
    for i in range(6):
        q=(t*.42+i/6)%1;c.save();c.translate(90+i*180+60*sin(q*7+i),500+q*1000);c.rotate(sin(q*8+i));col(c,INK,.9);rr(c,-48,-56,96,112,8);c.fill();col(c,"#fffaf0");rr(c,-41,-49,82,98,6);c.fill();col(c,"#d8343f");c.rectangle(-41,-49,82,24);c.fill();col(c,"#8d8370");[c.rectangle(-28,-12+k*18,56,6) for k in range(3)];c.fill();c.restore()
    calendar(c,405,330,1.18,t,rot=rot)
    noodle(c,-235,560,-400,620,-330+20*sin(t*8),770,"#d8343f",22);noodle(c,268,560,420,600,300,395+18*sin(t*11),"#d8343f",22)
    face(c,18,470,1.75,mood=-1,brow=-1,look=(.7*pk,.1),talk=lip(t,"C"),tear=(t*.8)%1+.01)
    text(c,"31 दिसंबर",18,735,88,480,stroke=0,fg="#d8343f");c.restore()
    c.restore()
def cuff(c,x,y,k="#2f8fd0",w=150,top=-1500):
    """trouser leg above a shoe, in shoe units"""
    col(c,INK);c.rectangle(x-w/2+8,y-130,w-16,200);c.fill();col(c,SKIN);c.rectangle(x-w/2+18,y-130,w-36,200);c.fill()
    col(c,INK);poly(c,[(x-w/2-22,y-90),(x+w/2+22,y-90),(x+w/2+60,top),(x-w/2-60,top)]);c.fill();col(c,k);poly(c,[(x-w/2-10,y-102),(x+w/2+10,y-102),(x+w/2+48,top),(x-w/2-48,top)]);c.fill();col(c,"#ffffff",.85);poly(c,[(x-w/2-10,y-150),(x+w/2+10,y-150),(x+w/2+12,y-172),(x-w/2-12,y-172)]);c.fill()
def s5(c,t):
    e=t-ST[5]
    if e<1.0:
        c.save();zoom(c,1+.06*e,540,900);paint(c,room());window(c,905,560,t,.95);bed(c);g=ease(e/.3)
        quilt(c,lerp(480,700,g),1230,.8,t,wob=2,mood=-1,brow=-1,look=(-1,-.5),talk=.6)
        c.save();c.rectangle(0,0,W,1200);c.clip();c.new_path();person(c,330,lerp(1600,1440,g),2.4,1,MAN,arms=(-150+8*sin(t*9),-172,150+8*sin(t*9),172),eye=1.15,look=(.6,-.2),smile=1,open_=.7,brow=-.6);c.restore()
        c.save();rr(c,-60,1150,780,150,30);c.clip();patches(c,-60,1130,800,1330);c.restore();c.new_path();c.set_line_width(14);col(c,"#ffe27a");c.move_to(-60,1150);c.line_to(715,1150);c.stroke()
        shoe(c,810,1345,.8,t,d=-1,squash=.05*sin(t*18),hands=[(-330,-420+20*sin(t*20)),(330,-420-20*sin(t*20))],mood=1,brow=-.6,look=(-.8,-.8),talk=lip(t,"J"));c.restore()
    else:
        k=e-1.0;c.save();zoom(c,1.02+.08*k,540,1000);paint(c,room());rays(c,560,1000,t*4,.22);d=ease(k/.28);sq=.13*max(0,1-abs(k-.33)/.12)
        shadow(c,540,1345,430)
        shoe(c,540,1340,1.5,t,squash=sq,leg=lambda c:cuff(c,-148,lerp(-1000,-330,d)),hands=[(-330,-480+14*sin(t*18)),(345,-430-14*sin(t*18))],mood=1,brow=-.05,look=(0,-.8),talk=max(lip(t,"J"),.35));c.restore()
def s6(c,t):
    e=t-ST[6];p=u(t,6);c.save();zoom(c,1.02+.05*p,540,1000);b=bg("gold",w=2400,townon=True);paint(c,b,x=-(e*420)%1200-1200)
    col(c,"#6b5a78");c.rectangle(-100,1240,1300,800);c.fill();col(c,"#fff4e0");c.rectangle(-100,1240,1300,16);c.fill()
    for i in range(5):x=(i*330-e*1500)%1650-300;col(c,"#ffe27a");poly(c,[(x,1400),(x+170,1400),(x+140,1430),(x-30,1430)]);c.fill()
    for i in range(12):
        q=(t*2+i*.37)%1;col(c,"#ffffff",.5);rr(c,1150-q*1500,320+i*73,190,8,4);c.fill()
    ph=e*2*pi*2.0
    for k,sc_ in((pi,.92),(0,1.12)):
        a=ph+k;x=560+250*cos(a);y=1330-190*max(0,sin(a))-(30 if k else 0);rot=.38*max(0,sin(a+.9))*1.0-.12*cos(a)
        ax,ay=x-148*sc_*cos(rot),y-340*sc_
        hx,hy=540,150;kx,ky=(ax+hx)/2+150,(ay+hy)/2+30;c.set_line_join(1);c.set_line_cap(1)
        kk="#2272aa" if k else "#2f8fd0"
        for o,q in((24,INK),(0,kk)):col(c,q);c.set_line_width(180*sc_+o);c.move_to(hx,hy-300);c.line_to(kx,ky);c.line_to(lerp(kx,ax,.8),lerp(ky,ay,.8));c.stroke()
        c.set_line_cap(0);col(c,INK);c.set_line_width(135*sc_);c.move_to(lerp(kx,ax,.88),lerp(ky,ay,.88));c.line_to(ax,ay+50);c.stroke();col(c,SKIN);c.set_line_width(112*sc_);c.move_to(lerp(kx,ax,.86),lerp(ky,ay,.86));c.line_to(ax,ay+50);c.stroke()
        shoe(c,x,y,sc_,t,rot=rot,mood=1,brow=-.05,look=(.8,-.1),talk=max(lip(t,"J"),.4) if not k else .4,squash=0)
    c.restore()
def s7(c,t):
    e=t-ST[7];p=u(t,7);z=1.22-.2*ease(e/.25)+.05*p;c.save();zoom(c,z,480,1000);paint(c,bg("gold"));col(c,"#6b5a78");c.rectangle(-100,1240,1300,800);c.fill()
    # stall
    col(c,INK);c.rectangle(505,330,22,900);c.rectangle(1045,330,22,900);c.fill()
    for i in range(6):
        x=455+i*110;col(c,"#ffffff" if i%2 else "#e8343f");c.rectangle(x,330,111,150);c.fill();c.new_sub_path();c.arc(x+55,480,55.5,0,pi);c.fill()
    col(c,INK);rr(c,445,215,700,125,20);c.fill();col(c,"#ffd23f");rr(c,457,227,700,101,14);c.fill();text(c,"गरम समोसे",785,290,84,640,stroke=0,fg="#b21f2d")
    for r_ in range(4):
        for i in range(5-r_):samosa(c,600+i*110+r_*55,850-r_*78,.68,t+i,steam=r_==3 or (r_==2 and i==0))
    col(c,INK);rr(c,470,895,700,345,16);c.fill();col(c,"#2f9a78");rr(c,482,907,700,321,10);c.fill();col(c,"#ffe27a");c.rectangle(482,935,700,22);c.fill()
    for i in range(6):col(c,"#247a5f");rr(c,505+i*105,985,85,220,10);c.fill()
    shadow(c,430,1335,420)
    shoe(c,430,1325,1.25,t,leg=lambda c:cuff(c,-148,-330),mood=-1,brow=-.9 if e<.9 else .9,look=(.7,-.9),talk=max(lip(t,"J"),.55 if e<.25 else 0),squash=.04*sin(t*22),hands=[(-300,-150),(330,-330+15*sin(t*14))] )
    # his hand with a samosa comes down from the left
    g=ease((e-.35)/.3);X,Y=560,lerp(150,640,g)+10*sin(t*6);c.set_line_cap(1)
    for o,k in((24,INK),(0,"#2f8fd0")):c.set_line_width(120+o);col(c,k);c.move_to(300,-120);c.line_to(X-75,Y-190);c.stroke()
    for o,k in((22,INK),(0,SKIN)):c.set_line_width(74+o);col(c,k);c.move_to(X-62,Y-150);c.line_to(X-22,Y-95);c.stroke()
    samosa(c,X,Y,1.35,t)
    for o,k in((16,INK),(0,SKIN)):
        for dx in(-34,0,34):c.set_line_width(30+o);col(c,k);c.move_to(X+dx*.7-10,Y-110);c.line_to(X+dx,Y-62+abs(dx)*.4);c.stroke()
    c.restore()
def s8(c,t):
    p=u(t,8);c.save();zoom(c,1.0+.08*ease(p),540,900);paint(c,room());window(c,900,430,t,1.1)
    cuddle(c,t,eat=True,mood=1,brow=0,look=(0,.7),talk=lip(t,"R"),blink=blink(t,.6))
    qarm(c,190,1080,170,1330,400,1290);sx,sy=745,1200-45*abs(sin(t*4.5))
    c.set_line_cap(1)
    for o,k in((22,INK),(0,"#2f8fd0")):c.set_line_width(88+o);col(c,k);c.move_to(790,1330);c.line_to(sx+45,sy+110);c.stroke()
    samosa(c,sx,sy,.95,t,rot=-.3)
    for o,k in((16,INK),(0,SKIN)):c.set_line_width(66+o);col(c,k);c.move_to(sx+40,sy+82);c.line_to(sx+24,sy+62);c.stroke()
    qarm(c,890,1080,960,1330,850,1310);c.restore()
def s9(c,t):
    p=u(t,9);c.save();zoom(c,1.1-.1*ease(p),600,1080);tug(c,t);c.restore()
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
