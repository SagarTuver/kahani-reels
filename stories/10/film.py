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
# ---- story 10: निकालो मुझे! (guest-only china teacup, dented steel tumbler, paper cup)
INK="#22161c";SKIN="#c08457";SK2="#a56b42"
def u(t,sc):return (t-ST[sc])/(EN[sc]-ST[sc])
def blink(t,o=0):return (t+o)%2.3<.11
def noodle(c,x,y,bx,by,ex,ey,k,w=20,glove="#ffffff"):
    c.set_line_cap(1)
    for o,q in((10,INK),(0,k)):c.set_line_width(w+o);col(c,q);c.move_to(x,y);c.curve_to(bx,by,bx,by,ex,ey);c.stroke()
    col(c,INK);circ(c,ex,ey,31);c.fill();col(c,glove);circ(c,ex,ey,25);c.fill()
def shadow(c,x,y,w):
    c.save();c.translate(x,y);c.scale(w,w*.13);circ(c,0,0,1);c.restore();col(c,"#1a0d14",.4);c.fill()
def lines(c,x,y,r0,t,k="#ffffff",a=.35,n=18):
    col(c,k,a);r=random.Random(int(t*12))
    for i in range(n):
        q=2*pi*i/n+r.uniform(-.06,.06);d=.035;R0=r0+r.uniform(0,90);poly(c,[(x+R0*cos(q),y+R0*sin(q)),(x+1500*cos(q-d),y+1500*sin(q-d)),(x+1500*cos(q+d),y+1500*sin(q+d))]);c.fill()
def ell(c,x,y,rx,ry):
    c.save();c.translate(x,y);c.scale(rx,ry);circ(c,0,0,1);c.restore()
def flower(c,x,y,r,k="#e0457b"):
    col(c,k)
    for i in range(5):circ(c,x+r*cos(i*1.257-1.57),y+r*sin(i*1.257-1.57),r*.62);c.fill()
    col(c,"#ffd23f");circ(c,x,y,r*.5);c.fill()
def cup(c,x,y,s,t,hands=None,rot=0,squash=0,saucer=True,shine=False,**f):
    """china cup, origin = bottom centre of the saucer, about 560 wide, 420 high. hands: two points in local units"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*(1+squash*.5),s*(1-squash))
    if saucer:
        ell(c,0,-22,312,58);col(c,INK);c.fill();ell(c,0,-26,300,48);col(c,"#ffffff");c.fill();ell(c,0,-26,288,42);c.set_line_width(9);col(c,"#e3a92b");c.stroke();ell(c,0,-30,190,24);col(c,"#d9cfe0");c.fill()
    c.set_line_cap(1)
    for w,k in((62,INK),(40,"#ffffff"),(12,"#e3a92b")):
        c.set_line_width(w);col(c,k);c.move_to(212,-330);c.curve_to(365,-350,345,-150,165,-130);c.stroke()
    def bowl():
        c.new_path();c.move_to(-240,-390);c.curve_to(-240,-190,-170,-60,-95,-45);c.line_to(95,-45);c.curve_to(170,-60,240,-190,240,-390);c.close_path()
    c.set_line_join(1);bowl();col(c,INK);c.set_line_width(24);c.stroke();bowl();grad(c,-240,0,240,0,[(0,"#ffffff"),(.55,"#fff7fb"),(1,"#d8c6dd")]);c.fill()
    bowl();c.save();c.clip();col(c,"#e3a92b");c.rectangle(-250,-74,500,14);c.fill()
    for a,b,r in((-196,-300,17),(200,-300,17),(-150,-128,15),(150,-128,15)):
        flower(c,a,b,r);col(c,"#3a9d5d");ell(c,a+(26 if a<0 else -26),b+20,13,7);c.fill()
    c.restore();c.new_path()
    ell(c,0,-390,252,46);col(c,INK);c.fill();ell(c,0,-392,241,38);col(c,"#e3a92b");c.fill();ell(c,0,-390,222,30);col(c,"#b9a3c4");c.fill();ell(c,0,-382,205,20);col(c,"#e9dcef");c.fill()
    face(c,0,-250,1.22,gap=58,**f)
    if f.get("mood",0)>.5:
        for m in(-1,1):col(c,"#ff7fa8",.5);ell(c,m*140,-205,26,17);c.fill()
    if hands:
        for (sx,sy),(hx,hy) in zip(((-222,-220),(222,-220)),hands):noodle(c,sx,sy,(sx+hx)/2+(28 if sx>0 else -28),(sy+hy)/2+40,hx,hy,"#e0457b")
    if shine:
        for i,(a,b) in enumerate(((-300,-440),(310,-420),(-120,-520),(170,-540))):
            r=34*abs(sin(t*5+i*1.4));c.save();c.translate(a,b);col(c,"#fff3a8");poly(c,[(0,-r),(r*.24,-r*.24),(r,0),(r*.24,r*.24),(0,r),(-r*.24,r*.24),(-r,0),(-r*.24,-r*.24)]);c.fill();c.restore()
    c.restore()
def steel(c,x,y,s,t,hands=None,rot=0,squash=0,steam=True,**f):
    """dented steel tumbler, origin = bottom centre, about 330 wide, 480 high"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*(1+squash*.5),s*(1-squash))
    if steam:
        c.set_line_cap(1)
        for i in range(3):
            q=(t*.7+i/3)%1;col(c,"#ffffff",.75*sin(pi*q));c.set_line_width(15);a=-70+i*70;c.move_to(a,-500-q*70)
            for j in range(1,10):c.line_to(a+16*sin(j*.8+t*5+i),-500-q*70-j*13)
            c.stroke()
    def b():
        c.new_path();c.move_to(-172,-470);c.line_to(-150,-300);c.curve_to(-122,-270,-124,-235,-141,-215);c.line_to(-122,-12);c.curve_to(-60,8,60,8,122,-12);c.line_to(172,-470);c.close_path()
    c.set_line_join(1);b();col(c,INK);c.set_line_width(24);c.stroke();b();grad(c,-172,0,172,0,[(0,"#8f9fb0"),(.18,"#f4f8fb"),(.36,"#b9c6d3"),(.62,"#dfe8ee"),(.82,"#8696a8"),(1,"#c6d1db")]);c.fill()
    b();c.save();c.clip();c.set_line_width(7);col(c,"#5f6f82",.7)
    for yy in(-425,-405,-62,-42):c.move_to(-180,yy);c.line_to(180,yy);c.stroke()
    c.set_line_width(5);col(c,"#5f6f82",.55)
    for a,b1,a2,b2 in((95,-150,128,-190),(80,-118,118,-150),(-110,-120,-84,-150)):c.move_to(a,b1);c.line_to(a2,b2);c.stroke()
    c.restore();c.new_path()
    ell(c,0,-470,184,34);col(c,INK);c.fill();ell(c,0,-472,173,27);col(c,"#eef4f8");c.fill();ell(c,0,-468,156,19);col(c,"#a8693c");c.fill()
    face(c,0,-300,1.0,gap=48,**f)
    if hands:
        for (sx,sy),(hx,hy) in zip(((-138,-205),(138,-205)),hands):noodle(c,sx,sy,(sx+hx)/2+(28 if sx>0 else -28),(sy+hy)/2+40,hx,hy,"#7f90a3")
    c.restore()
def pcup(c,x,y,s,t,hands=None,rot=0,squash=0,tea=True,legs=True,plain=False,**f):
    """paper cup, origin = feet, about 300 wide, 430 high"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*(1+squash*.5),s*(1-squash))
    if legs:
        for m in(-1,1):
            c.set_line_cap(1);c.set_line_width(26);col(c,INK);c.move_to(m*48,-50);c.line_to(m*56,-10);c.stroke();ell(c,m*72,-6,42,20);c.fill()
    p=[(-150,-440),(150,-440),(108,-40),(-108,-40)];c.set_line_join(1);poly(c,p);col(c,INK);c.set_line_width(24);c.stroke();poly(c,p);col(c,"#fff8ea");c.fill()
    poly(c,p);c.save();c.clip();col(c,"#ff5a36")
    for i in range(-4,5):poly(c,[(i*46-11,-110),(i*46+11,-110),(i*40+10,-30),(i*40-10,-30)]);c.fill()
    c.rectangle(-170,-128,340,20);c.fill();c.rectangle(-170,-424,340,26);c.fill();col(c,"#b79a6a",.25);poly(c,[(90,-440),(150,-440),(108,-40),(70,-40)]);c.fill();c.restore();c.new_path()
    ell(c,0,-440,163,34);col(c,INK);c.fill();ell(c,0,-442,152,27);col(c,"#ffffff");c.fill();ell(c,0,-439,134,19);col(c,"#a8693c" if tea else "#d8cdb8");c.fill()
    if not plain:face(c,0,-285,1.0,gap=48,**f)
    if hands:
        for (sx,sy),(hx,hy) in zip(((-128,-215),(128,-215)),hands):noodle(c,sx,sy,(sx+hx)/2+(40 if sx>0 else -40),(sy+hy)/2+10,hx,hy,"#ff5a36")
    c.restore()
def forearm(c,x,y,rot,s=1,grip=0,sleeve="#8b2fa8"):
    """mother's hand with bangles, reaching along +y; origin = fingertips"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.set_line_cap(1);c.set_line_join(1)
    def shape(o,k):
        col(c,k);c.set_line_width(112+o);c.move_to(0,-330);c.line_to(0,-1500);c.stroke();c.set_line_width(146+o);c.move_to(0,-235);c.line_to(0,-265);c.stroke()
        for i,(dx,l) in enumerate(((-58,-40),(-20,0),(19,-8),(56,-44))):
            c.set_line_width(36+o);c.move_to(dx,-200);c.curve_to(dx,-120,dx*(1-grip*.3),-80,dx*(1-grip*.5),l-18);c.stroke()
        c.set_line_width(40+o);c.move_to(62,-255);c.curve_to(125,-220,130,-170,112-40*grip,-125);c.stroke()
    shape(18,INK);shape(0,SKIN)
    for i,k in enumerate(("#e8343f","#ffd23f","#2fb56b","#ffd23f","#e8343f")):
        col(c,INK);rr(c,-76,-462-i*30,152,28,14);c.fill();col(c,k);rr(c,-70,-458-i*30,140,20,10);c.fill()
    col(c,INK);rr(c,-104,-1700,208,1040,30);c.fill();col(c,sleeve);rr(c,-94,-1700,188,1030,24);c.fill();col(c,"#ffd23f");c.rectangle(-94,-712,188,26);c.fill();c.restore()
def cab():
    """inside of the showcase: green velvet back, stacked plates, shelf"""
    if "cab" in BG:return BG["cab"]
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);grad(c,0,0,0,1300,[(0,"#0c5a48"),(.55,"#1d8f6d"),(1,"#0f6350")]);c.paint()
    for i in range(10):
        for j in range(12):
            x,y=i*124+(j%2)*62-20,j*118+10;col(c,"#ffe9a8",.13);poly(c,[(x,y-30),(x+22,y),(x,y+30),(x-22,y)]);c.fill()
    # upper shelf with plates standing up
    for i,x in enumerate((95,985)):
        for r,k in((178,INK),(166,"#fff8f0"),(138,"#e3a92b"),(130,"#fff8f0")):col(c,k);circ(c,x,800,r);c.fill()
        flower(c,x,800,38);[flower(c,x+148*cos(q*1.047),800+148*sin(q*1.047),7) for q in range(6)]
    col(c,INK);c.rectangle(0,1262,W,H);c.fill();grad(c,0,1270,0,1420,[(0,"#c97f3a"),(1,"#7d431c")]);c.rectangle(0,1272,W,H);c.fill()
    for i in range(10):col(c,"#ffffff");circ(c,60+i*108,1272,54);c.fill();
    for i in range(10):col(c,"#1d8f6d");circ(c,60+i*108,1288,14);c.fill()
    col(c,"#ffffff");c.rectangle(0,1240,W,30);c.fill()
    BG["cab"]=s;return s
def pane(c,t,op=0):
    """one glass door with a wooden frame in front of the camera, hinge on the left. op 0 closed .. 1 open"""
    w=lerp(W,70,op);c.save();c.rectangle(0,0,w,H);c.clip();c.scale(w/W,1);col(c,"#dff6ff",.10);c.paint()
    for x0,ww in((250,120),(410,40),(830,90)):col(c,"#ffffff",.2);poly(c,[(x0,170),(x0+ww,170),(x0+ww-190,1500),(x0-190,1500)]);c.fill()
    for a,b,ww,hh in((0,0,W,150),(0,1530,W,400),(0,0,58,H),(W-78,0,78,H)):
        col(c,"#8a4b1f");c.rectangle(a,b,ww,hh);c.fill();col(c,"#c97f3a");c.rectangle(a+7,b+7,ww-14,hh-14);c.fill()
    c.restore();c.new_path()
    if op<.05:
        c.save();c.translate(980,1140);c.rotate(.12*sin(t*20));c.scale(1.35,1.35);c.set_line_width(20);col(c,INK);c.new_sub_path();c.arc(0,-48,34,pi,0);c.stroke();c.set_line_width(10);col(c,"#dfe7ea");c.new_sub_path();c.arc(0,-48,34,pi,0);c.stroke()
        col(c,INK);rr(c,-58,-50,116,104,20);c.fill();col(c,"#ffd23f");rr(c,-48,-40,96,84,14);c.fill();col(c,INK);circ(c,0,-10,13);c.fill();c.rectangle(-6,-6,12,32);c.fill();c.restore()
def kitchen():
    if "kit" in BG:return BG["kit"]
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);grad(c,0,0,0,1300,[(0,"#ffd95a"),(1,"#ffb52e")]);c.paint();sz=154
    for i in range(8):
        for j in range(9):
            x,y=i*sz,j*sz;col(c,"#ffffff",.16 if (i+j)%2 else .3);rr(c,x+5,y+5,sz-10,sz-10,12);c.fill()
            if (i*3+j)%5==0:flower(c,x+sz/2,y+sz/2,20,"#ff7a45")
    col(c,INK);c.rectangle(0,1240,W,H);c.fill();grad(c,0,1250,0,H,[(0,"#4a6fa5"),(1,"#22375c")]);c.rectangle(0,1252,W,H);c.fill();col(c,"#ffffff",.25);c.rectangle(0,1252,W,16);c.fill()
    BG["kit"]=s;return s
def bubbles(c,x,y,t,n=22,sp=330):
    r=random.Random(4)
    for i in range(n):
        q=(t*.6+r.random())%1;a=x+r.uniform(-sp,sp);b=y+r.uniform(-80,220)-q*330;z=r.uniform(14,46)*sin(pi*min(1,q*1.2+.1));z=max(z,2);col(c,"#ffffff",.55);circ(c,a,b,z);c.fill();c.set_line_width(4);col(c,"#8fd0ff",.9);circ(c,a,b,z);c.stroke();col(c,"#ffffff");circ(c,a-z*.35,b-z*.35,z*.2);c.fill()
def bang(c,t):
    k=abs(sin(t*11));paint(c,cab());shadow(c,540,1265,330)
    cup(c,515+8*sin(t*22),1262-14*k,1.42,t,rot=.05*sin(t*11),hands=[(-190,-430-60*k),(190,-430-60*(1-k))],mood=-1,brow=-.6,look=(.25*sin(t*5),.1),talk=max(lip(t,"C"),.4 if t<.3 else 0))
    c.save();c.translate(5*sin(t*44)*k,0);pane(c,t);c.restore()
    for m in(-1,1):
        x=515+m*270;q=k if m<0 else 1-k;y=1262-611-90*k*(m<0)-90*(1-k)*(m>0)
        c.set_line_width(9);c.set_line_cap(1);col(c,"#ffffff",.9*q)
        for i in range(5):a=-pi/2+m*(i-1)*.45;c.move_to(x+62*cos(a),y+62*sin(a));c.line_to(x+(85+35*q)*cos(a),y+(85+35*q)*sin(a));c.stroke()
def s1(c,t):
    p=t/EN[1];c.save();zoom(c,1+.1*ease(p),540,900);bang(c,t);c.restore();text(c,"निकालो मुझे!",540,400,170,1000,fg="#ffd23f",stroke=20)
def s2(c,t):
    p=u(t,2);c.save();zoom(c,1.0+.08*ease(p),540,900);paint(c,kitchen());j=sin(t*16);shadow(c,520,1330,300)
    steel(c,520+10*j,1325,1.62,t,rot=.06*j,steam=False,hands=[(-250,-120+20*j),(235,-90-20*j)],mood=-1,brow=-.9 if p<.3 else .5,look=(.7,-.1),talk=lip(t,"G"),tear=0)
    # scrubber held by a hand from the upper right
    X,Y=775+45*j,1010+95*sin(t*8)
    forearm(c,X+10,Y+60,.62,.95,grip=.6)
    col(c,INK);rr(c,X-120,Y-50,190,120,34);c.fill();col(c,"#3fbf5f");rr(c,X-109,Y-39,168,98,26);c.fill();r=random.Random(3);col(c,"#1f8a42")
    for i in range(18):circ(c,X-100+r.random()*150,Y-30+r.random()*80,6);c.fill()
    bubbles(c,540,1130,t);c.restore()
    c.save();n=min(10,1+int((t-ST[2])*4.6));badge(c,f"{n} बार",t-ST[2]);c.restore()
def s3(c,t):
    p=u(t,3);e=t-ST[3];c.save();zoom(c,1.02+.06*ease(p),540,1000);paint(c,cab());shadow(c,540,1265,300)
    cup(c,540,1262,1.42,t,rot=-.06+.03*sin(t*2.2),hands=[(-95,-90),(95,-90)],mood=.4,brow=-.8,look=(.4,-1),talk=lip(t,"C"),blink=blink(t));c.restore()
    g=ease((e-.55)/.35)
    if g>0:
        c.save();c.translate(560,430);c.scale(g,g);c.translate(-560,-430)
        for x,y,r in((470,690,20),(490,650,32)):col(c,INK);circ(c,x,y,r+8);c.fill();col(c,"#fffaf0");circ(c,x,y,r);c.fill()
        for o,k in((12,INK),(0,"#fffaf0")):
            col(c,k)
            for x,y,r in((250,430,125),(390,340,135),(560,320,140),(730,340,135),(850,430,125),(720,510,125),(540,530,130),(370,510,125)):circ(c,x,y,r+o);c.fill()
        col(c,"#ff8f6b");rr(c,265,470,570,105,40);c.fill();col(c,"#e9704d");rr(c,240,520,620,80,34);c.fill()
        c.save();c.rectangle(180,180,740,390);c.clip()
        A=dict(shirt="#3f7fd1",sh2="#2f62a6",pants="#333333",skin="#c98a5e",sk2="#b5774d",hair="#1f1518",shoe="#333333",mus=True);B=dict(shirt="#2fa56b",sh2="#23804f",pants="#333333",skin="#d39a6c",sk2="#b5774d",hair="#2a1a1f",shoe="#333333",braid=True)
        c.new_path();h1,_=person(c,430,645,.82,1,A,arms=(35,125+8*sin(t*5),-10,0),smile=1,eye=1,look=(.5,0));c.new_path();h2,_=person(c,670,645,.82,-1,B,arms=(35,125+8*sin(t*5+1),-10,0),smile=1,eye=1,look=(.5,0));c.new_path();c.restore();c.new_path()
        for h in(h1,h2):cup(c,h[0],h[1]+12,.17,t,saucer=False,mood=1)
        c.restore()
    c.save();col(c,"#dff6ff",.07);c.paint();c.restore()
def s4(c,t):
    p=u(t,4);e=t-ST[4];c.save();zoom(c,1.02+.08*ease(p),540,900)
    grad(c,0,0,0,1300,[(0,"#5b3fa8"),(1,"#a565c9")]);c.paint()
    for i in range(9):col(c,"#ffffff",.06);c.rectangle(i*130,0,64,1300);c.fill()
    col(c,INK);c.rectangle(0,1240,W,H);c.fill();col(c,"#3a2560");c.rectangle(0,1252,W,H);c.fill()
    # door with a frosted window
    col(c,INK);c.rectangle(395,300,480,945);c.fill();col(c,"#7d431c");c.rectangle(409,314,452,931);c.fill();col(c,"#b56a2f");c.rectangle(431,336,408,909);c.fill()
    col(c,INK);rr(c,470,385,330,480,24);c.fill();c.save();rr(c,484,399,302,452,16);c.clip();grad(c,0,400,0,850,[(0,"#ffe9a8"),(1,"#ffc861")]);c.paint();col(c,"#5b2f3a",.85);b=10*sin(t*9)
    for x,y,s in((565,600+b,1),(705,625-b,.9)):circ(c,x,y,62*s);c.fill();rr(c,x-85*s,y+58*s,170*s,400,60);c.fill()
    c.set_line_width(34);c.set_line_cap(1);c.move_to(760,740);c.line_to(782,560+30*sin(t*16));c.stroke();c.restore();c.new_path()
    col(c,"#ffd23f");circ(c,470,960,20);c.fill()
    # bell
    for i in range(3):q=(t*1.6+i/3)%1;c.set_line_width(12);col(c,"#ffe27a",1-q);circ(c,190,560,70+130*q);c.stroke()
    c.save();c.translate(190,560);c.rotate(.14*sin(t*40));col(c,INK);rr(c,-75,-95,150,190,26);c.fill();col(c,"#fff4e0");rr(c,-63,-83,126,166,18);c.fill();col(c,"#e8343f");circ(c,0,0,42);c.fill();col(c,"#ffffff",.5);circ(c,-12,-14,11);c.fill();c.restore()
    text(c,"टिंग टॉंग!",250,365,92,460,fg="#ffd23f",stroke=14)
    hop=70*abs(sin(e*8));shadow(c,340,1345,190);steel(c,340,1338-hop,1.15,t,rot=.05*sin(e*8),hands=[(-225,-420),(250,-430+30*sin(t*12))],mood=1,brow=-.6,look=(.8,-.5),talk=lip(t,"G"));c.restore()
def packet(c,x,y,s,rot=0):
    """a stack of plain paper cups in a clear wrapper, origin = top"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    for i in range(6):
        yy=i*62;poly(c,[(-120,yy),(120,yy),(96,yy+170),(-96,yy+170)]);c.set_line_join(1);c.set_line_width(20);col(c,INK);c.stroke_preserve();col(c,"#fff8ea");c.fill();col(c,"#ff5a36");c.rectangle(-116,yy+8,232,20);c.fill()
    col(c,"#ffffff",.35);rr(c,-134,-20,268,520,20);c.fill();col(c,"#ff5a36");rr(c,-120,330,240,92,14);c.fill();text(c,"100 कप",0,390,58,230,stroke=0);c.restore()
def s5(c,t):
    p=u(t,5);e=t-ST[5];L=EN[5]-ST[5];c.save();zoom(c,1.02+.06*ease(p),540,900);paint(c,cab());rays(c,540,850,t*4,.24)
    a=ease((e-.3)/.6);b=ease((e-1.25)/.22);d=ease((e-1.5)/(L-1.5))
    # packet waits behind the cup, the hand takes it
    px,py=885,lerp(800,-520,d);packet(c,px,py,.95,.05)
    forearm(c,lerp(740,885,b),lerp(lerp(-260,470,a),930,b)-1320*d,.0,1.12,grip=.2+.7*b)
    hop=36*abs(sin(e*7))*(1-b);shadow(c,430,1265,300)
    cup(c,430,1262-hop,1.32,t,rot=.07*sin(e*7)*(1-b),hands=[(-268,-450),(300,-450)] if d<.2 else [(-300,-300),(300,-300)],shine=d<.2,mood=1 if d<.25 else -.8,brow=0 if d<.25 else -1,look=(.3,-.9),talk=lip(t,"C"),blink=.25<e%1.1<.36 and d<.1)
    pane(c,t,ease(e/.3));c.restore()
def s6(c,t):
    p=u(t,6);e=t-ST[6];c.save();zoom(c,1.12-.1*ease(p),560,1000)
    grad(c,0,0,0,1300,[(0,"#19b5c9"),(1,"#8fe3dc")]);c.paint();rays(c,600,900,t*3,.18)
    col(c,INK);c.rectangle(0,1240,W,H);c.fill();col(c,"#e85d75");c.rectangle(0,1252,W,H);c.fill()
    for i in range(12):col(c,"#ffffff",.3);c.rectangle(i*100,1252,46,700);c.fill()
    ell(c,560,1330,520,92);col(c,INK);c.fill();ell(c,560,1322,506,82);col(c,"#ffd23f");c.fill();ell(c,560,1316,455,64);col(c,"#f0a92a");c.fill()
    for i,x in enumerate((330,860)):pcup(c,x,1290,.62,t,legs=False,mood=1,brow=.2,look=(.6 if i==0 else -.6,-.2),talk=0,blink=blink(t,i))
    # tea stream from a kettle
    sw=12*sin(t*3);c.save();c.translate(250,520+sw);c.rotate(.42)
    c.set_line_cap(1);c.set_line_join(1)
    for w,k in((66,INK),(44,"#c5d0da")):c.set_line_width(w);col(c,k);c.move_to(120,40);c.curve_to(200,20,190,-70,262,-95);c.stroke()
    c.set_line_width(24);col(c,INK);c.new_sub_path();c.arc(0,-90,130,pi,0);c.stroke()
    ell(c,0,20,190,150);col(c,INK);c.fill();ell(c,0,20,178,138);grad(c,-178,0,178,0,[(0,"#8f9fb0"),(.35,"#f4f8fb"),(1,"#93a3b4")]);c.fill();ell(c,0,-112,100,26);col(c,INK);c.fill();circ(c,0,-142,22);c.fill();c.restore()
    hop=20*abs(sin(e*9));X=590;top=1300-hop-445*1.42
    c.set_line_width(34);col(c,INK);c.move_to(535,545+sw);c.curve_to(590,555,X,600,X,top);c.stroke();c.set_line_width(20);col(c,"#b8743f");c.move_to(535,545+sw);c.curve_to(590,555,X,600,X,top);c.stroke()
    pcup(c,X,1310-hop,1.42,t,rot=.05*sin(e*9),hands=[(-205,-120),(270,-330+30*sin(t*10))],mood=1,brow=.45,look=(-.9,.1),talk=lip(t,"P"));c.restore()
def s7(c,t):
    e=t-ST[7];p=u(t,7);c.save();zoom(c,1+.16*ease(e/.25)+.05*p,540,950);grad(c,0,0,0,H,[(0,"#b3123f"),(1,"#4a0a2c")]);c.paint();lines(c,540,900,470,t,a=.3)
    j=7*sin(t*50)*max(0,1-e/.5);cup(c,540+j,1330,1.75,t,hands=[(-190,-215),(190,-215)],mood=-1,brow=-1,look=(.1*sin(t*9),0),talk=max(lip(t,"C"),.5 if e>.7 else .3),tear=(t*.8)%1+.01);c.restore()
def s8(c,t):
    p=u(t,8);e=t-ST[8];c.save();zoom(c,1.0+.08*ease(p),540,950);paint(c,cab());shadow(c,360,1265,260)
    cup(c,350,1262,1.08,t,rot=-.05,mood=-1,brow=-1,look=(.8,.1),blink=blink(t),tear=(t*.7)%1+.01);pane(c,t,.9*(1-ease(e/.3)))
    shadow(c,815,1390,200);steel(c,815,1380,1.22,t,rot=-.04+.02*sin(t*6),hands=[(-245,-130+14*sin(t*12)),(180,-100)],mood=-.2,brow=-.7,look=(-.9,-.1),talk=lip(t,"G"),steam=True);c.restore()
def s9(c,t):
    p=u(t,9);c.save();zoom(c,1.1-.1*ease(p),540,900);bang(c,t);c.restore()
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
