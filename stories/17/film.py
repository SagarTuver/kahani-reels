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
            w=[x.strip("।,.") for x in g["text"].split()];L=[len(x)+1.5 for x in w];q=(t-g["t"])/g["d"]*sum(L);a=0;act=-1
            for i,l in enumerate(L):
                if a<=q<a+l:act=i
                a+=l
            text(c,w,540,{4:1020,8:1185}.get(g["sc"],y),78,900,active=act,scale=lerp(.9,1,ease((t-g["t"]+.08)/.16)))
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
# ---- story 17: 6 पर तारा क्यों? (the two hands of a wall clock; a little girl who cannot read the clock waits for her father)
INK="#22161c"
def u(t,sc):return (t-ST[sc])/(EN[sc]-ST[sc])
def blink(t,o=0):return (t+o)%2.3<.11
def ell(c,x,y,rx,ry):
    c.save();c.translate(x,y);c.scale(rx,ry);circ(c,0,0,1);c.restore()
def noodle(c,x,y,bx,by,ex,ey,k,w=20,glove="#ffffff"):
    c.set_line_cap(1)
    for o,q in((10,INK),(0,k)):c.set_line_width(w+o);col(c,q);c.move_to(x,y);c.curve_to(bx,by,bx,by,ex,ey);c.stroke()
    col(c,INK);circ(c,ex,ey,31);c.fill();col(c,glove);circ(c,ex,ey,25);c.fill()
def shadow(c,x,y,w,a=.3):ell(c,x,y,w,w*.13);col(c,"#0a2030",a);c.fill()
def heart(c,x,y,s,k="#ff3f6c",o=8):
    for w,q in((o,INK),(0,k)):
        c.new_path();c.move_to(x,y+s*.9);c.curve_to(x-s*1.5,y-s*.1,x-s*.8,y-s*1.1,x,y-s*.35);c.curve_to(x+s*.8,y-s*1.1,x+s*1.5,y-s*.1,x,y+s*.9);c.close_path();col(c,q)
        if w:c.set_line_width(w*2);c.set_line_join(1);c.stroke()
        else:c.fill()
def lines(c,x,y,r0,t,k="#ffffff",a=.35,n=18):
    col(c,k,a);r=random.Random(int(t*12))
    for i in range(n):
        q=2*pi*i/n+r.uniform(-.06,.06);d=.035;R0=r0+r.uniform(0,90);poly(c,[(x+R0*cos(q),y+R0*sin(q)),(x+1500*cos(q-d),y+1500*sin(q-d)),(x+1500*cos(q+d),y+1500*sin(q+d))]);c.fill()

PINK="#ff3d7f";INDI="#3a3fb0";WOOD="#c8643a"
def star(c,x,y,r,rot=0,k="#ffc61a",o=9):
    P=[(x+(r if i%2==0 else r*.5)*sin(rot+i*pi/5),y-(r if i%2==0 else r*.5)*cos(rot+i*pi/5)) for i in range(10)]
    c.new_path();poly(c,P);c.set_line_join(1);c.set_line_width(o*2+10);col(c,"#ffffff");c.stroke_preserve();c.set_line_width(o);col(c,INK);c.stroke_preserve();col(c,k);c.fill()
    col(c,"#fff3b0");circ(c,x-r*.2,y-r*.22,r*.13);c.fill()
def at(a,r):return r*sin(R(a)),-r*cos(R(a))
def shand(c,a,t,trail=0,hr=300,s=1,tilt=0,**f):
    """second hand: thin pink needle, round head with a pony tail bow; a = clock angle in degrees"""
    if trail:
        for i in range(26):
            c.set_line_width(96-i*2);col(c,PINK,.20*trail*(1-i/26));c.new_sub_path();c.arc(0,0,hr,R(a-90-(i+1)*8*trail),R(a-90-i*8*trail));c.set_line_cap(0);c.stroke()
    bx,by=at(a+180,110);x,y=at(a,hr);c.set_line_cap(1)
    for w,k in((34,INK),(16,PINK)):c.set_line_width(w);col(c,k);c.move_to(bx,by);c.line_to(x,y);c.stroke()
    for w,k in((40,INK),(28,PINK)):circ(c,bx,by,w);col(c,k);c.fill()
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(tilt)
    c.save();c.translate(0,-88)
    for m in(-1,1):poly(c,[(0,0),(m*58,-36),(m*58,30)]);col(c,INK);c.set_line_width(16);c.set_line_join(1);c.stroke_preserve();col(c,"#fff04d");c.fill()
    circ(c,0,-2,17);col(c,INK);c.fill();circ(c,0,-2,11);col(c,"#fff04d");c.fill();c.restore()
    circ(c,0,0,98);col(c,INK);c.fill();circ(c,0,0,88);col(c,PINK);c.fill();c.save();circ(c,0,0,88);c.clip();col(c,"#ff86ae");ell(c,-30,-58,46,22);c.fill();c.restore();c.new_path()
    for m in(-1,1):ell(c,m*62,26,13,9);col(c,"#ffd0dd",.9);c.fill()
    face(c,0,-10,.72,gap=40,**f);c.restore()
def hhand(c,a,t,hr=170,s=1,tilt=0,**f):
    """hour hand: short, broad, calm, indigo leaf with a gold edge"""
    x,y=at(a,hr);c.set_line_cap(1)
    for w,k in((74,INK),(54,INDI)):c.set_line_width(w);col(c,k);c.move_to(0,0);c.line_to(x,y);c.stroke()
    q=R(a);tx,ty=at(a,hr+158*s)
    c.save();c.translate(x,y);c.scale(s,s);c.save();c.rotate(q)
    c.new_path();c.move_to(0,-160);c.curve_to(40,-120,122,-80,122,0);c.curve_to(122,80,60,122,0,122);c.curve_to(-60,122,-122,80,-122,0);c.curve_to(-122,-80,-40,-120,0,-160);c.close_path()
    c.set_line_join(1);c.set_line_width(30);col(c,INK);c.stroke_preserve();c.set_line_width(12);col(c,"#f4b32c");c.stroke_preserve();col(c,INDI);c.fill();c.restore()
    c.rotate(tilt);col(c,"#6a70e0");ell(c,-36,-74,40,15);c.fill()
    for m in(-1,1):ell(c,m*84,30,15,10);col(c,"#ff9ab8",.75);c.fill()
    face(c,0,-12,.95,gap=46,**f);c.restore()
def dial(c,x,y,r,t,hour,sec,minute,S={},H={},trail=0,tod=0,front="S",st=1,glowa=0):
    """the wall clock: terracotta ring, cream dial, star sticker at 6. r = outer radius (470 = full)"""
    c.save();c.translate(x,y);c.scale(r/470,r/470)
    col(c,"#1c2a24",.25);circ(c,16,26,478);c.fill();circ(c,0,0,474);col(c,INK);c.fill();circ(c,0,0,460);col(c,WOOD);c.fill();c.set_line_width(12);circ(c,0,0,436);col(c,"#f09a5e");c.stroke();circ(c,0,0,412);col(c,INK);c.fill();circ(c,0,0,402);col(c,"#fff8e4");c.fill()
    if tod:circ(c,0,0,402);col(c,"#ff9a5c",.16*tod);c.fill()
    for i in range(60):
        big=i%5==0;c.set_line_width(12 if big else 5);col(c,"#8a5a44" if big else "#cdb79c");c.set_line_cap(1);c.move_to(*at(i*6,390));c.line_to(*at(i*6,372 if big else 380));c.stroke()
    for i in range(1,13):
        X,Y=at(i*30,322)
        if i==6:
            if glowa:glow(c,X,Y,260,"#ffcf2e",glowa)
            if st:star(c,X,Y,92+4*sin(t*6),.06*sin(t*3))
            text(c,"6",X,Y+14,70,300,stroke=0,fg=INK)
        else:text(c,str(i),X,Y+14,76,300,stroke=0,fg="#5a3a30")
    c.set_line_cap(1);c.set_line_width(30);col(c,INK);c.move_to(0,0);c.line_to(*at(minute,290));c.stroke();c.set_line_width(14);col(c,"#9fb8ac");c.move_to(0,0);c.line_to(*at(minute,290));c.stroke()
    def a():shand(c,sec,t,trail,**S)
    def b():hhand(c,hour,t,**H)
    (b(),a()) if front=="S" else (a(),b())
    circ(c,0,0,38);col(c,INK);c.fill();circ(c,0,0,27);col(c,"#f4b32c");c.fill();c.restore()
def mix2(a,b,q):
    A,B=rgb(a),rgb(b);return "#%02x%02x%02x"%tuple(int(255*lerp(A[i],B[i],q)) for i in range(3))
def wall(c,q=0,floor=0):
    """pistachio wall with a block-print border; q 0 afternoon .. 1 evening lamp light"""
    grad(c,0,0,0,H,[(0,mix2("#bfe3a8","#6a5a9a",q)),(1,mix2("#8cc98a","#e0906a",q))]);c.paint()
    col(c,"#ffffff",.16)
    for i in range(10):
        for j in range(15):
            X,Y=i*120+(j%2)*60,70+j*130
            for d in range(4):c.save();c.translate(X,Y);c.rotate(d*pi/2+pi/4);ell(c,0,-15,7,14);c.fill();c.restore()
    if floor:
        col(c,INK);c.rectangle(0,floor,W,H);c.fill();grad(c,0,floor,0,H,[(0,mix2("#e8b27a","#a0604a",q)),(1,mix2("#b9774a","#5a3040",q))]);c.rectangle(0,floor+12,W,H);c.fill()
        c.set_line_width(5);col(c,INK,.18)
        for i in range(-6,14):c.move_to(540+(i-4)*90,floor+12);c.line_to(540+(i-4)*260,H)
        c.stroke()
SK="#c58a5c";SK2="#ac7248";DR="#f58a1f"
def girl(c,x,y,s,t,arms="chin",up=1,talk=0,lift=0,bob=0,**f):
    """front view of गुड़िया: big head, two plaits with teal bows, orange frock; origin = chin"""
    c.save();c.translate(x,y+bob);c.scale(s,s);c.set_line_cap(1);c.set_line_join(1)
    sw=6*sin(t*3)
    for m in(-1,1):
        for w,k in((62,INK),(44,"#2a191c")):c.set_line_width(w);col(c,k);c.move_to(m*150,-120);c.curve_to(m*215,-60,m*(200+sw),40,m*(212+sw),110);c.stroke()
        for d in(-1,1):X,Y=m*(210+sw),100;poly(c,[(X,Y),(X+d*48,Y-28),(X+d*48,Y+28)]);col(c,INK);c.set_line_width(14);c.stroke_preserve();col(c,"#e8483f");c.fill()
    # frock
    c.new_path();c.move_to(-70,10);c.curve_to(-150,20,-175,70,-190,170);c.line_to(-240,520);c.line_to(240,520);c.line_to(190,170);c.curve_to(175,70,150,20,70,10);c.close_path();col(c,INK);c.set_line_width(20);c.stroke_preserve();col(c,DR);c.fill_preserve();c.save();c.clip();col(c,"#ffd98a")
    for i in range(9):
        for j in range(7):circ(c,-240+i*60+(j%2)*30,70+j*64,9);c.fill()
    c.restore();c.new_path()
    col(c,INK);rr(c,-48,-30,96,62,20);c.fill();col(c,SK2);rr(c,-38,-30,76,54,18);c.fill();c.set_line_width(26);col(c,"#ffffff");c.move_to(-82,24);c.curve_to(-40,52,40,52,82,24);c.stroke()
    # head
    for m in(-1,1):circ(c,m*168,-130,38);col(c,INK);c.fill();circ(c,m*166,-130,28);col(c,SK2);c.fill()
    ell(c,0,-172,186,186);col(c,INK);c.fill();ell(c,0,-176,175,173);col(c,"#2a191c");c.fill()
    ell(c,0,-128,160,142);col(c,SK);c.fill()
    c.save();ell(c,0,-150,176,166);c.clip();c.new_path();c.move_to(-190,-150);c.curve_to(-120,-190,-60,-240,0,-262);c.curve_to(60,-240,120,-190,190,-150);c.line_to(190,-360);c.line_to(-190,-360);c.close_path();col(c,"#2a191c");c.fill();c.restore();c.new_path()
    c.set_line_width(7);col(c,"#6a4a4a");c.move_to(0,-262);c.line_to(0,-335);c.stroke()
    dy=-16*up
    for m in(-1,1):ell(c,m*104,-72+dy,26,17);col(c,"#ff7f6a",.5);c.fill()
    circ(c,0,-185+dy,9);col(c,"#d22a4a");c.fill()
    col(c,SK2);ell(c,0,-82+dy,16,11);c.fill()
    face(c,0,-116+dy,1.12,gap=64,talk=talk,**f)
    def arm(x0,y0,bx,by,x1,y1):
        for w,k in((64,INK),(44,SK)):c.set_line_width(w);col(c,k);c.move_to(x0,y0);c.curve_to(bx,by,bx,by,x1,y1);c.stroke()
        for w,k in((84,INK),(62,DR)):c.set_line_width(w);col(c,k);c.move_to(x0,y0);c.line_to(lerp(x0,bx,.3),lerp(y0,by,.3));c.stroke()
        circ(c,x1,y1,42);col(c,INK);c.fill();circ(c,x1,y1,33);col(c,SK);c.fill()
    if arms=="chin":
        for m in(-1,1):arm(m*165,90,m*235,290,m*112,0)
    elif arms=="up":
        for m in(-1,1):arm(m*165,80,m*290,0,m*(268+10*sin(t*12)),-215+14*sin(t*14+m))
    elif arms:
        for m,h in zip((-1,1),arms):
            if h:arm(m*165,80,(m*165+h[0])/2+m*40,(80+h[1])/2+30,*h)
    c.restore()
def papa(c,x,y,s,t,**f):
    """front view of the father: moustache, blue work shirt, bag strap; origin = chin"""
    c.save();c.translate(x,y);c.scale(s,s);c.set_line_join(1);c.set_line_cap(1)
    c.new_path();c.move_to(-80,10);c.curve_to(-200,24,-250,60,-262,180);c.line_to(-280,620);c.line_to(280,620);c.line_to(262,180);c.curve_to(250,60,200,24,80,10);c.close_path();col(c,INK);c.set_line_width(20);c.stroke_preserve();col(c,"#3f86c9");c.fill_preserve();c.save();c.clip();c.set_line_width(44);col(c,"#7a4a2c");c.move_to(-190,-10);c.line_to(230,520);c.stroke();c.restore();c.new_path()
    poly(c,[(-84,6),(0,96),(84,6)]);col(c,INK);c.set_line_width(14);c.stroke_preserve();col(c,"#a5683e");c.fill()
    for m in(-1,1):poly(c,[(m*88,-6),(m*4,92),(m*96,92)]);col(c,INK);c.set_line_width(12);c.stroke_preserve();col(c,"#6aa8e2");c.fill()
    for m in(-1,1):circ(c,m*158,-130,38);col(c,INK);c.fill();circ(c,m*156,-130,28);col(c,"#a5683e");c.fill()
    rr(c,-166,-318,332,336,150);col(c,INK);c.fill();rr(c,-155,-307,310,314,140);col(c,"#b87848");c.fill()
    c.save();rr(c,-155,-307,310,314,140);c.clip();c.new_path();c.move_to(-170,-170);c.curve_to(-130,-250,-40,-215,40,-240);c.curve_to(110,-250,140,-210,170,-160);c.line_to(170,-340);c.line_to(-170,-340);c.close_path();col(c,"#241a1e");c.fill();c.restore();c.new_path()
    face(c,0,-140,1.05,gap=60,talk=0,**dict(f,mood=1))
    col(c,"#a5683e");ell(c,0,-96,20,15);c.fill()
    col(c,"#241a1e");c.move_to(0,-84);c.curve_to(50,-94,92,-62,112,-40);c.curve_to(60,-44,24,-46,0,-62);c.curve_to(-24,-46,-60,-44,-112,-40);c.curve_to(-92,-62,-50,-94,0,-84);c.fill();c.restore()
PAPA=dict(shirt="#3f86c9",sh2="#2c689f",pants="#4a4f63",skin="#b87848",sk2="#a5683e",hair="#241a1e",shoe="#3a2a26",stripe="#3f86c9",mus=True)
GUD=dict(BOY,shirt=DR,sh2="#d06c10",pants="#ffffff",stripe="#ffd98a",hair="#2a191c",braid=True,skin=SK,sk2=SK2,shoe="#16b5a5")
def s1(c,t):
    p=u(t,1);e=t;wall(c,0);zoom(c,1+.05*ease(p),540,1000)
    a=215-22*ease((e-.3)/.5)+3*sin(t*9)
    dial(c,540,905,500,t,152,a,118,S=dict(hr=292,look=(.9,.35),brow=-.35,mood=-.1,talk=max(lip(t,"S"),.6 if t<.15 else 0)),H=dict(hr=150,look=(-.5,.7),brow=-.1,mood=.3,blink=blink(t,.6)))
    c.identity_matrix();text(c,"6 पर तारा क्यों?",540,285,158,1060,fg="#fff04d",st="#b3164f",stroke=22)
def s2(c,t):
    """from high up, over the clock's rim: गुड़िया looks up"""
    p=u(t,2);e=t-ST[2];wall(c,0,1120)
    c.save();zoom(c,1+.1*ease(p),540,1000)
    # low table and a cold glass of milk with a biscuit
    girl(c,540,1060,1.28,t,arms="chin",up=1,look=(.0,-1),brow=-.45,mood=-.15,blink=blink(t,.2))
    col(c,INK);rr(c,-60,1385,1200,90,20);c.fill();col(c,"#b5602f");rr(c,-60,1397,1200,600,16);c.fill();c.restore()
    k=ease(e/.3);dial(c,540,-130+40*(1-k),520,t,153,206,119,S=dict(hr=270,look=(.2,1),brow=-.2,mood=0),H=dict(hr=165,look=(0,1),brow=-.1,mood=.3,talk=lip(t,"H")))
def s3(c,t):
    p=u(t,3);e=t-ST[3];wall(c,0);lines(c,540,900,560,t,a=.25);q=clamp((e-.55)/1.3);a=196+360*3*q*q*(3-2*q)-16*q
    v=sin(pi*q);zoom(c,1.04+.05*sin(pi*p),540,900);c.translate(6*v*sin(t*50),5*v*cos(t*43))
    dial(c,540,880,520,t,153,a,120,trail=clamp(v*1.3),S=dict(hr=285,look=(.8*cos(R(a)),.8*sin(R(a))),brow=.4,mood=1,talk=lip(t,"S")),H=dict(hr=150,look=(sin(R(a)),-cos(R(a))),brow=-.5,mood=-.2))
def s4(c,t):
    p=u(t,4);e=t-ST[4]
    # top half: she hugs the star; bottom half: गुड़िया does not smile
    dv=lerp(H+20,905,ease(e/.3));c.save();c.rectangle(0,0,W,dv);c.clip();c.new_path();grad(c,0,0,0,900,[(0,"#ffd35c"),(1,"#ff8a5c")]);c.paint();rays(c,540,600,t*6,.35)
    dial(c,540,-330,1150,t,155,180,121,S=dict(hr=322,s=.62,tilt=.1*sin(t*16),look=(0,.9 if e>.55 else -.1),brow=-.2 if e<.55 else -.8,mood=1 if e<.5 else -.6,talk=lip(t,"S")),H=dict(hr=130,s=.8,look=(.4,1)),glowa=.5);c.restore()
    c.save();c.translate(0,dv-905);c.rectangle(0,905,W,1100);c.clip();c.new_path();c.save();c.translate(0,0);wall(c,.15);c.restore();girl(c,540,1660,1.35,t,arms=None,up=1,look=(0,-1),brow=-.7,mood=-.7,blink=blink(t,.9));c.restore()
    col(c,"#ffffff");c.rectangle(0,dv-9,W,18);c.fill()
def s5(c,t):
    p=u(t,5);e=t-ST[5];wall(c,.25);zoom(c,1+.07*ease(p),540,900)
    dial(c,330,330,1180,t,156,186+2*sin(t*12),122,front="H",S=dict(hr=312,s=.6,tilt=-.12,look=(1,-.3),brow=-.5,mood=-.3),H=dict(hr=185,s=.98,look=(-.35,.6),brow=-.15,mood=.7,talk=lip(t,"H"),blink=blink(t,1.4)))
def s6(c,t):
    """time passes: the light turns to evening, she whirls, the short one creeps"""
    p=u(t,6);q=ease(p/.9);wall(c,q);zoom(c,1+.04*p,540,900)
    # window with the sinking sun
    X,Y=840,120;
    h=156+24*(.5*ease((p-.08)/.2)+.5*ease((p-.6)/.2));a=186+t*560
    dial(c,540,760,500,t,h,a,122+238*q,front="H",trail=.55,tod=q,S=dict(hr=292,look=(0,0),brow=-.6,mood=-.5),H=dict(hr=165,look=(0,.9),brow=.15,mood=.3,talk=lip(t,"H")),glowa=.6*q)
    sx,sy=lerp(150,930,q),330-210*sin(pi*(.25+.75*q))+150*q
    girl(c,540,1745,1.0,t,arms=None,up=1,look=(0,-1),brow=-.3,mood=.2*q,bob=-16*abs(sin(t*3)))
def s7(c,t):
    """evening room: the door opens, father is home"""
    p=u(t,7);e=t-ST[7];k=ease((e-.1)/.35);c.save();zoom(c,1+.05*ease(p),600,900);wall(c,.9,1270)
    dial(c,265,470,205,t,180,t*6*6%360,0,S=dict(hr=285,mood=1,look=(1,.5)),H=dict(hr=165,mood=1,look=(1,.5),brow=-.3),glowa=.9)
    # doorway with the evening street
    col(c,INK);c.rectangle(560,480,440,800);c.fill();grad(c,0,480,0,1280,[(0,"#2b2a6e"),(.6,"#c0567f"),(1,"#ffb061")]);c.rectangle(578,498,404,772);c.fill();glow(c,780,820,420,"#ffd98a",.6)
    for i in range(14):r=random.Random(i);col(c,"#ffffff",.8);circ(c,590+r.random()*380,510+r.random()*200,3);c.fill()
    w=404*(1-.84*k);col(c,INK);c.rectangle(982-w-8,498,w+8,772);c.fill();col(c,"#c8643a");c.rectangle(982-w,504,w,762);c.fill();col(c,"#f4b32c");circ(c,982-w+min(40,w*.3),900,14);c.fill()
    if k>.1:
        c.save();c.rectangle(0,300,982-w+(200 if k>.9 else 0),1100);c.clip();c.new_path();shadow(c,770,1300,150)
        hn,hf=person(c,790,1300,1.95,-1,PAPA,arms=(62,70,70,82),lean=8,look=(.3,.7),smile=1,brow=-.2,open_=0)
        c.restore()
        # steel tiffin on the step
        col(c,INK);rr(c,905,1196,96,120,14);c.fill();col(c,"#c9d5dd");rr(c,914,1206,78,46,8);c.fill();rr(c,914,1258,78,48,8);c.fill();c.set_line_width(10);col(c,INK);c.new_sub_path();c.arc(953,1196,34,pi,0);c.stroke()
    q=ease((e-.55)/1.0);rn=run(t,2.6) if q<1 else {}
    gx=lerp(110,500,q);jy=-60*sin(pi*clamp((e-1.25)/.4));shadow(c,gx,1345,120)
    kw=dict(legs=(10,0,-10,0),lean=5) if q>=1 else rn
    if q>=1:kw["bob"]=-22*abs(sin(t*9))
    person(c,gx,1345+jy,1.5,1,GUD,arms=(118+14*sin(t*14),130,104,122),look=(.8,-.5),smile=1,brow=-.3,open_=lip(t,"G"),**kw)
    c.restore()
def s8(c,t):
    """father lifts her to the clock: she touches the star, the hour hand smiles"""
    p=u(t,8);e=t-ST[8];wall(c,.75);zoom(c,1+.06*ease(p),540,800);rays(c,540,760,t*3,.16)
    dial(c,540,330,760,t,180,262+t*6,0,front="H",tod=.5,S=dict(hr=285,s=.8,look=(1,.1),brow=-.3,mood=.8),H=dict(hr=150,s=.9,look=(0,.5),brow=-.1,mood=1,talk=lip(t,"H"),blink=blink(t,.3)),glowa=.9)
    k=ease(e/.4);c.translate(0,500*(1-k))
    papa(c,830,1680,1.0,t,look=(-.7,-.6),brow=-.3,blink=blink(t,.8))
    girl(c,330,1665,.98,t,arms=[None,(225,-345+8*sin(t*5))],up=1,look=(.5,-.9),brow=-.4,mood=1)
def s9(c,t):
    p=u(t,9);e=t-ST[9];grad(c,0,0,0,H,[(0,"#5a3aa8"),(.6,"#e0508a"),(1,"#ffa060")]);c.paint();rays(c,540,820,t*5,.22)
    k=ease((e-.55)/.45);on=e>1.0;b=1+.16*sin(pi*clamp((e-1.0)/.3));zoom(c,1.02+.05*ease(p),540,850)
    c.save();c.translate(540,850);c.scale(b,2-b) if on else None
    c.translate(0,-1450);shand(c,180,t,hr=1450,s=3.3,tilt=.07*sin(t*7),look=(.1,-.2) if not on else (0,-1),brow=-.85 if not on else .1,mood=-.2 if not on else 1,talk=lip(t,"S"));c.restore()
    out=ease((e-1.15)/.35);hx,hy=lerp(1150,640,k)+620*out,lerp(260,690,k)-260*out
    if not on:star(c,hx-80,hy-50,62,.2)
    else:star(c,540,655,70+5*sin(t*9),.1*sin(t*6))
    c.set_line_cap(1)
    for w,kk in((120,INK),(94,SK)):c.set_line_width(w);col(c,kk);c.move_to(hx+50,hy-20);c.line_to(hx+620,hy-330);c.stroke()
    circ(c,hx+30,hy-10,76);col(c,INK);c.fill();circ(c,hx+30,hy-10,64);col(c,SK);c.fill()
    for w,kk in((52,INK),(32,SK)):c.set_line_width(w);col(c,kk);c.move_to(hx+10,hy-20);c.line_to(hx-60,hy-34);c.stroke()
    if on:
        for i in range(12):q=(e-1.0)*1.3+.1;a=i*pi/6;star(c,540+ (240+520*q)*sin(a),655-(240+520*q)*cos(a),26*max(0,1-q*.7),t*3+i,k=("#ffc61a","#ffffff","#16d5c5")[i%3],o=5)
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
