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
# ---- story 11: सिर्फ़ 2%! (panicky phone, old taped charger with a moustache, sleepy wall switch)
INK="#22161c";SKIN="#c08457"
def u(t,sc):return (t-ST[sc])/(EN[sc]-ST[sc])
def blink(t,o=0):return (t+o)%2.3<.11
def ell(c,x,y,rx,ry):
    c.save();c.translate(x,y);c.scale(rx,ry);circ(c,0,0,1);c.restore()
def noodle(c,x,y,bx,by,ex,ey,k,w=20,glove="#ffffff"):
    c.set_line_cap(1)
    for o,q in((10,INK),(0,k)):c.set_line_width(w+o);col(c,q);c.move_to(x,y);c.curve_to(bx,by,bx,by,ex,ey);c.stroke()
    col(c,INK);circ(c,ex,ey,31);c.fill();col(c,glove);circ(c,ex,ey,25);c.fill()
def shadow(c,x,y,w):ell(c,x,y,w,w*.13);col(c,"#0a0620",.4);c.fill()
def lines(c,x,y,r0,t,k="#ffffff",a=.35,n=18):
    col(c,k,a);r=random.Random(int(t*12))
    for i in range(n):
        q=2*pi*i/n+r.uniform(-.06,.06);d=.035;R0=r0+r.uniform(0,90);poly(c,[(x+R0*cos(q),y+R0*sin(q)),(x+1500*cos(q-d),y+1500*sin(q-d)),(x+1500*cos(q+d),y+1500*sin(q+d))]);c.fill()
def zzz(c,x,y,t,k="#ffffff"):
    c.set_line_cap(1);c.set_line_join(1)
    for i in range(3):
        q=(t*.5+i/3)%1;z=22+38*q;a=x+70*q+12*sin(t*3+i);b=y-230*q
        for w,kk in((22,INK),(11,k)):c.set_line_width(w);col(c,kk,sin(pi*q));c.move_to(a,b);c.line_to(a+z,b);c.line_to(a,b+z);c.line_to(a+z,b+z);c.stroke()
def drops(c,x,y,t,s=1):
    for i in range(5):
        q=(t*1.7+i/5)%1;a=-pi*(.08+.84*i/4);X=x+cos(a)*(205+130*q)*s;Y=y+sin(a)*(70+90*q)*s+90*q*q
        for o,k in((6,INK),(0,"#8fe3ff")):col(c,k,1-q);circ(c,X,Y,(18-6*q)*s+o);c.fill()
def battery(c,x,y,pct,t,s=1):
    c.save();c.translate(x,y);c.scale(s,s);k="#ff2d3f" if pct<21 else "#35b85a";on=pct>9 or t%.5<.32
    col(c,INK);rr(c,-105,-40,196,80,18);c.fill();rr(c,88,-18,22,36,8);c.fill();col(c,"#ffffff");rr(c,-95,-30,176,60,11);c.fill()
    if on:col(c,k);rr(c,-89,-24,14+1.6*pct,48,5);c.fill()
    text(c,f"{pct}%",12,11,62,300,stroke=0,fg=k if pct<10 else INK);c.restore()
def phone(c,x,y,s,t,pct=2,hands=None,rot=0,squash=0,legs=True,scr=None,z=None,fs=1.25,cable=None,run_=0,**f):
    """phone in a turquoise case, origin = feet, about 400 wide and 700 high"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*(1+squash*.5),s*(1-squash))
    if legs:
        for m in(-1,1):
            k=run_*max(0,sin(t*22+(0 if m>0 else pi)));c.set_line_cap(1)
            for o,q in((10,INK),(0,"#0fae9f")):c.set_line_width(24+o);col(c,q);c.move_to(m*85,-70);c.line_to(m*92,-14-60*k);c.stroke()
            ell(c,m*108,-12-60*k,50,24);col(c,INK);c.fill();ell(c,m*108,-14-60*k,41,16);col(c,"#ffffff");c.fill()
    if hands:
        for (sx,sy),(hx,hy) in zip(((-196,-300),(196,-300)),hands):noodle(c,sx,sy,(sx+hx)/2+(40 if sx>0 else -40),(sy+hy)/2+40,hx,hy,"#0fae9f",24)
    col(c,INK);rr(c,-214,-764,428,712,66);c.fill();rr(c,206,-600,20,120,9);c.fill()
    grad(c,-200,-750,200,-60,[(0,"#2ff0d8"),(.5,"#12c2b5"),(1,"#078a8c")]);rr(c,-202,-752,404,688,56);c.fill()
    col(c,INK);rr(c,-176,-726,352,636,38);c.fill()
    r=.5+.5*sin(t*13);a,b=scr or (("#ff8d86","#ffc0a8") if r>.5 else ("#ffb0a2","#ffd9c4"))
    grad(c,0,-716,0,-100,[(0,a),(1,b)]);rr(c,-166,-716,332,616,30);c.fill()
    if z:c.save();rr(c,-166,-716,332,616,30);c.clip();z(c);c.restore();c.new_path()
    col(c,"#ffffff",.28);poly(c,[(-150,-690),(-60,-690),(-150,-520)]);c.fill()
    battery(c,0,-628,pct,t,1.1)
    face(c,0,-385,fs,gap=60,**f)
    for m in(-1,1):col(c,"#ff4f6d",.45);ell(c,m*128,-300,24,15);c.fill()
    col(c,INK,.6);rr(c,-60,-128,120,10,5);c.fill()
    c.restore()
def cord(c,P,w=26,tape=(),plug=None):
    """cable along a bezier P=(p0,p1,p2,p3) with strips of tape at positions 0..1; metal plug at the end"""
    def B(q):return tuple((1-q)**3*a+3*(1-q)**2*q*b+3*(1-q)*q*q*d+q**3*e for a,b,d,e in zip(*P))
    c.set_line_cap(1)
    for o,k in((14,INK),(0,"#f4efe6"),(-16,"#ffffff")):c.set_line_width(w+o);col(c,k);c.move_to(*P[0]);c.curve_to(*P[1],*P[2],*P[3]);c.stroke()
    for i,q in enumerate(tape):
        a,b=B(q-.02),B(q+.02);an=math.atan2(b[1]-a[1],b[0]-a[0]);m=B(q);c.save();c.translate(*m);c.rotate(an);col(c,INK);rr(c,-34,-w*.8-5,68,w*1.6+10,8);c.fill();col(c,("#ff9f1c","#e8343f","#3f7fff")[i%3]);rr(c,-28,-w*.8,56,w*1.6,5);c.fill();col(c,"#ffffff",.35);c.rectangle(-10,-w*.8,8,w*1.6);c.fill();c.restore()
    if plug is not None:
        c.save();c.translate(*P[3]);c.rotate(plug);col(c,INK);rr(c,-30,-62,60,84,14);c.fill();col(c,"#ffffff");rr(c,-22,-54,44,68,9);c.fill();col(c,INK);rr(c,-19,-98,38,46,6);c.fill();col(c,"#c5d0da");rr(c,-12,-91,24,34,4);c.fill();c.restore()
def charger(c,x,y,s,t,hands=None,rot=0,squash=0,legs=True,pins=True,bags=False,**f):
    """old charger block with round pins on top, plaster and moustache; origin = feet, about 380 wide, 470 high"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*(1+squash*.5),s*(1-squash))
    if pins:
        for m in(-1,1):
            col(c,INK);rr(c,m*78-27,-560,54,140,25);c.fill();grad(c,m*78-17,0,m*78+17,0,[(0,"#fff0b0"),(.5,"#e3a92b"),(1,"#a8741a")]);rr(c,m*78-17,-550,34,130,16);c.fill()
    if legs:
        for m in(-1,1):
            c.set_line_cap(1);c.set_line_width(30);col(c,INK);c.move_to(m*75,-60);c.line_to(m*82,-14);c.stroke();ell(c,m*98,-10,50,24);c.fill()
    if hands:
        for (sx,sy),(hx,hy) in zip(((-186,-210),(186,-210)),hands):noodle(c,sx,sy,(sx+hx)/2+(35 if sx>0 else -35),(sy+hy)/2+40,hx,hy,"#f4efe6",24,"#ffd23f")
    col(c,INK);rr(c,-202,-462,404,424,84);c.fill();grad(c,-190,-450,190,-50,[(0,"#ffffff"),(.6,"#fdf3df"),(1,"#d9c7a3")]);rr(c,-190,-450,380,400,74);c.fill()
    col(c,"#c9b48c");rr(c,-60,-84,120,14,7);c.fill()
    for a,b,q in((130,-140,.5),(150,-190,.9)):c.set_line_width(6);col(c,"#b59d70");c.move_to(a,b);c.line_to(a+22,b-26*q);c.line_to(a+16,b-50*q);c.stroke()
    # plaster on the forehead
    c.save();c.translate(-118,-398);c.rotate(-.5)
    for r_ in(0,1.57):c.save();c.rotate(r_);col(c,INK);rr(c,-52,-19,104,38,17);c.fill();col(c,"#ffb27a");rr(c,-46,-13,92,26,12);c.fill();c.restore()
    c.restore()
    if bags:
        for m in(-1,1):c.set_line_width(8);col(c,"#8a78b8");c.new_sub_path();c.arc(m*62,-262,40,.5,pi-.5);c.stroke()
    face(c,0,-290,1.2,gap=54,**f)
    # moustache above the mouth
    c.save();c.translate(0,-238);col(c,"#3a2a2a");c.move_to(0,-10);c.curve_to(30,-30,78,-16,104,-34);c.curve_to(100,16,40,24,0,8);c.curve_to(-40,24,-100,16,-104,-34);c.curve_to(-78,-16,-30,-30,0,-10);c.fill();c.restore()
    c.restore()
def windowpane(c,x,y,q,s=1):
    """q 0 = night with moon, 1 = morning with sun"""
    c.save();c.translate(x,y);c.scale(s,s);col(c,INK);rr(c,-192,-222,384,444,30);c.fill();col(c,"#ffffff");rr(c,-180,-210,360,420,22);c.fill()
    c.rectangle(-152,-182,304,364);c.save();c.clip();grad(c,0,-180,0,180,[(0,"#0d1b5e"),(1,"#3f4fc0")]);c.paint()
    r=random.Random(5)
    for i in range(26):col(c,"#ffffff",.9);circ(c,r.uniform(-150,150),r.uniform(-180,150),r.uniform(2,4.5));c.fill()
    g=C.LinearGradient(0,-180,0,180);g.add_color_stop_rgba(0,*rgb("#58c4f5",ease(q)));g.add_color_stop_rgba(1,*rgb("#ffe9a8",ease(q)));c.set_source(g);c.paint()
    a=clamp(q*1.8);mx,my=lerp(-70,190,a),-60-70*sin(pi*(.4+a*.6))+200*a*a
    col(c,"#fff3c0");circ(c,mx,my,52);c.fill();col(c,"#1a2a78",1-ease(q*2));circ(c,mx+24,my-14,44);c.fill()
    b=ease((q-.4)/.6);glow(c,-30,lerp(290,-30,b),190,"#fff6c0",.9*b);col(c,"#ffd23f");circ(c,-30,lerp(290,-30,b),58);c.fill()
    c.restore();c.new_path();col(c,"#ffffff");c.rectangle(-9,-182,18,364);c.rectangle(-152,-9,304,18);c.fill();c.restore()
def room(q):
    """bedroom wall and bedside table: q 0 night .. 1 morning"""
    k="r%d"%q
    if k in BG:return BG[k]
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s)
    grad(c,0,0,0,1300,[(0,"#1a1556"),(1,"#4a35a8")] if not q else [(0,"#8fd8f2"),(1,"#e6f7ee")]);c.paint()
    for i in range(10):
        for j in range(12):
            x,y=i*124+(j%2)*62-20,j*112+20;col(c,"#ffffff",.08 if not q else .5);c.set_line_width(7);c.set_line_cap(1);c.move_to(x-15,y);c.line_to(x+15,y);c.move_to(x,y-15);c.line_to(x,y+15);c.stroke()
    col(c,INK);c.rectangle(0,1252,W,H);c.fill();grad(c,0,1264,0,H,[(0,"#c23a78"),(1,"#5d1448")] if not q else [(0,"#ff7fa5"),(1,"#c23a78")]);c.rectangle(0,1264,W,H);c.fill();col(c,"#ffffff",.3);c.rectangle(0,1264,W,14);c.fill()
    for i in range(7):col(c,"#ffffff",.12);ell(c,70+i*165,1420+(i%2)*110,60,20);c.fill()
    BG[k]=s;return s
def mixroom(c,q):
    paint(c,room(0))
    if q>0:c.set_source_surface(room(1));c.paint_with_alpha(clamp(q))
def alarm(c,t,a=.4):
    k=.5+.5*sin(t*13);g=C.RadialGradient(540,900,380,540,900,1150);g.add_color_stop_rgba(0,*rgb("#ff1f3f",0));g.add_color_stop_rgba(1,*rgb("#ff1f3f",a*(.4+.6*k)));c.set_source(g);c.paint()
def panic(c,t,pct,q):
    mixroom(c,q);windowpane(c,185,640,q,.72);lines(c,540,900,520,t,k="#ff5a6a",a=.35,n=16);alarm(c,t,.6)
    j=sin(t*11);shadow(c,540,1330,300)
    phone(c,540+38*j,1325-18*abs(sin(t*11)),1.08,t,pct=pct,rot=.09*j,run_=1,hands=[(-330,-560-60*sin(t*17)),(330,-560+60*sin(t*17))],mood=-1,brow=-1,look=(.5*sin(t*6),-.1),talk=max(lip(t,"P"),.35 if t<.2 else 0))
    drops(c,540+30*j,800,t,1.2)
def s1(c,t):
    p=t/EN[1];c.save();zoom(c,1+.1*ease(p),540,950);panic(c,t,2,0);c.restore();text(c,"सिर्फ़ 2%!",540,365,200,1040,fg="#ffd23f",stroke=22)
def s2(c,t):
    p=u(t,2);e=t-ST[2];c.save();zoom(c,1.03+.05*ease(p),540,950);mixroom(c,0);windowpane(c,540,480,0,.8)
    g=ease(e/.35);n=ease((e-.75)/.3);X=lerp(1500,800,g);hop=60*abs(sin(e*7))*(1-n)
    shadow(c,330,1305,230);shadow(c,X,1305,220)
    ro=-.34*n;px,py=345+75*n,1290;bx,by=px+(-sin(ro))*-0,py-52*.88
    phone(c,px,py,.88,t,rot=ro,hands=[(-280,-420+30*sin(t*14)),(280,-440)] if n<.5 else [(-265,-130),(270,-170)],mood=-1 if n<.5 else .1,brow=-.8,look=(.9,-.1) if n<.5 else (.9,.5),talk=lip(t,"P"),blink=blink(t))
    # cable runs from the block, along the table, up into the phone
    ex,ey=(lerp(X-330,px+4,n),lerp(1080,py+22,n))
    cord(c,((X-20,1250-hop),(X-60,1420),(ex+150,ey+190),(ex,ey+52)),24,(.3,.55,.8),plug=lerp(.7,ro,n))
    charger(c,X,1295-hop,.98,t,rot=-.1*(1-n)+.05*sin(t*5),hands=[(-265,-330+20*sin(t*11)),(255,-120)],mood=.8,brow=.25,look=(-.9,.1),talk=lip(t,"K"))
    if n>.3:
        for i in range(8):a=i*pi/4;q=clamp((e-.95)/.35);c.set_line_width(12);c.set_line_cap(1);col(c,"#ffe27a",1-q);r=60+110*q;c.move_to(px+r*cos(a),1305+r*sin(a));c.line_to(px+(r+34)*cos(a),1305+(r+34)*sin(a));c.stroke()
    c.restore()
def s3(c,t):
    p=u(t,3);e=t-ST[3];c.save();zoom(c,1.0+.12*ease(p),560,900);grad(c,0,0,0,H,[(0,"#0b1030"),(1,"#171c52")]);c.paint()
    sw=.12*sin(e*3.2)
    c.save();c.translate(560,120);c.rotate(sw);poly(c,[(-70,130),(70,130),(560,1330),(-560,1330)]);col(c,"#ffe9a0",.30);c.fill();c.set_line_width(12);col(c,INK);c.move_to(0,-300);c.line_to(0,60);c.stroke();c.restore()
    col(c,INK);c.rectangle(0,1262,W,H);c.fill();grad(c,0,1274,0,H,[(0,"#6a3fb0"),(1,"#2a1660")]);c.rectangle(0,1274,W,H);c.fill()
    c.save();c.translate(560,120);c.rotate(sw);poly(c,[(-46,50),(46,50),(135,150),(-135,150)]);c.set_line_join(1);c.set_line_width(22);col(c,INK);c.stroke_preserve();col(c,"#e8343f");c.fill();ell(c,0,150,70,24);col(c,"#fff6c8");c.fill();c.restore()
    shadow(c,650,1290,330);charger(c,660,1285,1.62,t,rot=-.08+.02*sin(t*6),hands=[(-265,-95+16*sin(t*13)),(235,-60)],mood=-.4,brow=.95,look=(-.7,.7),talk=lip(t,"K"))
    shadow(c,205,1345,130);phone(c,205+5*sin(t*40),1345,.52,t,rot=-.06,hands=[(-190,-150),(200,-150)],mood=-1,brow=-1,look=(.8,-.8));drops(c,205,1060,t,.6)
    c.restore()
def thumb(c,x,y,rot,s=1):
    """giant hand with a thumb pointing up-left; origin = thumb tip"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.set_line_cap(1);c.set_line_join(1)
    for o,k in((24,INK),(0,SKIN)):
        col(c,k);c.set_line_width(128+o);c.move_to(0,62);c.curve_to(0,180,30,260,60,360);c.stroke();c.set_line_width(250+o);c.move_to(130,470);c.line_to(190,900);c.stroke()
    col(c,"#ffe1cf");rr(c,-40,14,80,92,38);c.fill();c.set_line_width(7);col(c,"#8f5a35");c.move_to(-22,190);c.curve_to(0,180,20,182,40,174);c.move_to(-14,212);c.curve_to(6,202,26,204,46,196);c.stroke()
    c.restore()
def s4(c,t):
    p=u(t,4);e=t-ST[4];c.save();zoom(c,1.02+.06*ease(p),540,900);grad(c,0,0,0,H,[(0,"#ff8a1f"),(1,"#ffd04a")]);c.paint();rays(c,540,850,t*5,.35)
    K=["#e8343f","#3f51c9","#2fb56b","#9a35d6","#ff4fa0","#0fa3c9"];ph=e*2.6
    # flying reel cards behind the phone
    for i in range(8):
        q=(e*.95+i/8)%1;x=(95 if i%2 else 985)+40*sin(i*2.1);y=1500-q*1450;c.save();c.translate(x,y);c.rotate(.3*sin(q*6+i));col(c,INK);rr(c,-78,-112,156,224,24);c.fill();col(c,K[i%6]);rr(c,-68,-102,136,204,17);c.fill();col(c,"#ffffff");poly(c,[(-26,-38),(36,0),(-26,38)]);c.fill();c.restore()
    def feed(c):
        o=(ph%1)
        for i in range(-1,3):
            y=-716+ (i*400-400*ease(o*1.3));col(c,K[(i+int(ph))%6],.42);rr(c,-160,y+12,320,380,26);c.fill()
    cyc=ph%1;ty=lerp(1200,900,ease(cyc/.55)) if cyc<.55 else lerp(900,1200,ease((cyc-.55)/.45))
    phone(c,500+10*sin(t*31),1370,1.22,t,pct=max(2,int(lerp(60,3,p))),rot=.035*sin(t*17),legs=False,scr=("#ffe9c4","#ffd2d8"),z=feed,mood=-1,brow=-1,look=(.8*cos(t*15),.8*sin(t*15)),talk=lip(t,"P"),hands=[(-265,-470+20*sin(t*18)),(270,-650+20*sin(t*18))])
    thumb(c,645,ty,-.22,1.1)
    if cyc<.55:
        c.set_line_width(12);c.set_line_cap(1);col(c,"#ffffff",.8)
        for d in(-50,0,50):c.move_to(630+d,ty+190+abs(d));c.line_to(630+d,ty+110+abs(d)*.5);c.stroke()
    c.restore()
def clock(c,x,y,r,q):
    col(c,INK);circ(c,x,y,r+12);c.fill();col(c,"#ff4f6d");circ(c,x,y,r);c.fill();col(c,"#fffaf0");circ(c,x,y,r*.8);c.fill();c.set_line_cap(1);c.set_line_width(9);col(c,INK)
    for i in range(12):a=i*pi/6;c.move_to(x+r*.68*cos(a),y+r*.68*sin(a));c.line_to(x+r*.72*cos(a),y+r*.72*sin(a));c.stroke()
    h=11+8*q
    for a,l,w in((h/12*2*pi,.4,16),(h*2*pi,.6,10)):c.set_line_width(w);c.move_to(x,y);c.line_to(x+r*l*sin(a),y-r*l*cos(a));c.stroke()
def s5(c,t):
    p=u(t,5);e=t-ST[5];q=clamp((e-1.05)/1.05);c.save();zoom(c,1.0+.07*ease(p),500,1000);mixroom(c,q);windowpane(c,800,520,q,1.1);clock(c,270,480,150,ease(q))
    sl=e>.9
    # pillow
    c.new_path();c.move_to(60,1330);c.curve_to(20,1200,60,1060,110,1010);c.curve_to(260,1060,480,1060,640,1010);c.curve_to(700,1080,720,1230,680,1330);c.curve_to(500,1300,240,1300,60,1330);c.close_path();col(c,INK);c.set_line_width(24);c.set_line_join(1);c.stroke_preserve();grad(c,0,1010,0,1330,[(0,"#ffffff"),(1,"#c9d4ff")]);c.fill()
    cord(c,((830,1330),(800,1480),(520,1490),(438,1385)),24,(.25,.5,.78),plug=-.25)
    phone(c,415,1345+4*sin(t*3),.93,t,rot=-.16+.01*sin(t*3),legs=False,scr=("#ffc9c0","#ffe6d6"),mood=1,brow=-.3,look=(0,-.4),blink=sl or e<.25,talk=lip(t,"P") if not sl else .1+.12*(1+sin(t*5)),hands=[(-120,-190),(120,-190)] if sl else [(-250,-560),(255,-560)])
    if sl:zzz(c,560,700,t)
    shadow(c,850,1350,190);charger(c,850,1345,.72,t,rot=.03*sin(t*4),mood=.3,brow=.3,look=(-.6,0),hands=[(-240,-130),(240,-130)],blink=e%.9<.3 and sl,talk=0)
    c.restore()
def s6(c,t):
    e=t-ST[6];p=u(t,6);z=1+.22*ease(e/.16)+.05*p;c.save();zoom(c,z,540,850);mixroom(c,1);lines(c,540,850,470,t,k="#ff4f6d",a=.45);j=12*sin(t*55)*max(0,1-e/.5)
    sc_=1.32;phone(c,540+j,1390,sc_,t,pct=1,legs=False,mood=-1,brow=-1,look=(0,-1) if e<.75 else (.4*sin(t*12),-.2),talk=max(lip(t,"P"),.5 if e<.12 else .3),hands=[(-250,-590),(250,-590)],fs=1.4)
    c.restore()
def board(c,t,wake=0,press=0):
    """wall board: socket at (320,860), sleepy switch centred at (1130,840)"""
    col(c,"#0a3a4a",.25);rr(c,20,530,1500,730,60);c.fill()
    col(c,INK);rr(c,-12,488,1504,734,62);c.fill();grad(c,0,500,0,1210,[(0,"#fffdf6"),(1,"#e6dcc4")]);rr(c,0,500,1480,710,52);c.fill();c.set_line_width(6);col(c,"#cbbd9b");rr(c,24,524,1432,662,38);c.stroke()
    for a,b in((62,562),(1418,562),(62,1148),(1418,1148)):col(c,"#a9a08a");circ(c,a,b,16);c.fill();c.set_line_width(5);col(c,INK);c.move_to(a-9,b-9);c.line_to(a+9,b+9);c.stroke()
    # indicator lamp, dark
    col(c,INK);circ(c,760,640,40);c.fill();col(c,"#6b1f28");circ(c,760,640,30);c.fill();col(c,"#ffffff",.35);circ(c,750,630,8);c.fill()
def switch(c,t,awake,**f):
    X,Y=1130,860
    col(c,INK);rr(c,X-232,Y-312,464,624,50);c.fill();col(c,"#b9ae95");rr(c,X-220,Y-300,440,600,42);c.fill()
    # rocker, upper half pushed out = off
    col(c,INK);rr(c,X-192,Y-272,384,548,40);c.fill();grad(c,0,Y-262,0,Y+266,[(0,"#ffffff"),(.55,"#fff3f8"),(1,"#c5b6e0")]);rr(c,X-182,Y-262,364,528,32);c.fill()
    c.set_line_width(12);col(c,"#e8343f");circ(c,X,Y+200,28);c.stroke()
    face(c,X,Y-50+(8*sin(t*3) if not awake else 0),1.55,gap=58,**f)
    if awake and not f.get("blink"):   # heavy eyelids
        d=.42+.12*sin(t*2.6)
        for m in(-1,1):
            ex,ey=X+m*90,Y-50;c.save();ell(c,ex,ey,53,63);c.clip();col(c,"#d9c8f0");c.rectangle(ex-60,ey-66,120,128*d);c.fill();col(c,INK);c.rectangle(ex-60,ey-66+128*d,120,9);c.fill();c.restore();c.new_path()
            c.set_line_width(8);col(c,INK);ell(c,ex,ey,53,63);c.stroke()
    # nightcap
    s=14*sin(t*3);c.set_line_join(1);c.new_path();c.move_to(X-180,Y-250);c.curve_to(X-140,Y-420,X+40,Y-500,X+210,Y-400);c.curve_to(X+280,Y-350,X+290,Y-290,X+275+s,Y-220);c.curve_to(X+235,Y-300,X+200,Y-320,X+180,Y-250);c.close_path();c.set_line_width(22);col(c,INK);c.stroke_preserve();c.save();c.clip();col(c,"#3f51c9");c.paint();col(c,"#ffd23f")
    for i in range(7):c.save();c.translate(X-190+i*80,Y-360);c.rotate(.35);c.rectangle(-16,-250,32,600);c.fill();c.restore()
    c.restore();c.new_path();col(c,INK);circ(c,X+275+s,Y-205,44);c.fill();col(c,"#ffffff");circ(c,X+275+s,Y-205,33);c.fill()
    col(c,INK);rr(c,X-212,Y-290,424,74,36);c.fill();col(c,"#ffffff");rr(c,X-201,Y-279,402,52,26);c.fill()
def wall(c,t,cx,z,awake,sf,kf):
    paint(c,room(1));c.save();c.translate(540,945);c.scale(z,z);c.translate(-cx,-870);board(c,t)
    cord(c,((330,1090),(330,1330),(120,1420),(-260,1400)),26,(.3,.6));charger(c,330,1100,1.05,t,legs=False,pins=False,**kf);switch(c,t,awake,**sf)
    if not awake:zzz(c,1250,560,t,"#8fd0ff")
    c.restore()
def s7(c,t):
    p=u(t,7);e=t-ST[7];g=ease((e-1.45)/.42)
    wall(c,t,lerp(390,1130,g),1.22-.02*g,False,dict(mood=.4,brow=-.3,blink=True,talk=.1+.1*(1+sin(t*5))),dict(rot=.03*sin(t*7),bags=True,mood=-1,brow=-.8,look=(-.3 if g<.1 else 1,.1),talk=lip(t,"K"),tear=(t*.8)%1+.01,hands=[(-235,-60+12*sin(t*9)),(250,-400+25*sin(t*11))]))
def s8(c,t):
    p=u(t,8);e=t-ST[8];wk=e>.32
    wall(c,t,1130+40*sin(e*1.5),1.2+.14*ease(p),wk,dict(mood=.5 if e<2 else 1,brow=-.5,blink=(not wk) or .9<e<1.0,look=(-.8 if e<1.4 else 0,.1),talk=max(lip(t,"W"),0) if wk else .8),dict(mood=-1,brow=-1,look=(1,0),bags=True))
    if e>1.15:badge(c,"स्विच बंद!",e-1.15,y=262)
def s9(c,t):
    p=u(t,9);c.save();zoom(c,1.1-.1*ease(p),540,950);panic(c,t,1,1);c.restore()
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
