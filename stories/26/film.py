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
# ---- story 26: रोटी पर मोमबत्ती क्यों? (power cut on the night of the guard's birthday: one candle on a stack of rotis lights the whole house)
SUBY={k:1500 for k in range(1,10)}
INK="#3b1428"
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
def eye(c,x,y,r,look=(0,0),shut=False,happy=False,ring=10):
    c.set_line_cap(1)
    if shut or happy:c.set_line_width(r*.34);col(c,INK);c.new_path();(c.arc if happy else c.arc_negative)(x,y+(r*.35 if happy else -r*.1),r*.8,pi*1.12 if happy else pi*.9,pi*1.88 if happy else pi*.1);c.stroke();return
    ell(c,x,y,r,r*1.18);both(c,"#ffffff",ring*2);circ(c,x+look[0]*r*.42,y+look[1]*r*.5,r*.56);col(c,INK);c.fill();circ(c,x+look[0]*r*.42+r*.2,y+look[1]*r*.5-r*.24,r*.2);col(c,"#ffffff");c.fill()
def brows(c,y,gap,w,b,lw=13,k=INK):
    c.set_line_cap(1);c.set_line_width(lw);col(c,k)
    for m in(-1,1):c.move_to(m*(gap-w),y+b*w*.6);c.line_to(m*(gap+w),y-b*w*.5);c.stroke()
def mouth(c,x,y,s,talk=0,mood=.5):
    c.save();c.translate(x,y);c.scale(s,s)
    if talk>.06:ell(c,0,4,26+6*(1-talk),10+28*talk);both(c,"#6b1a2c",9);ell(c,0,4+17*talk,16,10*talk);col(c,"#ff8b92");c.fill()
    else:c.set_line_cap(1);c.set_line_width(10);col(c,INK);c.move_to(-28,-mood*7);c.curve_to(-12,mood*22,12,mood*22,28,-mood*7);c.stroke()
    c.restore();c.new_path()

def surf(k,fn):
    if k not in BG:s=C.ImageSurface(C.FORMAT_RGB24,W,H);fn(C.Context(s));BG[k]=s
    return BG[k]
def star5(c,x,y,r,k,rot=0):
    poly(c,[(x+(r if i%2==0 else r*.45)*sin(i*pi/5+rot),y-(r if i%2==0 else r*.45)*cos(i*pi/5+rot)) for i in range(10)]);both(c,k,12)
GOLD="#ffc531";PINK="#ff4f8b";PINK2="#d42a68";PLUM="#2b0f38";STEEL="#c9d5e2";STEEL2="#8c9bb0";RT="#f6d59a";RT2="#dca95c";CHAR="#a3632c"
def flame(c,x,y,s,t,o=0,k=1):
    """one living flame; origin = wick tip"""
    if k<=0:return
    w=.10*sin(t*9+o)+.05*sin(t*17+o*2);glow(c,x,y-50*s,190*s*k,"#ffcf5a",.55);c.save();c.translate(x,y);c.scale(s*k,s*k*(1+.07*sin(t*13+o)))
    for r,a,q in((1,"#ff8a1f",1),(.66,"#ffd23f",1),(.34,"#fffbe0",1)):
        c.new_path();c.move_to(0,8);c.curve_to(-52*r,0,-44*r,-52*r,w*120*r,-136*r);c.curve_to(46*r,-60*r,52*r,0,0,8);c.close_path()
        if r==1:both(c,a,14)
        else:col(c,a);c.fill()
    c.restore();c.new_path()
def candle(c,x,y,s,t,rot=0,h=230,body=PINK,dark=PINK2,lit=1,talk=0,mood=.6,brow=0,arms=None,o=0,stripe=True,sweat=0,fk=1,**f):
    """मोमबत्ती: origin = bottom centre, face in the upper half; lit = 0..1 size of the flame"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    c.set_line_width(10);c.set_line_cap(1);col(c,INK);c.move_to(0,-h);c.line_to(0,-h-30);c.stroke()
    def b_():rr(c,-68,-h,136,h,24)
    b_();both(c,body,20);c.save();b_();c.clip();col(c,dark)
    if stripe:
        for i in range(5):poly(c,[(-80,-h+150+i*74),(80,-h+110+i*74),(80,-h+140+i*74),(-80,-h+180+i*74)]);c.fill()
    c.restore();c.new_path()
    c.move_to(-76,-h+8);c.curve_to(-70,-h-22,70,-h-22,76,-h+8);c.curve_to(78,-h+50,56,-h+56,52,-h+22);c.curve_to(46,-h+6,30,-h+8,28,-h+26);c.curve_to(22,-h+38,8,-h+34,6,-h+20);c.curve_to(-8,-h+6,-30,-h+10,-34,-h+40);c.curve_to(-40,-h+66,-62,-h+60,-60,-h+34);c.curve_to(-66,-h+26,-78,-h+34,-76,-h+8);c.close_path();both(c,"#fff4e6",15)
    for m in(-1,1):eye(c,m*29,-h+84,23,ring=7,**f);ell(c,m*48,-h+118,11,8);col(c,"#ffd0dc",.9);c.fill()
    brows(c,-h+52,29,13,brow,8);mouth(c,0,-h+130,.66,talk,mood)
    if sweat:
        for m in(-1,1):q=(t*1.5+(m>0)*.5)%1;ell(c,m*(84+16*q),-h+40+40*q,8,12);col(c,"#8fe6ff",1-q);c.fill()
    if arms:
        for m,p in zip((-1,1),arms):
            if p:line_(c,[(m*64,-h+150),(m*100,-h+170),(p[0]-m*6,p[1]+40),p],dark,13,7);circ(c,*p,18);both(c,"#ffffff",11)
    if lit>0:flame(c,0,-h-22,.95*fk,t,o,lit)
    c.restore();c.new_path()
def roti(c,x,y,s,t,talk=0,mood=.3,brow=0,puff=0,arms=None,stack=4,plate=True,pull=0,**f):
    """रोटी: a puffed phulka sitting on flat rotis on a steel plate; origin = top centre of the stack; the top of her head is at y=-322 (candle base)"""
    c.save();c.translate(x,y);c.scale(s,s)
    if plate:
        yb=stack*40+6;ell(c,0,yb+14,350,44);both(c,STEEL2,20);ell(c,0,yb+2,340,38);both(c,STEEL,12);ell(c,0,yb-2,280,24);col(c,"#eef4fa");c.fill()
    for i in reversed(range(stack)):
        dx=(-10,12,-6,8)[i%4];rr(c,-262+dx,4+i*40,524,44,22);both(c,RT if i%2 else "#eec27c",16)
        for a in(-170,-40,110):ell(c,a+dx+i*19,24+i*40,24,8);col(c,CHAR,.55);c.fill()
    w=252*(1+.02*sin(t*4)+puff*.06+pull*.14);h_=176*(1+.02*sin(t*4+1)+puff*.08-pull*.08)
    def b_():
        c.new_path();c.move_to(-w*.72,8);c.curve_to(-w*1.22,-20,-w*1.1,-h_*1.72,-w*.3,-h_*1.84);c.curve_to(-60,-h_*1.9,60,-h_*1.9,w*.3,-h_*1.84);c.curve_to(w*1.1,-h_*1.72,w*1.22,-20,w*.72,8);c.close_path()
    b_();both(c,RT,24);c.save();b_();c.clip();ell(c,0,20,w*1.1,60);col(c,RT2,.6);c.fill()
    for X,Y,rx,ry,a in((-176,-214,34,20,-.6),(178,-232,30,20,.5),(-206,-60,22,30,0),(206,-76,26,34,.2),(-96,-286,26,12,-.2),(110,-284,20,11,.3),(-120,-8,30,12,0),(96,-4,34,11,0)):ell(c,X,Y,rx,ry,a);col(c,CHAR,.75);c.fill();ell(c,X-3,Y-3,rx*.55,ry*.55,a);col(c,"#6e3c1c",.7);c.fill()
    ell(c,-120,-250,46,15,-.5);col(c,"#fff0cc",.8);c.fill();c.restore();c.new_path()
    for m in(-1,1):eye(c,m*78,-170,50,**f);ell(c,m*142,-104,32,20);col(c,"#ff7a5c",.6);c.fill()
    brows(c,-252,78,32,brow,16);mouth(c,0,-76,1.45,talk,mood)
    if arms:
        for m,p in zip((-1,1),arms):
            if p:line_(c,[(m*236,-90),(m*310,-80),(p[0]+m*40,p[1]+70),p],RT2,22,9);circ(c,*p,30);both(c,"#ffffff",15)
    c.restore();c.new_path()
def cake(c,x,y,s,t,rk={},ck={},rot=0):
    c.save();c.translate(x,y);c.rotate(rot);roti(c,0,0,s,t,**rk);k=dict(ck);r=k.pop("rot",0);candle(c,0,-316*s,s*1.0,t,rot=r,**k);c.restore()
def tinni(c,x,y,s,t,tilt=0,talk=0,mood=.8,brow=-.1,hands=None,**f):
    """टिन्नी: two high hair buns with turquoise bands, freckles, violet hoodie with a pocket; origin = chin"""
    S1="#c98857";S2="#a4683c";HR="#33192b";HD="#8a4be0";HD2="#6a30ba";c.save();c.translate(x,y);c.scale(s,s)
    c.new_path();c.move_to(-76,0);c.curve_to(-170,20,-200,110,-206,260);c.line_to(-214,1400);c.line_to(214,1400);c.line_to(206,260);c.curve_to(200,110,170,20,76,0);c.close_path();both(c,HD,22)
    c.new_path();c.move_to(-112,18);c.curve_to(-80,96,80,96,112,18);c.curve_to(90,-30,-90,-30,-112,18);c.close_path();both(c,HD2,18)
    for m in(-1,1):line_(c,[(m*34,70),(m*36,110),(m*38,130),(m*36,160)],"#ffffff",7,4)
    c.save();c.rotate(tilt)
    for m in(-1,1):circ(c,m*120,-318,74);both(c,HR,20);c.set_line_width(7);col(c,"#6b3c58");c.new_path();c.arc(m*120,-318,44,.4,4.4);c.stroke();ell(c,m*98,-268,46,16,m*.7);both(c,"#16c0b0",12)
    ell(c,0,-142,180,166);both(c,HR,22)
    for m in(-1,1):ell(c,m*166,-96,28,34);both(c,S1,16);circ(c,m*170,-62,11);both(c,GOLD,8)
    c.new_path();c.move_to(-160,-160);c.curve_to(-172,-30,-104,16,0,16);c.curve_to(104,16,172,-30,160,-160);c.curve_to(120,-236,40,-250,0,-206);c.curve_to(-40,-250,-120,-236,-160,-160);c.close_path();col(c,S1);c.fill()
    for m in(-1,1):
        eye(c,m*64,-106,39,**f);ell(c,m*112,-44,27,17);col(c,"#ff6f61",.55);c.fill()
        for a,b_ in((92,-54),(110,-60),(102,-42)):circ(c,m*a,b_,4);col(c,S2);c.fill()
    brows(c,-176,64,24,brow,12,HR);ell(c,0,-64,16,12);col(c,S2);c.fill();mouth(c,0,-26,1.15,talk,mood);c.restore()
    for m,p in zip((-1,1),hands or()):
        if p:line_(c,[(m*160,110),(m*250,230),(p[0]+m*70,p[1]+120),p],HD,70,10);circ(c,*p,40);both(c,S1,18)
    c.restore();c.new_path()
def kaka(c,x,y,s,t,tilt=0,talk=0,mood=.2,brow=0,tear=0,hands=None,torch=0,**f):
    """काका: broad face, grey walrus moustache, bottle-green cap with a peak, grey-green jersey, red whistle cord; origin = chin"""
    S1="#a8693f";S2="#864e2b";GR="#2f6b4f";GR2="#1f4d39";HR="#b9bcc6";c.save();c.translate(x,y);c.scale(s,s)
    c.new_path();c.move_to(-90,10);c.curve_to(-220,30,-262,120,-272,300);c.line_to(-280,1500);c.line_to(280,1500);c.line_to(272,300);c.curve_to(262,120,220,30,90,10);c.close_path();both(c,GR,22)
    for m in(-1,1):c.save();c.translate(m*190,74);c.rotate(m*.35);rr(c,-58,-22,116,44,14);both(c,GR2,15);c.restore();c.new_path()
    poly(c,[(-96,6),(0,120),(96,6),(60,-30),(-60,-30)]);both(c,"#dfe6d2",18)
    line_(c,[(-120,40),(-150,160),(-130,240),(-70,270)],"#e3264f",9,5);rr(c,-86,262,66,34,14);both(c,GOLD,12)
    c.save();c.rotate(tilt);rr(c,-52,-40,104,80,26);both(c,S2,16)
    for m in(-1,1):ell(c,m*176,-112,30,40);both(c,S1,18)
    c.new_path();c.move_to(-170,-180);c.curve_to(-190,-20,-120,26,0,26);c.curve_to(120,26,190,-20,170,-180);c.close_path();both(c,S1,22)
    for m in(-1,1):rr(c,m*160-18,-206,36,70,12);col(c,HR);c.fill()
    c.new_path();c.move_to(-184,-196);c.curve_to(-240,-360,-120,-392,0,-392);c.curve_to(120,-392,240,-360,184,-196);c.close_path();both(c,GR,22)
    rr(c,-188,-238,376,50,16);both(c,GR2,16);star5(c,0,-290,40,GOLD)
    c.new_path();c.move_to(-170,-196);c.curve_to(-120,-140,120,-140,170,-196);c.curve_to(100,-214,-100,-214,-170,-196);c.close_path();both(c,INK,10)
    for m in(-1,1):eye(c,m*66,-104,36,**f);ell(c,m*122,-44,30,19);col(c,"#ff6f61",.5);c.fill()
    for m in(-1,1):c.set_line_width(17);c.set_line_cap(1);col(c,HR);c.move_to(m*40,-158+brow*12);c.line_to(m*96,-156-brow*10);c.stroke()
    mouth(c,0,-10,1.1,talk,mood);ell(c,0,-62,26,20);both(c,S2,10)
    c.new_path();c.move_to(0,-44);c.curve_to(60,-58,120,-30,138,14);c.curve_to(96,6,60,-4,0,-18);c.curve_to(-60,-4,-96,6,-138,14);c.curve_to(-120,-30,-60,-58,0,-44);c.close_path();both(c,HR,15)
    if tear:
        for m in(-1,1):q=(t*.6+(m>0)*.45)%1;ell(c,m*(88+10*q),-54+74*q,11,15);col(c,"#a8ebff",1-q*.5);c.fill()
    c.restore()
    for m,p in zip((-1,1),hands or()):
        if p:line_(c,[(m*210,130),(m*310,280),(p[0]+m*90,p[1]+130),p],GR,80,10);circ(c,*p,44);both(c,S1,18)
    c.restore();c.new_path()
NB=[("#35c4e8","#1690b8","#f2a03d","#8a5230"),("#ffb52e","#dd8412","#2bb58c","#c98857"),("#9be04f","#63ad25","#e5487a","#a96b42"),("#c39bff","#8f62dd","#ffe08a","#8a5230"),("#ff8f5a","#d9602e","#5b7cfa","#d09a6a"),("#fff0d2","#e0c38e","#b0337d","#a96b42")]
def nb(c,i,x,y,s,t,ang,lit=0,**k):
    """a neighbour's hand with a candle of its own: the arm comes from direction ang, the fist is at x,y"""
    b_,d,sl,sk=NB[i];L=900
    line_(c,[(x,y),(x+200*cos(ang),y+200*sin(ang)),(x+500*cos(ang),y+500*sin(ang)),(x+L*cos(ang),y+L*sin(ang))],sk,54*s,10)
    a=(x+120*s*cos(ang),y+120*s*sin(ang));line_(c,[a,(x+300*cos(ang),y+300*sin(ang)),(x+500*cos(ang),y+500*sin(ang)),(x+L*cos(ang),y+L*sin(ang))],sl,92*s,10)
    candle(c,x,y+34*s,s,t,body=b_,dark=d,lit=lit,o=i,h=250,**k)
    for q in range(3):rr(c,x-60*s,y-40*s+q*30*s,120*s,34*s,16*s);both(c,sk,13)
# ---- places
def kitchen(c):
    def f(q):
        grad(q,0,0,0,1200,[(0,"#a9efd6"),(1,"#7fdcc4")]);q.paint()
        for i in range(8):
            for j in range(6):
                rr(q,10+i*136,560+j*136,122,122,12);col(q,"#d9fff0" if (i+j)%2 else "#bff5e2");q.fill()
                if (i*3+j)%5==0:star5(q,71+i*136,621+j*136,34,"#ffd76a")
        rr(q,-20,520,1120,34,8);both(q,"#e08a4a",18)
        q.set_line_width(12)
        for X,k,h in((70,"#ff7a5c",120),(200,STEEL,150),(930,STEEL,130),(1030,"#5b7cfa",160)):rr(q,X-56,520-h,112,h,18);both(q,k,18);rr(q,X-62,520-h-18,124,34,12);both(q,"#ffffff" if k==STEEL else GOLD,14)
        q.rectangle(-20,1250,1120,700);both(q,"#ff9a5c",22);col(q,"#e87b3e");q.rectangle(0,1330,W,14);q.fill();col(q,"#ffc08f");q.rectangle(0,1262,W,20);q.fill()
    paint(c,surf("kit",f))
def stairs(c,lit=0):
    def f(q,L=lit):
        A=("#3d1650","#231036") if not L else ("#ffcf8a","#ff9d7a");grad(q,0,0,0,H,[(0,A[0]),(1,A[1])]);q.paint();k2="#54246b" if not L else "#fff0c9";k3="#6d2f6e" if not L else "#ff7f7f"
        for i in range(9):   # steps going up to the right
            X=-60+i*140;Y=1180-i*104;col(q,k2);q.rectangle(X,Y,1300,H);q.fill();col(q,INK);q.rectangle(X,Y,1300,9);q.rectangle(X,Y,9,104);q.fill()
        for i in range(9):
            X=10+i*140;Y=1180-i*104;rr(q,X-9,Y-230,18,230,6);both(q,k3,10)
        line_(q,[(-60,1010),(300,750),(700,452),(1180,90)],k3,30,10)
        col(q,A[1]);q.rectangle(0,1380,W,700);q.fill();col(q,INK);q.rectangle(0,1376,W,10);q.fill()
    paint(c,surf(f"st{lit}",f))
def dark(c,x,y,r,a,r0=.25):
    """darkness everywhere but around the light"""
    g=C.RadialGradient(x,y,r*r0,x,y,r);g.add_color_stop_rgba(0,.09,.02,.14,0);g.add_color_stop_rgba(1,.09,.02,.14,a);c.set_source(g);c.paint()
def u(t,sc):return (t-ST[sc])/(EN[sc]-ST[sc])
def blink(t,o=0):return (t+o)%2.3<.11
def back(x):x=clamp(x);return 1+2.7*(x-1)**3+1.7*(x-1)**2
def s1(c,t):
    """bright kitchen: a puffed roti sees with horror that a candle stands on her head; the girl beams over her shoulder"""
    p=u(t,1);kitchen(c);zoom(c,1+.06*ease(p),500,1000)
    tinni(c,815,960,.86,t,tilt=-.10+.03*sin(t*5),mood=1,look=(-.9,.5),shut=blink(t,.8))
    cake(c,400,1160,1.0,t,dict(talk=max(lip(t,"R"),.7 if t<.12 else 0),mood=-.4,brow=-.9,look=(.1,-1),arms=((-330,-250+16*sin(t*14)),(330,-130+16*sin(t*14)))),dict(rot=.06*sin(t*7),mood=.9,look=(.2,.9),shut=blink(t,.3),arms=((-116,-60),(116,-60))))
    c.save();c.translate(540,296);c.rotate(.02);text(c,"रोटी पर",0,-50,140,1000,fg="#3b1428",st="#ffffff",stroke=22);text(c,"मोमबत्ती क्यों?",0,122,172,1030,fg="#dd1455",st="#ffffff",stroke=26);c.restore()
def s2(c,t):
    """the candle whispers to us; a calendar page with a red ring; steam"""
    p=u(t,2);e=t-ST[2];kitchen(c);zoom(c,1.0+.07*ease(p),460,800)
    k=back(e/.35);c.save();c.translate(800,600);c.rotate(.07+.02*sin(t*3));c.scale(k+.01,k+.01);rr(c,-190,-210,380,440,26);both(c,"#ffffff",22);rr(c,-190,-210,380,96,26);both(c,"#ff5a5f",18)
    for m in(-1,1):rr(c,m*100-10,-246,20,70,9);both(c,STEEL2,12)
    text(c,"आज",0,-142,78,300,stroke=0,fg="#ffffff");text(c,"2",0,112,230,300,stroke=0,fg=INK)
    q=clamp((e-.35)/.45);c.set_line_width(18);c.set_line_cap(1);col(c,"#e3264f")
    if q>0:c.new_path();c.save();c.scale(1,.86);c.arc(0,58,142,-1.6,-1.6+6.5*q);c.restore();c.stroke()
    c.restore();c.new_path()
    roti(c,420,1270,1.35,t,mood=.1,brow=-.6,look=(.1,-1))
    candle(c,420,856,1.72,t,rot=.05*sin(t*3),talk=lip(t,"M"),mood=1,brow=-.3,look=(.5,-.1),shut=blink(t,.5),arms=((-118,-70),(72,-96)))
def s3(c,t):
    """click: dark. Only the candle burns, and from all sides hands with sleeping candles reach in"""
    p=u(t,3);e=t-ST[3];stairs(c);glow(c,540,760,760,"#ff9a3c",.55);zoom(c,1.06-.06*ease(p),540,900)
    P=[(150,760,pi),(930,720,0),(190,1190,pi*.86),(905,1180,.25),(300,480,pi*1.2),(800,450,-.5)]
    for i,(X,Y,a) in enumerate(P):
        k=back((e-.28-i*.13)/.3)
        if e>.28+i*.13:nb(c,i,X+(1-k)*700*cos(a),Y+(1-k)*700*sin(a),.94,t,a,mood=.2,shut=e<.8+i*.15,look=((540-X)/500,(700-Y)/500),brow=-.4)
    cake(c,540,1270,.98,t,dict(mood=-.6,brow=-.8,look=(sin(t*6),-.3),shut=e<.12),dict(talk=lip(t,"M"),mood=-.4,brow=-.9,look=(sin(t*7),-.2),rot=.08*sin(t*9),lit=.8,sweat=1,arms=((-130,-190+10*sin(t*20)),(130,-190-10*sin(t*20)))))
    dark(c,540,800,1150,.86)
def s4(c,t):
    """close: the roti hugs her candle and imagines the worst"""
    p=u(t,4);e=t-ST[4]
    def f(q):grad(q,0,0,0,H,[(0,"#5a1c5e"),(1,"#260d33")]);q.paint();col(q,"#6d2a70",.6);[(q.rectangle(i*180-20,0,70,H),q.fill()) for i in range(7)]
    paint(c,surf("s4",f));glow(c,330,520,760,"#ff9a3c",.6);zoom(c,1+.07*ease(p),420,900)
    k=back((e-.15)/.35)
    if e>.15:
        for X,Y,r in((560,640,20),(620,580,32)):circ(c,X,Y,r*k);both(c,"#fff7ea",13)
        c.save();c.translate(800,400);c.scale(k,k);ell(c,0,0,230,200);both(c,"#fff7ea",20);m_=ease((e-.4)/.8);h=lerp(200,70,m_)
        ell(c,0,104,lerp(70,150,m_),lerp(14,26,m_));both(c,PINK,14);candle(c,0,110,.8,t,h=max(160,h+90) if m_<.5 else 160,lit=1-m_*.75,mood=-1,brow=-1,shut=m_>.8);c.restore();c.new_path()
    roti(c,430,1290,1.5,t,talk=lip(t,"R"),mood=-.9,brow=-1,look=(-.1,-1))
    candle(c,420,830,1.5,t,rot=-.05+.02*sin(t*22),lit=.62,mood=-.7,brow=-1,look=(.8,-.4),sweat=1)
    for m in(-1,1):line_(c,[(430+m*340,1120),(430+m*420,960),(430+m*260,800),(430+m*82,760)],RT2,34,10);circ(c,426+m*84,760+6*sin(t*20),40);both(c,"#ffffff",18)
    dark(c,420,760,1250,.6)
def s5(c,t):
    """she bends down and touches the next wick: one flame becomes two, three, six"""
    p=u(t,5);e=t-ST[5];L=[ease((e-.3-i*.17)/.16) for i in range(6)];n=sum(L)/6;stairs(c);glow(c,540,760,1100,"#ffb347",.35+.5*n);zoom(c,1+.05*ease(p),540,950)
    P=[(205,850,pi*.9),(880,850,.3),(120,1230,pi*.9),(960,1230,.2),(290,520,pi*1.15),(800,520,-.35)];O=[0,1,4,5,2,3]
    for j,i in enumerate(O):
        X,Y,a=P[i];nb(c,i,X,Y+(-14*abs(sin(t*7+i)) if L[j]>.9 else 0),.92,t,a,lit=L[j],mood=1 if L[j]>.3 else .1,brow=-.4,look=((540-X)/500,(700-Y)/600),happy=L[j]>.9 and (t*1.3+i*.37)%1<.4)
    bend=sin(pi*clamp(e/.62))
    hp=-22*abs(sin(t*8))*(e>.8)
    cake(c,540,1290,.96,t,dict(mood=.9 if e>.8 else -.4,brow=-.7,look=(0,-1)),dict(rot=-.72*bend,lit=1,talk=lip(t,"M"),mood=1,brow=-.4,look=(-1,.2) if e<.6 else (0,0),arms=((-125,-190+hp),(125,-190+hp)) if e>.7 else ((-110,-60),(110,-60))))
    for i,f_ in enumerate(L):
        if 0<f_<1:X,Y,_=P[O[i]];star5(c,X,Y-250,150*f_,"#fff6c0",f_)
    dark(c,540,820,1250,.8*(1-n))
def house(c,t,n):
    """the apartment block at night; n = how many of the windows are lit"""
    def f(q):
        grad(q,0,0,0,H,[(0,"#1b0b3a"),(.6,"#5b1f63"),(1,"#a33f5f")]);q.paint();r=random.Random(5)
        for i in range(60):circ(q,r.random()*W,r.random()*600,r.uniform(2,5));col(q,"#fff0d0",.8);q.fill()
        rr(q,250,250,860,1400,20);both(q,"#3a1650",24);rr(q,220,216,930,64,16);both(q,"#7a2f6a",20)
    paint(c,surf("house",f))
    for i in range(12):
        r_,k=3-i//3,i%3;X=320+k*262;Y=330+r_*262;L=ease((n-i)/.8)
        if L>0:glow(c,X+95,Y+95,260*L,"#ffb347",.7)
        rr(c,X,Y,190,186,14);both(c,"#241035" if L<=0 else "#ffc65a",20)
        if L>0:
            col(c,"#fff2b0",L);rr(c,X+14,Y+14,162,158,10);c.fill();candle(c,X+95,Y+184,.52*back(L)+.01,t,body=NB[i%6][0],dark=NB[i%6][1],mood=1,happy=(t+i*.3)%1.2<.5,o=i,h=210,fk=.7)
        rr(c,X-16,Y+180,222,24,8);both(c,"#9a4478",14)
def s6(c,t):
    """wide: from floor to floor the windows light up; the guard below looks up"""
    p=u(t,6);e=t-ST[6];house(c,t,1+e*5.6);glow(c,690,760,800,"#ffb347",.2+.2*p);c.save();zoom(c,1+.03*p,300,1400)
    kaka(c,300,1210,.98,t,tilt=.12+.02*sin(t*4),talk=lip(t,"K"),mood=.2,brow=-.9,look=(.8,-1),shut=blink(t,.2))
    c.restore()
def s7(c,t):
    """the door opens: the roti cake, the girl, all the candles; the guard cannot speak"""
    p=u(t,7);e=t-ST[7];stairs(c,1);glow(c,540,800,1000,"#fff2b0",.7);rays(c,540,800,t,.22);zoom(c,1+.05*ease(p),540,1000)
    for i,(X,Y) in enumerate(((110,520),(330,430),(560,400),(790,430),(980,520))):
        nb(c,i,X,Y+14*sin(t*6+i*1.3),.74,t,pi/2,lit=1,mood=1,happy=(t+i*.4)%1.5<.6,look=(0,1))
    r=random.Random(3)
    for i in range(26):
        X=r.random()*W;q=(r.random()+e*.35)%1;c.save();c.translate(X+30*sin(t*3+i),-40+q*1500);c.rotate(t*4+i);rr(c,-13,-8,26,16,4);col(c,("#ff4f8b","#16c0b0","#8a4be0","#ffffff","#ffc531")[i%5]);c.fill();c.restore();c.new_path()
    kaka(c,285,965,.98,t,tilt=.08,mood=1,brow=-1,look=(.9,.5),tear=e>.5,happy=e>1.5)
    tinni(c,815,985,.90,t,tilt=-.08+.03*sin(t*6),talk=lip(t,"T"),mood=1,look=(-.9,-.1),shut=blink(t,.3))
    cake(c,545,1325,.66,t,dict(mood=1,brow=-.4,look=(-.5,-.7)),dict(mood=1,rot=.07*sin(t*6),arms=((-125,-180+14*sin(t*10)),(125,-180-14*sin(t*10)))))
    for m,k in((-1,"#a8693f"),(1,"#c98857")):circ(c,545+m*226,1440,42);both(c,k,18)
def s8(c,t):
    """the thought: her flame in the middle of a heart of flames"""
    p=u(t,8);e=t-ST[8]
    def f(q):grad(q,0,0,0,H,[(0,"#c2185b"),(.55,"#ff6a3d"),(1,"#ffb13d")]);q.paint()
    paint(c,surf("s8",f));glow(c,540,760,800,"#ffe08a",.75);zoom(c,1+.06*ease(p),540,800)
    N=22
    for i in range(1,N):   # the heart grows out of her own flame, which is its lower tip
        a=pi+2*pi*i/N;X=540+27*16*sin(a)**3;Y=520-20.5*(13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a));d=min(i,N-i)
        k=back((e-.05-d*.08)/.25)
        if i not in(1,10,12,21) and e>.05+d*.08:flame(c,X,Y+30,.72,t,i*1.7,k)
    roti(c,540,1385,1.0,t,mood=1,brow=-.3,happy=True)
    candle(c,540,1070,1.22,t,rot=.04*sin(t*3),talk=lip(t,"M"),mood=1,brow=-.2,shut=blink(t,.7),arms=((-130,-190+10*sin(t*5)),(130,-190-10*sin(t*5))))
def s9(c,t):
    """everybody is hungry: hands from both sides take hold of the roti"""
    p=u(t,9);e=t-ST[9];stairs(c,1);glow(c,540,900,800,"#fff2b0",.6);zoom(c,1+.06*ease(p),540,1050)
    kaka(c,215,720,.84,t,tilt=.14,mood=1,look=(.7,1),brow=-.5,happy=(e%1.4)>1);tinni(c,870,740,.84,t,tilt=-.14,mood=1,look=(-.7,1),brow=-.5)
    j=8*sin(t*26);pl=ease(e/.3)
    roti(c,540+j,1260,1.22,t,talk=lip(t,"R"),mood=-1,brow=-1,pull=pl*(.8+.2*sin(t*12)),look=(sin(t*9),.1))
    candle(c,540+j,862,1.02,t,rot=.10*sin(t*12),happy=True,mood=1,talk=.5*abs(sin(t*9)),arms=((-50,-90),(50,-90)))
    for m,sl,sk in((-1,"#2f6b4f","#a8693f"),(1,"#8a4be0","#c98857")):
        X=540+m*(360+10*sin(t*12));Y=1130
        line_(c,[(540+m*560,900),(540+m*600,1100),(540+m*520,1180),(X+m*40,Y)],sl,84,10);ell(c,X,Y,56,46);both(c,sk,20);rr(c,X-(66 if m>0 else 0),Y-36,66,26,13);both(c,sk,12);rr(c,X-(74 if m>0 else 0),Y-4,74,26,13);both(c,sk,12)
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
