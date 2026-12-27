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

def table(c,x,y,w,h=170,k="#8a5a38",k2="#6b4229"):
    col(c,k2);c.rectangle(x-w/2+22,y,26,h);c.rectangle(x+w/2-48,y,26,h);c.rectangle(x-w/2+30,y+20,w-60,26);c.fill();col(c,k);rr(c,x-w/2,y-8,w,34,8);c.fill()
def lamp(c,x,y,s,t):
    glow(c,x,y-60*s,520*s,"#ffc05a",.55+.05*sin(t*9));c.save();c.translate(x,y);c.scale(s,s);c.set_line_width(6);col(c,"#7a5a34");c.new_sub_path();c.arc(0,-120,34,pi,0);c.stroke();col(c,"#b5853f");rr(c,-34,-28,68,28,6);c.fill();rr(c,-26,-126,52,14,5);c.fill();col(c,"#fff0c0",.55);rr(c,-28,-114,56,88,22);c.fill();h=44+5*sin(t*11);c.move_to(-12,-34);c.curve_to(-16,-54,-2,-60,2*sin(t*7),-34-h);c.curve_to(6,-60,16,-54,12,-34);c.close_path();col(c,"#ff9a2e");c.fill();c.restore()
def walk(t,f=7,a=20):return dict(legs=(a*sin(t*f),a*sin(t*f)-10*max(0,cos(t*f)),-a*sin(t*f),-a*sin(t*f)-10*max(0,-cos(t*f))),bob=-4*abs(cos(t*f)))
def talk(g,t,f=0,e=1):return (.15+.5*abs(sin(t*10)))*(g["t"]+g["d"]*f<t<g["t"]+g["d"]*e)
def heart(c,x,y,s,a,k="#e8483f"):
    if s<=0:return
    c.save();c.translate(x,y);c.scale(s,s);c.move_to(0,30);c.curve_to(-50,-5,-30,-42,0,-16);c.curve_to(30,-42,50,-5,0,30);col(c,k,a);c.fill_preserve();c.set_line_width(4);col(c,"#ffffff");c.stroke();c.restore()
DADI=dict(BOY,shirt="#e9eef2",sh2="#c4d0da",pants="#c4d0da",border="#b5304a",pallu="#8fc3d6",skin="#bd8259",sk2="#a86e48",hair="#eceaf0",shoe="#5b3427",lady=True)
RAVI=dict(BOY,shirt="#c0392f",sh2="#962a24",stripe="#f2e2c4",pants="#2c3350",skin="#c98d60",sk2="#b3784e",hair="#1f1720",shoe="#e9e4da",scarf="#e6b13c",scarf2="#b9862a")
RAVH=dict(RAVI,shirt="#3f8f86",sh2="#2f6e67",scarf=None)
def clock(c,x,y,s,hm=(10,50),al=None,ring=0,t=0,rot=0):
    """old twin-bell alarm clock, centre at x,y; al = angle in hours of the red alarm hand"""
    c.save();c.translate(x+ring*7*sin(t*70),y);c.rotate(R(rot+ring*5*sin(t*61)));c.scale(s,s)
    c.set_line_cap(1);c.set_line_width(20);col(c,"#8a5a24");c.move_to(-62,92);c.line_to(-86,128);c.move_to(62,92);c.line_to(86,128);c.stroke()
    c.set_line_width(10);col(c,"#8a5a24");c.new_sub_path();c.arc(0,-118,38,pi,0);c.stroke()
    for m in(-1,1):
        c.save();c.translate(m*66,-104);c.rotate(m*.55);c.new_sub_path();c.arc(0,8,44,pi,0);c.close_path();col(c,"#e2a83c");c.fill();c.set_line_width(6);col(c,"#fff0bd",.8);c.new_sub_path();c.arc(0,8,32,pi*1.15,pi*1.5);c.stroke();c.restore()
    c.set_line_width(8);col(c,"#6b4320");c.move_to(0,-104);c.line_to(ring*14*sin(t*70),-140);c.stroke();circ(c,ring*14*sin(t*70),-142,11);c.fill()
    col(c,"#1f7f7a");circ(c,0,0,118);c.fill();col(c,"#15605d");c.new_sub_path();c.arc(0,0,118,.2,pi-.2);c.close_path();c.fill();col(c,"#e2a83c");circ(c,0,0,100);c.fill();col(c,"#fdf6e2");circ(c,0,0,90);c.fill()
    c.set_line_width(6);col(c,"#3a2c28")
    for i in range(12):
        a=i*pi/6;r=70 if i%3==0 else 77;c.move_to(r*sin(a),-r*cos(a));c.line_to(84*sin(a),-84*cos(a))
    c.stroke()
    if al is not None:
        a=al*pi/6;c.set_line_width(7);col(c,"#e0342c");c.move_to(0,0);c.line_to(58*sin(a),-58*cos(a));c.stroke();circ(c,58*sin(a),-58*cos(a),8);c.fill()
    h=(hm[0]%12+hm[1]/60)*pi/6;m=hm[1]*pi/30;col(c,"#2a1f22");c.set_line_width(11);c.move_to(0,0);c.line_to(42*sin(h),-42*cos(h));c.stroke();c.set_line_width(7);c.move_to(0,0);c.line_to(68*sin(m),-68*cos(m));c.stroke();circ(c,0,0,9);c.fill()
    c.restore()
def rings(c,x,y,t,a=1):
    c.set_line_cap(1);c.set_line_width(12);col(c,"#ffd23f",a)
    for m in(-1,1):
        for i in range(3):
            r=190+i*48+8*sin(t*30);q=0 if m>0 else pi;c.new_sub_path();c.arc(x,y,r,q-.38,q+.38);c.stroke()
_R={}
RP={"night":(("#12263f","#23506a"),("#3a3350","#231d38"),("#0b1330","#2d3b78"),"#33506e","#4c3440"),
"warm":(("#2c6470","#6fae9e"),("#9a5a3e","#64362c"),("#141a44","#4a4a92"),"#2a5a62","#6e4430"),
"eve":(("#e58f6c","#f9d59a"),("#a6603f","#6f3b2c"),("#5a4a98","#ff9f6a"),"#c4694e","#7a4a30")}
def room(kind):
    if kind in _R:return _R[kind]
    wl,fl,sky,band,wd=RP[kind];s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s)
    grad(c,0,0,0,1200,[(0,wl[0]),(1,wl[1])]);c.paint();col(c,band,.6);c.rectangle(0,1000,W,200);c.fill()
    r=random.Random(3)
    for i in range(12):
        x=i*96+20;col(c,"#ffffff",.10 if kind=="night" else .3);poly(c,[(x+20,985),(x+36,1001),(x+20,1017),(x+4,1001)]);c.fill()
    grad(c,0,1200,0,H,[(0,fl[0]),(1,fl[1])]);c.rectangle(0,1200,W,H);c.fill();col(c,"#000000",.2);c.rectangle(0,1200,W,12);c.fill()
    # round-topped window
    def win():
        c.new_sub_path();c.arc(215,640,125,pi,0);c.line_to(340,900);c.line_to(90,900);c.close_path()
    c.save();win();c.clip();grad(c,0,520,0,900,[(0,sky[0]),(1,sky[1])]);c.paint()
    if kind!="eve":
        col(c,"#fff6d0");circ(c,275,620,30);c.fill();col(c,sky[0]);circ(c,289,611,25);c.fill()
        for _ in range(18):col(c,"#fff6d0",.8);circ(c,r.uniform(95,335),r.uniform(530,840),2.4);c.fill()
    else:glow(c,250,860,170,"#fff0b0",.9);col(c,"#fff0b0");circ(c,250,860,34);c.fill()
    town(c,900,"#1b2146" if kind!="eve" else "#8a4a5a","#ffcf70",6);c.restore()
    win();c.set_line_width(20);col(c,wd);c.stroke();c.set_line_width(9);c.move_to(215,520);c.line_to(215,900);c.move_to(90,720);c.line_to(340,720);c.stroke()
    # brass shelf with jars
    col(c,wd);c.rectangle(420,700,230,16);c.fill()
    for x,k in((455,"#d99a3a"),(525,"#b9c2ca"),(600,"#c9603f")):col(c,k,1 if kind!="night" else .5);rr(c,x-26,636,52,64,12);c.fill();col(c,"#000000",.25);c.rectangle(x-20,630,40,10);c.fill()
    # door frame (leaf is drawn per shot)
    col(c,wd);c.rectangle(712,610,288,600);c.fill()
    s.flush();_R[kind]=s;return s
def door(c,o,out="#1a2048",light=None,k="#a5562f"):
    """doorway inside the room, leaf opens to the right by o 0..1"""
    c.save();c.rectangle(732,630,248,580);c.clip();col(c,out);c.paint();r=random.Random(2)
    for _ in range(12):col(c,"#ffffff",.6);circ(c,r.uniform(735,975),r.uniform(640,900),2.3);c.fill()
    town(c,1120,"#10142f","#ffcf70",4)
    if light:glow(c,856,1000,300,light,.7)
    x=lerp(732,940,o);col(c,k);c.rectangle(x,630,980-x,580);c.fill();col(c,"#000000",.18);w=980-x
    for y in(660,850,1035):rr(c,x+w*.14,y,w*.72,150,6);c.fill()
    col(c,"#ffd23f");circ(c,x+min(24,w*.3),935,10);c.fill();c.restore()
def bed(c,x,y,w):
    """string cot"""
    col(c,"#5d3524")
    for q in(x,x+w-34):rr(c,q,y-26,34,170,10);c.fill()
    col(c,"#8a5232");rr(c,x-10,y,w+20,30,12);c.fill();col(c,"#efe0c0");rr(c,x+20,y-22,w-40,26,8);c.fill()
def sleeper(c,x,y,s,t,k=DADI,up=0,smile=.3):
    """grandmother asleep on her back: head left at about x, mattress at y"""
    b=5*sin(t*1.9)
    col(c,"#ffffff");c.save();c.translate(x-6*s,y-22*s);c.rotate(-.12);rr(c,-105*s,-34*s,200*s,68*s,30*s);c.fill();c.restore()
    c.save();c.translate(x+290*s,y-58*s);c.rotate(-pi/2);person(c,0,0,s,1,k,eye=0,smile=smile,head=8,arms=(6,10,-4,4));c.restore()
    c.move_to(x+92*s,y);c.curve_to(x+80*s,y-100*s,x+110*s,y-142*s-b,x+190*s,y-140*s-b);c.curve_to(x+300*s,y-150*s-b,x+400*s,y-110*s,x+475*s,y-96*s);c.curve_to(x+510*s,y-90*s,x+505*s,y+20*s,x+490*s,y+34*s);c.line_to(x+92*s,y+34*s);c.close_path()
    col(c,"#b8406a");c.fill_preserve();c.save();c.clip()
    for i in range(9):
        for j in range(4):col(c,("#f0b440","#5fb3a8")[(i+j)%2],.9);poly(c,[(x+(110+i*50)*s,y+(-128+j*46)*s),(x+(128+i*50)*s,y+(-110+j*46)*s),(x+(110+i*50)*s,y+(-92+j*46)*s),(x+(92+i*50)*s,y+(-110+j*46)*s)]);c.fill()
    c.restore();c.set_line_width(16*s);c.set_line_cap(1);col(c,"#f3e4c4");c.move_to(x+96*s,y+8*s);c.curve_to(x+82*s,y-100*s,x+110*s,y-138*s-b,x+186*s,y-138*s-b);c.stroke()
def zzz(c,x,y,t):
    c.set_line_cap(1);c.set_line_join(1)
    for i in range(3):
        p=(t*.35+i/3)%1;q=(20+34*p);X=x+130*p+14*sin(t*2+i);Y=y-240*p;c.set_line_width(4+6*p);col(c,"#dff0ff",.95*sin(pi*p));c.move_to(X-q/2,Y-q/2);c.line_to(X+q/2,Y-q/2);c.line_to(X-q/2,Y+q/2);c.line_to(X+q/2,Y+q/2);c.stroke()
def thali(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);c.save();c.scale(1,.3);col(c,"#8f9aa4");circ(c,0,14,128);c.fill();col(c,"#d9e1e6");circ(c,0,0,128);c.fill();col(c,"#b7c2ca");circ(c,0,0,106);c.fill();c.restore()
    for i in range(3):c.save();c.translate(-38,-6-i*8);c.scale(1,.32);col(c,"#e8bf7c");circ(c,0,0,58);c.fill();col(c,"#b97f3f",.7);[(circ(c,dx,dy,8),c.fill()) for dx,dy in((-20,-10),(14,12),(24,-18))];c.restore()
    for dx,k in((48,"#e0932f"),(88,"#7fa84a")):
        col(c,"#aab5bd");c.new_sub_path();c.arc(dx,-16,27,0,pi);c.close_path();c.fill();c.save();c.translate(dx,-16);c.scale(1,.32);col(c,k);circ(c,0,0,26);c.fill();c.restore()
    c.set_line_cap(1)
    for i in range(3):
        p=(t*.6+i*.33)%1;c.set_line_width(9);col(c,"#ffffff",.6*sin(pi*p));X=-40+i*50;Y=-46-p*80;c.move_to(X,Y);c.curve_to(X+14,Y-18,X-14,Y-36,X,Y-56);c.stroke()
    c.restore()
def stool(c,x,y,w):
    col(c,"#6b4229");c.rectangle(x-w/2+14,y+10,18,130);c.rectangle(x+w/2-32,y+10,18,130);c.fill();col(c,"#8f5b39");rr(c,x-w/2,y-6,w,26,8);c.fill()
def chip(c,s,q,x=540,y=300,k="#1d1433"):
    e=ease(q/.25)
    if e<=0:return
    c.save();c.translate(x,y);c.scale(.75+.25*e,.75+.25*e);rr(c,-330,-78,660,156,78);col(c,k,.85*e);c.fill();c.set_line_width(7);col(c,"#ffd23f",e);rr(c,-330,-78,660,156,78);c.stroke();c.restore();text(c,s,x,y+24,100,640,a=e,stroke=0,fg="#ffd23f")
def outside(c,t,early):
    """the house from the lane; lit and waiting, or dark"""
    grad(c,0,0,0,H,[(0,"#0d1438"),(.62,"#33468c"),(.63,"#2a2a52"),(1,"#171631")] if not early else [(0,"#27306e"),(.45,"#8a5a9c"),(.62,"#f0946c"),(.63,"#4a3a62"),(1,"#251f40")]);c.paint();r=random.Random(5)
    for _ in range(60 if not early else 18):col(c,"#ffffff",r.uniform(.3,.9));circ(c,r.random()*W,r.random()*760,r.uniform(1.5,3.5));c.fill()
    if not early:col(c,"#f8f0cc");circ(c,190,560,56);c.fill();col(c,"#152050");circ(c,215,545,48);c.fill()
    town(c,1180,"#1a2352" if not early else "#5a3f74","#ffcf70",9);col(c,"#1c1b3c" if not early else "#382c54");c.rectangle(0,1200,W,H);c.fill()
    col(c,"#2f6470" if not early else "#6a7f86");c.rectangle(500,640,640,570);c.fill();col(c,"#a8452f" if early else "#7a3530");poly(c,[(440,650),(560,520),(1140,520),(1140,650)]);c.fill();col(c,"#000000",.18);c.rectangle(500,650,640,22);c.fill()
    # window
    col(c,"#4c3028");rr(c,905,790,150,190,8);c.fill();col(c,"#ffd98a" if not early else "#2b2742");c.rectangle(918,803,124,164);c.fill();col(c,"#4c3028");c.rectangle(976,803,8,164);c.fill()
def cat(c,x,y,s,t):
    col(c,"#0f1026");c.save();c.translate(x,y);c.scale(s,s);c.move_to(-34,0);c.curve_to(-40,-60,-14,-84,0,-84);c.curve_to(22,-84,38,-40,34,0);c.close_path();c.fill();circ(c,0,-98,25);c.fill();poly(c,[(-24,-106),(-20,-138),(-4,-118)]);c.fill();poly(c,[(24,-106),(20,-138),(4,-118)]);c.fill();c.set_line_width(10);c.set_line_cap(1);c.move_to(30,-6);c.curve_to(74,-6,70,-46+10*sin(t*4),60,-60+14*sin(t*4));c.stroke();col(c,"#ffd23f")
    if t%2.2<2:circ(c,-9,-100,4);circ(c,9,-100,4);c.fill()
    c.restore()
def s1(c,t):
    g=gs(1)[0];paint(c,room("warm"),z=1.12,cy=1200);q=ease((t-1.7)/.35);zoom(c,1+.015*t+.04*q,560,1300)
    door(c,.0);glow(c,560,980,560,"#ffd58a",.5)
    # something is hidden behind her back
    glow(c,300,1235,190,"#ffd23f",.55+.2*sin(t*5));col(c,"#120f24");circ(c,300,1235,74);c.fill();c.set_line_width(7);col(c,"#ffd23f");circ(c,300,1235,74);c.stroke();text(c,["?"],300,1262,100,150,stroke=0,fg="#ffd23f",scale=1+.06*sin(t*6))
    person(c,545,1500,1.95,1,DADI,arms=(-46,-50,lerp(30,70,q),lerp(70,150,q)),smile=.75,brow=-.35,look=(lerp(.9,-.9,ease((t-.9)/.25))+q*1.6*0,.1),head=5+2*sin(t*3),open_=.35*abs(sin(t*8))*(.8<t<2.8),eye=1 if t%1.5<1.35 else 0)
    person(c,935,1470,1.4,-1,RAVI,arms=(30,140,10,24),smile=-.15,brow=-.4,look=(.9,-.1),head=-5,eye=1 if (t+.6)%1.9<1.75 else 0)
    text(c,["दादी","का"],540,325,165,1000,fg="#ffffff",stroke=15);text(c,["झूठ!"],540,500,230,1000,fg="#ffd23f",stroke=17,scale=1+.02*sin(t*4))
def s2(c,t):
    g=gs(2)[0];u=t-ST[2];outside(c,t,False);k=1.15;o=ease((u-k)/.3);zoom(c,1.02+.03*u,700,1050)
    col(c,"#4c3028");c.rectangle(596,790,238,420);c.fill();c.save();c.rectangle(612,806,206,404);c.clip();col(c,"#ffcf78");c.paint();person(c,722,1212,.92,-1,DADI,arms=(20,30,lerp(10,60,o),lerp(20,150+14*sin(t*9),o)),smile=.9,look=(.8,.1),eye=1 if u%1.5<1.35 else 0)
    x=lerp(612,790,o);col(c,"#a5562f");c.rectangle(x,806,818-x,404);c.fill();c.restore()
    glow(c,715,1090,420,"#ffd58a",.6*o)
    if o>0:g_=C.LinearGradient(0,1210,0,1560);g_.add_color_stop_rgba(0,*rgb("#ffd58a",.55*o));g_.add_color_stop_rgba(1,*rgb("#ffd58a",0));c.set_source(g_);poly(c,[(612,1210),(818,1210),(900,1560),(330,1560)]);c.fill()
    e=ease(u/1.35);cat(c,985,1214,.75,t);person(c,lerp(40,365,e),1400,1.4,1,RAVI,**(walk(t,8,17) if e<.98 else {}),arms=(20-10*sin(t*8)*(1-e),50,-10,20),smile=lerp(-.3,.6,o),brow=-.4,look=(.8,0),head=lerp(8,-2,o));chip(c,"रात ग्यारह बजे",u-.1)
def s3(c,t):
    g=gs(3)[0];u=t-ST[3];k=g["t"]+g["d"]*.31;paint(c,room("warm"),z=1.08,cy=1200)
    if t<k:
        zoom(c,1.03+.04*u,540,1150);door(c,0);glow(c,540,1050,620,"#ffd58a",.45);bed(c,60,1330,380)
        person(c,250,1385,1.5,1,RAVI,hip=62,legs=(88,0,80,-4),arms=(56,84,50,78),smile=.9,look=(.7,.7),head=4);stool(c,560,1255,280);e=ease(u/.5);person(c,870,1440,1.5,-1,DADI,arms=(lerp(40,62,e),lerp(70,86,e),lerp(36,56,e),lerp(66,82,e)),smile=.8,look=(.7,.4),head=5,lean=5);thali(c,lerp(690,560,e),lerp(1190,1238,e),1.05,t)
    else:
        z=t-k;c.save();zoom(c,1.45,700,900);door(c,0);c.restore();zoom(c,1+.025*z,540,950);glow(c,540,1000,700,"#ffd58a",.4)
        y=ease((z-1.75)/.3)*(1-ease((z-2.75)/.25))
        person(c,540,1560,2.35,-1,DADI,arms=(lerp(30,38,y),lerp(60,163,y),20,50),smile=lerp(.8,-.1,y),brow=lerp(-.35,-.8,y),look=(lerp(.7,-.6,ease((z-.9)/.3)),.2),head=lerp(3,-8,y),open_=talk(g,t,.42)*.8*(1-y)+.95*y,eye=0 if y>.4 or z%1.3>1.18 else .75)
def s4(c,t):
    g=gs(4)[0];u=t-ST[4];outside(c,t,True);e=ease(u/1.5);zoom(c,1.0+.05*u,640,1050)
    col(c,"#4c3028");c.rectangle(596,790,238,420);c.fill();col(c,"#8a4a2c");c.rectangle(612,806,206,404);c.fill();col(c,"#000000",.2);[rr(c,636,826+i*125,158,100,6) for i in range(3)];c.fill();col(c,"#ffd23f");circ(c,634,1020,9);c.fill()
    person(c,lerp(30,400,e),1400,1.4,1,RAVI,**(walk(t,9,20) if e<.98 else {}),arms=(20-14*sin(t*9)*(1-e),44,-14,20),smile=lerp(.8,-.1,e),brow=-.5*e,look=(.8,-.1),head=-3)
    chip(c,"रात नौ बजे",u-.1)
    if u>1.55:text(c,["?"],455,640+8*sin(t*6),170,200,a=ease((u-1.55)/.2),fg="#ffd23f",stroke=13)
def s5(c,t):
    a,b=gs(5);k=b["t"]-.15;paint(c,room("night"),z=1.08,cy=1200)
    if t<k:
        u=t-ST[5];zoom(c,1.02+.05*u,480,1150);o=ease(u/.6);door(c,.0+.9*o,"#3a3a78","#ffd58a");person(c,885,1395,1.25,-1,RAVI,arms=(24,44,10,20),smile=lerp(-.1,.5,ease((u-1)/.3)),brow=-.6,look=(.9,.5),head=5)
        glow(c,820,1150,520,"#ffd58a",.30*o);bed(c,140,1262,610);sleeper(c,262,1250,1.0,t);zzz(c,330,990,t)
    else:
        u=t-k;zoom(c,1.06-.0*u+.04*u,560,1000);glow(c,600,1000,520,"#bcd4ff",.25);sleeper(c,-60,1600,2.3,t);col(c,'#efe0c0');c.rectangle(-60,1670,1200,400);c.fill()
        q=ease((u-.35)/.35);cx,cy=640,1040;glow(c,cx,cy,430,"#ffe2a0",.75*q);clock(c,cx,cy,1.75,(9,5),None,0,t,-10)
        # her hand rests on it
        c.set_line_cap(1);c.set_line_width(92);col(c,DADI["shirt"]);c.save();c.translate(-62,62);c.move_to(300,1270);c.line_to(390,1200);c.stroke();c.set_line_width(14);col(c,DADI["border"]);c.move_to(366,1158);c.line_to(424,1230);c.stroke();c.set_line_width(66);col(c,DADI["skin"]);c.move_to(408,1190);c.line_to(500,1140);c.stroke();c.set_line_width(27)
        for i in range(4):c.move_to(505,1112+i*24);c.line_to(588-i*7,1078+i*31);c.stroke()
        c.restore()
def s6(c,t):
    g=gs(6)[0];u=t-ST[6];k=g["t"]+g["d"]*.56;paint(c,room("night"),z=1.5,cx=300,cy=900)
    if t<k:
        e=ease(u/.35);c.save();c.rectangle(0,0,W,H);col(c,"#0a1026",.35);c.fill();c.restore();glow(c,540,900,760,"#ffdf9a",.6);rays(c,540,900,t,.08);z=lerp(.86,1,e)+.03*u;clock(c,540,905,3.0*z,(9,6),10+50/60)
        p=ease((u-.7)/.3);a=(10+50/60)*pi/6;hx,hy=540+58*3*z*sin(a),905-58*3*z*cos(a)
        if p>0:c.set_line_width(12);col(c,"#e0342c",p);circ(c,hx,hy,lerp(110,58,p)+4*sin(t*9));c.stroke()
        chip(c,"अलार्म 10:50",u-.8,y=310)
    else:
        z=t-k;c.save();c.rectangle(0,0,W,H);col(c,"#1a1f4a",.25);c.fill();c.restore();zoom(c,1+.05*z,540,950);glow(c,540,1050,680,"#ffdf9a",.42)
        person(c,490,1560,2.35,1,RAVI,arms=(50,106,46,100),smile=lerp(-.1,-.6,ease(z/.8)),brow=-.95,look=(.6,.8),open_=.45*(1-ease((z-.7)/.3)),eye=1.1 if z%1.6<1.45 else 0,head=7,tear=0 if z<.8 else (t*.6)%1);clock(c,770,1165,.95,(9,6),10+50/60,0,t,6)
def s7(c,t):
    a,b,d=gs(7);c1=b["t"]-.15;c2=d["t"]-.15;c0=ST[7]+.95
    if t<c0:
        u=t-ST[7];paint(c,room("night"),z=1.3,cx=300,cy=1000);glow(c,540,880,620,"#ffd23f",.4);rings(c,540,890,t);clock(c,540,890,1.9,(10,50),10+50/60,1,t);text(c,["टर्रर्र!"],540,390,190,900,fg="#ffd23f",stroke=15,scale=1+.05*sin(t*40))
    elif t<c1:
        u=t-c0;paint(c,room("night"),z=1.08,cy=1200);zoom(c,1.03+.04*u,440,1120);door(c,0);bed(c,140,1262,610);col(c,"#ffffff");rr(c,155,1196,170,60,26);c.fill();q=ease((u-1.1)/.4)
        c.push_group()
        if q<.5:person(c,395,1330,1.5,1,DADI,hip=75,legs=(88,0,80,-4),arms=(lerp(24,34,ease(u/.3)),lerp(60,166,ease(u/.3)),10,40),smile=-.3,brow=-.7,eye=0 if u<.8 else .5,head=10+3*sin(t*3),lean=6)
        else:person(c,lerp(400,640,ease((u-1.3)/1.1)),1430,1.5,1,DADI,**walk(t,7,14),arms=(-24,-30,66,100),smile=.5,brow=-.5,eye=.7,look=(.8,0),lean=6,head=4)
        p=c.pop_group();c.set_source(p);c.paint()
        if q<.5:
            col(c,"#b8406a");c.move_to(430,1240);c.curve_to(470,1165,600,1165,720,1195);c.line_to(745,1290);c.line_to(425,1290);c.close_path();c.fill();col(c,"#f0b440");[(circ(c,500+i*58,1230,11),c.fill()) for i in range(4)]
        chip(c,"हर रात",u-.15,k="#1d1433")
    elif t<c2:
        u=t-c1;paint(c,room("eve"),z=1.08,cy=1200);zoom(c,1+.04*u,560,1080);door(c,1,"#ff9f6a","#fff0b0");glow(c,850,950,520,"#ffe2a0",.5);e=ease(u/.8)
        person(c,lerp(900,735,e),1430,1.5,-1,RAVI,**(walk(t,9,16) if e<.95 else {}),arms=(lerp(20,64,e),lerp(30,96,e),lerp(20,58,e),lerp(30,104,e)),smile=1,look=(.8,.1),open_=.5*abs(sin(t*7)));person(c,lerp(270,400,e),1430,1.5,1,DADI,arms=(lerp(20,66,e),lerp(40,118,e),lerp(20,60,e),lerp(40,124,e)),smile=1,look=(.8,-.1),brow=-.3,eye=1 if u%1.4<1.0 else 0)
        for i in range(3):p=(u*.55+i*.33)%1;heart(c,470+i*80,860-230*p,1.4*sin(pi*p)*e,1)
    else:
        u=t-c2;paint(c,room("warm"),z=1.08,cy=1200);zoom(c,1.0+.03*u,520,1080);door(c,0);glow(c,300,1150,560,"#ffd58a",.4);e=ease((u-.2)/.7)
        clock(c,lerp(690,560,e),lerp(1050,638,e),.52,(9,30),None,0,t);bed(c,140,1262,610);sleeper(c,262,1250,1.0,t,smile=1);zzz(c,330,990,t)
        person(c,875,1450,1.5,-1,RAVH,arms=(lerp(60,136,e)*(1-ease((u-1.3)/.4))+20*ease((u-1.3)/.4),lerp(90,150,e)*(1-ease((u-1.3)/.4))+34*ease((u-1.3)/.4),10,20),smile=.9,look=(.8,lerp(-.8,.5,ease((u-1.2)/.3))),head=lerp(-6,6,ease((u-1.2)/.3)),eye=1 if u%1.7<1.55 else 0)
def s8(c,t):
    g=gs(8)[0];u=t-ST[8];paint(c,room("eve"),z=1.05+.02*u,cy=1200);c.save();c.rectangle(0,0,W,H);col(c,"#1d1238",.55);c.fill();c.restore();glow(c,540,1130,640,"#ffcf7a",.55)
    person(c,330,1480,1.4,1,DADI,smile=1,look=(.7,0),arms=(10,18,52,96),eye=1 if u%2<1.85 else 0);person(c,740,1480,1.4,-1,RAVH,smile=1,look=(.7,0),arms=(10,18,52,96));heart(c,540,1000+10*sin(t*3),2.2,1)
    w=g["text"].replace("।","").replace(",","").split();L=[len(x)+1.5 for x in w];q=(t-g["t"]+.1)/g["d"]*sum(L);rows=[(w[:3],130),(w[3:5],140),(w[5:7],130),(w[7:],150)];i=0;ac=0
    for r_,(ws,sz) in enumerate(rows):
        a=clamp((q-ac)/4);ac+=sum(L[i:i+len(ws)]);i+=len(ws);text(c,ws,540,(300,455,610,775)[r_]+26*(1-ease(a)),sz,1040,a=ease(a),fg="#ffd23f" if r_ in(1,3) else "#ffffff",stroke=11)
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
