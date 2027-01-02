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
# ---- story 21: घोंघे पर पार्सल? (a mustard field, a boastful orange van, a snail that carries a parcel all night to a boy with cold ears)
SUBY={1:1530,2:1500,3:1545,5:1530,6:1480,7:1535,8:1560,9:1520,10:1500}
INK="#2a1a2e"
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
ORG="#ff7a1f";ORG2="#d9520c";CRM="#fff3dc";SH="#7b4be0";SH2="#4f2aa8";PCH="#ffc9a3";PCH2="#f09a78";KR="#d9a066";KR2="#b0763f";RED="#e5303f"
def field(mode="day",hz=1000):
    """mustard field with a dirt road across the front; day, or a blue moonlit night"""
    q="f"+mode+str(hz)
    if q in BG:return BG[q]
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);d=mode=="day";r=random.Random(6)
    grad(c,0,0,0,hz,[(0,"#4cc3f2"),(1,"#d8f6ff")] if d else [(0,"#0c1244"),(1,"#39429a")]);c.paint()
    if d:cloud(c,210,620,1.5,"#ffffff",.95);cloud(c,900,720,1.2,"#ffffff",.9)
    else:
        for _ in range(110):col(c,"#ffffff",r.uniform(.3,1));circ(c,r.random()*W,r.random()*hz,r.uniform(1.5,5));c.fill()
    hill(c,hz-20,36,210,1.2,"#6fbf73" if d else "#1d2b66")
    for X,Y,R_ in((90,hz-30,70),(190,hz-10,50),(880,hz-20,64),(990,hz-40,84)):circ(c,X,Y,R_);both(c,"#3f9e58" if d else "#18245a",10)
    grad(c,0,hz,0,1300,[(0,"#ffe04a"),(1,"#f2b90f")] if d else [(0,"#5a6bb0"),(1,"#37458c")]);c.rectangle(0,hz,W,H);c.fill()
    for row in range(9):
        y=hz+18+row*(16+row*3.2)
        for i in range(44-row*3):
            x=r.random()*W;k=6+row*1.9;c.set_line_width(4+row*.5);col(c,"#4f9a3a" if d else "#22306f");c.move_to(x,y+k*3);c.line_to(x,y);c.stroke()
            for dx,dy in((-1,0),(1,0),(0,-1),(0,.7)):circ(c,x+dx*k*.8,y+dy*k*.8,k*.62);col(c,"#fff07a" if d and r.random()<.5 else "#ffd21f" if d else "#8fa0dd");c.fill()
    grad(c,0,1240,0,H,[(0,"#e0a873"),(1,"#a8683f")] if d else [(0,"#4a4a86"),(1,"#26265a")]);hill(c,1256,8,140,1,INK)
    grad(c,0,1240,0,H,[(0,"#e0a873"),(1,"#a8683f")] if d else [(0,"#4a4a86"),(1,"#26265a")]);c.rectangle(0,1262,W,H);c.fill()
    for _ in range(34):
        x,y=r.random()*W,1300+r.random()*600;ell(c,x,y,r.uniform(14,44),r.uniform(6,14));col(c,"#8a5433" if d else "#191a48",.5);c.fill()
    BG[q]=s;return s
def home():
    """early morning: lime-blue village wall with white painted patterns, a marigold-yellow door, a step"""
    if "hm" in BG:return BG["hm"]
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s)
    grad(c,0,0,0,1300,[(0,"#5f9fe0"),(1,"#9fd0f2")]);c.paint()
    col(c,"#ffffff",.75)
    for i in range(15):
        x=i*78;poly(c,[(x,250),(x+39,190),(x+78,250),(x+39,310)]);c.set_line_width(7);col(c,"#ffffff",.7);c.stroke();circ(c,x+39,250,9);c.fill()
    for i in range(28):circ(c,i*40+10,340,8);c.fill()
    rr(c,310,420,460,1000,30);both(c,"#fff3dc",24);rr(c,352,462,376,1000,18);both(c,"#8c2f6b",16)
    for m in(0,1):
        for j in range(3):rr(c,372+m*178,500+j*262,158,226,12);both(c,"#b3458c",11);circ(c,451+m*178,612+j*262,26);both(c,"#ffd23f",9)
    c.set_line_width(12);col(c,INK);c.move_to(540,470);c.line_to(540,1300);c.stroke()
    for x in(130,950):
        col(c,"#ffffff",.8)
        for a in range(8):ell(c,x+62*cos(a*pi/4),860+62*sin(a*pi/4),30,14,a*pi/4);c.fill()
        circ(c,x,860,24);col(c,"#ffd23f");c.fill();c.set_line_width(7);col(c,"#ffffff",.75);circ(c,x,860,116);c.stroke()
    grad(c,0,1250,0,H,[(0,"#f3c9a0"),(1,"#c98a62")]);c.rectangle(0,1262,W,H);c.fill();col(c,INK);c.rectangle(0,1254,W,11);c.fill()
    rr(c,230,1236,620,76,16);both(c,"#e88d62",20)
    BG["hm"]=s;return s
def parcel(c,x,y,s=1,rot=0,w=230,h=170,open_=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    if open_:
        for m in(-1,1):poly(c,[(m*w/2,-h),(m*(w/2+70),-h-46),(m*(w/2+20),-h-74),(m*(w/2-34),-h)]);both(c,KR2,15)
    rr(c,-w/2,-h,w,h,12);both(c,KR,18);col(c,KR2);c.rectangle(w/2-34,-h+9,26,h-18);c.fill()
    col(c,RED);c.rectangle(-w*.2,-h+6,34,h-12);c.fill();c.rectangle(-w/2+8,-h*.58,w-16,28);c.fill()
    rr(c,w*.06,-h*.36,w*.3,h*.26,6);col(c,"#ffffff");c.fill();c.set_line_width(5);col(c,INK,.7)
    for i in range(2):c.move_to(w*.1,-h*.28+i*14);c.line_to(w*.31,-h*.28+i*14);c.stroke()
    if not open_:
        for m in(-1,1):ell(c,-w*.2+17+m*34,-h-18,36,19,m*-.45);both(c,RED,12)
        circ(c,-w*.2+17,-h-8,15);both(c,"#ff7f86",10)
    c.restore();c.new_path()
def snail(c,x,y,s,t,rot=0,pack=1,talk=0,mood=.6,brow=0,look=(.3,0),shut=False,hide=0,spin=0,sweat=0,st=1):
    """घोंघा facing right; origin = ground under the shell, about 560 wide and 470 high with the parcel. hide 1 = head pulled in"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);w=7*sin(t*7)*st;n=1-hide
    hx,hy=210*n+40*hide,-175*n-40*hide
    if n>.15:
        for i,(ex,ey) in enumerate(((hx-40,hy-178),(hx+66,hy-170))):line_(c,[(hx-14+i*34,hy-30),(hx-16+i*34,hy-90),(ex,ey+80),(ex,ey+20)],PCH2 if i==0 else PCH,24,9)
    c.new_path();c.move_to(-330-w,0);c.curve_to(-250,-46,-150,-70,-30,-70);c.curve_to(60,-70,hx-92,-60,hx-84,hy);c.curve_to(hx-84,hy-104,hx+92,hy-104,hx+92,hy+4);c.curve_to(hx+92,hy+90,hx+70,-50,210*n+110+w,0);c.close_path();both(c,PCH,20)
    c.set_line_width(9);col(c,PCH2);c.set_line_cap(1)
    for i in range(7):c.move_to(-240+i*62+w,-10);c.line_to(-226+i*62+w,-26);c.stroke()
    c.save();c.translate(-50,-172);c.rotate(spin);circ(c,0,0,146);both(c,SH,22);c.save();circ(c,0,0,135);c.clip();col(c,SH2);circ(c,34,42,150);c.set_line_width(46);c.stroke();c.restore();c.new_path()
    c.set_line_width(21);c.set_line_cap(1);col(c,"#ffd23f")
    for i in range(70):
        a=i*.19;R_=106-i*1.42;(c.move_to if i==0 else c.line_to)(R_*cos(a+1.6),R_*sin(a+1.6))
    c.stroke();ell(c,-62,-76,34,14,-.7);col(c,"#ffffff",.65);c.fill();c.restore()
    if pack:
        line_(c,[(-150,-320),(-190,-220),(-176,-110),(-120,-62)],"#fff3dc",11,7);line_(c,[(50,-320),(92,-220),(84,-120),(30,-64)],"#fff3dc",11,7)
        parcel(c,-50,-308,1,.04*sin(t*7))
    if n>.15:
        for ex,ey in((hx-40,hy-178),(hx+66,hy-170)):
            circ(c,ex,ey,51);both(c,"#ffffff",18)
            if shut:col(c,PCH);circ(c,ex,ey,43);c.fill();c.set_line_width(10);col(c,INK);c.new_path();c.arc_negative(ex,ey+4,24,pi*.9,pi*.1);c.stroke()
            else:circ(c,ex+look[0]*19,ey+look[1]*19,23);col(c,INK);c.fill();circ(c,ex+look[0]*19+8,ey+look[1]*19-9,8);col(c,"#ffffff");c.fill()
        for m,ex in((-1,hx-40),(1,hx+66)):c.set_line_width(14);col(c,INK);c.move_to(ex-m*32,hy-246+brow*18);c.line_to(ex+m*34,hy-240-brow*18);c.stroke()
        ell(c,hx-46,hy+24,20,14);col(c,"#ff7d6b",.7);c.fill()
        if talk>.06:
            ell(c,hx+26,hy+14,34,14+32*talk);both(c,"#6b1a2c",10);ell(c,hx+26,hy+14+20*talk,20,12*talk);col(c,"#ff8b92");c.fill()
        else:c.set_line_width(11);col(c,INK);c.move_to(hx-8,hy+10);c.curve_to(hx+4,hy+10+mood*30,hx+44,hy+10+mood*30,hx+60,hy+6);c.stroke()
        if sweat:
            for i in range(3):q=(t*1.1+i*.33)%1;ell(c,hx-90-60*q,hy-60-90*q+120*q*q+i*20,10,16,.5);col(c,"#9fe3ff",1-q*.5);c.fill()
    c.restore();c.new_path()
def wheel(c,x,y,r,a):
    circ(c,x,y,r);both(c,"#39304a",18);circ(c,x,y,r*.5);both(c,CRM,11);c.save();c.translate(x,y);c.rotate(a)
    for i in range(4):c.rotate(pi/2);rr(c,r*.12,-6,r*.3,12,5);col(c,INK);c.fill()
    c.restore()
def vanf(c,x,y,s,t,rot=0,talk=0,arms=None,lights=0,**f):
    """वैन from the front: windscreen eyes, a bumper mouth; origin = ground centre, 660 wide, 800 high"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    for m in(-1,1):rr(c,m*236-62,-130,124,140,30);both(c,"#39304a",20)
    c.new_path();c.move_to(-320,-80);c.line_to(-324,-420);c.curve_to(-310,-770,-250,-800,0,-800);c.curve_to(250,-800,310,-770,324,-420);c.line_to(320,-80);c.close_path();both(c,ORG,26)
    for m in(-1,1):rr(c,m*362-34,-500,68,120,26);both(c,ORG2,18)
    rr(c,-130,-846,260,66,22);both(c,CRM,18);col(c,KR2);[(poly(c,[(X,-834),(X+26,-813),(X,-792),(X+14,-813)]),c.fill()) for X in(-62,-18,26)]
    c.new_path();c.move_to(-262,-416);c.curve_to(-262,-680,-230,-716,0,-716);c.curve_to(230,-716,262,-680,262,-416);c.close_path();both(c,"#c9f0fb",20)
    poly(c,[(-200,-430),(-120,-700),(-60,-706),(-140,-430)]);col(c,"#ffffff",.55);c.fill()
    eyes(c,0,-545,1.75,62,t,**f)
    col(c,CRM);c.rectangle(-309,-372,618,38);c.fill()
    for m in(-1,1):
        if lights:glow(c,m*236,-250,190,"#fff6a8",.9)
        circ(c,m*236,-250,54);both(c,"#fff6b0",18);ell(c,m*216,-268,16,11,.6);col(c,"#ffffff");c.fill()
    h=34+96*talk;rr(c,-150,-300,300,h+40,40);both(c,ORG2,16);rr(c,-122,-282,244,h,min(30,h/2));both(c,"#5b1426",12)
    if talk>.3:ell(c,0,-282+h-16,62,15);col(c,"#ff8b92");c.fill();rr(c,-80,-278,160,18,6);col(c,"#ffffff");c.fill()
    rr(c,-344,-132,688,62,28);both(c,"#dfe3ee",20)
    if arms:
        for m,hh in zip((-1,1),arms):
            if hh:line_(c,[(m*320,-330),(m*430,-260),(hh[0]+m*20,hh[1]+150),hh],ORG,38,11);circ(c,hh[0],hh[1],48);both(c,"#ffffff",20)
    c.restore();c.new_path()
def eyes(c,x,y,s,gap,t,look=(0,0),brow=0,blink=False,mood=0):
    c.save();c.translate(x,y);c.scale(s,s);c.set_line_cap(1)
    for m in(-1,1):
        if blink:c.set_line_width(8);col(c,INK);c.move_to(m*gap-28,6);c.line_to(m*gap+28,6);c.stroke()
        else:ell(c,m*gap,0,37,44);both(c,"#ffffff",9);circ(c,m*gap+look[0]*15,look[1]*18,19);col(c,INK);c.fill();circ(c,m*gap+look[0]*15+7,look[1]*18-8,7);col(c,"#ffffff");c.fill()
        c.set_line_width(13);col(c,INK);c.move_to(m*(gap-26),-58+brow*16);c.line_to(m*(gap+28),-58-brow*14);c.stroke()
    c.restore();c.new_path()
def vans(c,x,y,s,t,d=1,rot=0,talk=0,wob=1,door=0,**f):
    """वैन from the side, driving right (d=1); origin = ground centre, 900 long, 520 high"""
    c.save();c.translate(x,y+4*sin(t*31)*wob);c.rotate(rot);c.scale(s*d,s)
    c.new_path();c.move_to(-440,-90);c.line_to(-440,-470);c.curve_to(-440,-520,-420,-530,-380,-530);c.line_to(150,-530);c.curve_to(290,-530,330,-420,370,-320);c.curve_to(450,-300,470,-260,466,-90);c.close_path();both(c,ORG,26)
    col(c,CRM);c.rectangle(-427,-262,870,38);c.fill()
    rr(c,-385,-470,420,180,20);both(c,ORG2,14);col(c,CRM);[(poly(c,[(X,-430),(X+62,-380),(X,-330),(X+30,-380)]),c.fill()) for X in(-310,-215,-120)]
    c.new_path();c.move_to(86,-300);c.line_to(86,-484);c.line_to(160,-484);c.curve_to(240,-476,276,-400,310,-300);c.close_path();both(c,"#c9f0fb",16)
    eyes(c,186,-376,.95,44,t,**f)
    circ(c,436,-200,34);both(c,"#fff6b0",15);h=22+60*talk;rr(c,300,-196,104,h,min(20,h/2));both(c,"#5b1426",11)
    if door:
        rr(c,-470,-480,40,370,10);both(c,"#5a2436",14);poly(c,[(-460,-470),(-580,-430),(-580,-110),(-460,-110)]);both(c,ORG2,18)
    rr(c,-470,-120,960,50,22);both(c,"#dfe3ee",17)
    for X in(-250,270):wheel(c,X,-70,84,t*18*wob)
    c.restore();c.new_path()
SKN="#a8683f";SKN2="#8a5030"
def chiku(c,x,y,s,t,arms=(None,None),talk=0,tilt=0,cold=0,cap=0,foot=560,shut=False,**f):
    """front view of चीकू: big ears (red with cold), spiky hair, lime jumper with a zigzag; origin = chin"""
    c.save();c.translate(x+(3*sin(t*60) if cold else 0),y);c.scale(s,s)
    for m in(-1,1):rr(c,m*70-54,300,108,foot-320,26);both(c,"#3d3f7a",20);ell(c,m*82,foot-8,76,38);both(c,RED,18)
    c.new_path();c.move_to(-74,10);c.curve_to(-170,24,-190,90,-196,190);c.line_to(-200,380);c.line_to(200,380);c.line_to(196,190);c.curve_to(190,90,170,24,74,10);c.close_path();both(c,"#b7dc3c",22)
    for j,k in((170,"#ffffff"),(215,"#e5303f")):
        c.new_path();c.set_line_width(18);col(c,k)
        for i in range(10):(c.move_to if i==0 else c.line_to)(-171+i*38,j+(18 if i%2 else -18))
        c.stroke()
    rr(c,-70,-18,140,56,26);both(c,"#8fb52a",16)
    c.save();c.rotate(tilt)
    for m in(-1,1):
        if not cap:circ(c,m*172,-120,48);both(c,"#ef6a5a" if cold else SKN,18);circ(c,m*172,-120,20);col(c,"#c9403c" if cold else SKN2);c.fill()
    if not cap:
        poly(c,[(-170,-150),(-196,-250),(-136,-240),(-140,-320),(-72,-284),(-40,-356),(6,-296),(60,-350),(80,-284),(146,-306),(138,-236),(192,-240),(170,-150)]);both(c,"#241826",18)
    ell(c,0,-126,164,150);both(c,SKN,20)
    if not cap:
        c.save();ell(c,0,-126,175,161);c.clip();poly(c,[(-160,-186),(-120,-176),(-90,-212),(-50,-172),(-10,-216),(36,-172),(74,-212),(112,-174),(160,-186),(150,-245),(90,-292),(-90,-292),(-150,-245),(-160,-186)]);col(c,"#241826");c.fill();c.restore();c.new_path()
    for m in(-1,1):ell(c,m*106,-70,28,18);col(c,"#ff6a55",.55);c.fill()
    face(c,0,-116,1.1,gap=62,talk=talk,blink=shut,**f);ell(c,0,-76,20,15);col(c,"#e0604c" if cold else SKN2);c.fill()
    if cap:
        for m in(-1,1):
            c.new_path();c.move_to(m*120,-210);c.curve_to(m*196,-180,m*204,-90,m*186,-50);c.curve_to(m*160,-34,m*132,-60,m*128,-110);c.close_path();both(c,RED,18);c.set_line_width(9);col(c,CRM);c.move_to(m*176,-44);c.line_to(m*176,30);c.stroke();circ(c,m*176,44,24);both(c,CRM,13)
        c.new_path();c.move_to(-172,-196);c.curve_to(-176,-400,176,-400,172,-196);c.close_path();both(c,RED,22)
        col(c,CRM)
        for i in range(5):X=-112+i*56;poly(c,[(X,-312),(X+20,-284),(X,-256),(X-20,-284)]);c.fill()
        rr(c,-188,-234,376,66,30);both(c,CRM,18);circ(c,0,-366,48);both(c,CRM,18)
    c.restore()
    for m,h in zip((-1,1),arms):
        if h:
            bx,by=(m*190+h[0])/2+m*56,(110+h[1])/2+60;line_(c,[(m*160,100),(bx,by),(bx,by),h],"#b7dc3c",60,11);circ(c,h[0],h[1],42);both(c,SKN,20)
    c.restore();c.new_path()
def puff(c,x,y,r,a,k="#fff0d8"):
    for dx,dy,q in((-.7,.1,.6),(0,-.3,.8),(.7,.1,.6)):circ(c,x+dx*r,y+dy*r,r*q);col(c,k,a);c.fill()
def speed(c,t,y0,y1,k="#ffffff",a=.8,n=12):
    c.set_line_cap(1)
    for i in range(n):
        r=random.Random(i);x=(r.random()*1600-t*2600*r.uniform(.7,1.2))%1700-300;y=lerp(y0,y1,r.random());c.set_line_width(r.uniform(6,13));col(c,k,a);c.move_to(x,y);c.line_to(x+r.uniform(120,300),y);c.stroke()
def star_(c,x,y,r,k):
    poly(c,[(x+(r if i%2==0 else r*.45)*sin(i*pi/4),y-(r if i%2==0 else r*.45)*cos(i*pi/4)) for i in range(8)]);col(c,k);c.fill()
def s1(c,t):
    """ground level: the van has braked right behind a snail with a parcel on its back"""
    p=u(t,1);paint(c,field(),0,0,1.0);zoom(c,1+.05*ease(p),540,1200);k=ease(t/.22)
    vanf(c,765,1265,.82,t,rot=-.05*(1-k)+.012*sin(t*22),talk=max(lip(t,"V"),.75 if t<.12 else 0),look=(-.7,.9),brow=-.75,lights=1)
    for i in range(3):q=(t*1.3+i*.33)%1;puff(c,1010+40*i,1300-60*q,50+60*q,.7*(1-q))
    snail(c,lerp(282,306,p),1385,1.04,t,look=(.7,0) if t<.8 else (.9,-.7),brow=.5,mood=.1)
    c.identity_matrix();c.save();c.translate(540,345);c.rotate(.035);rr(c,-480,-165,960,330,26);both(c,"#ffffff",26);col(c,RED)
    for i in range(17):poly(c,[(-462+i*56,-150),(-434+i*56,-150),(-448+i*56,-122),(-476+i*56,-122)]);c.fill();poly(c,[(-462+i*56,124),(-434+i*56,124),(-448+i*56,152),(-476+i*56,152)]);c.fill()
    text(c,"घोंघे पर पार्सल?",0,48,142,940,fg="#3a1a78",st="#ffffff",stroke=4);c.restore()
def s2(c,t):
    """close on the snail: it marches on, it will not be stopped"""
    p=u(t,2);e=t-ST[2];paint(c,field(),-60*p,-120,1.5,540,1100);snail(c,lerp(400,500,p),1340-10*abs(sin(t*9)),1.75,t,rot=-.02+.02*sin(t*9),talk=lip(t,"G"),look=(.9,.1),brow=.9,mood=-.2)
    for i in range(3):q=(t*1.4+i*.33)%1;puff(c,80-60*q,1330-40*q,26+40*q,.7*(1-q))
def s3(c,t):
    """side: the van tears past laughing, the snail pulls its head in and spins like a top"""
    p=u(t,3);e=t-ST[3];D=EN[3]-ST[3];paint(c,field(),0,0,1)
    k=clamp((e-D*.52)/.55);X=lerp(430,470,e/(D*.52))+1500*k*k;speed(c,t,640,1230,a=.75 if k>0 else .35)
    vans(c,X,1235,1.02,t,rot=-.05*k+.025*sin(t*16),talk=lip(t,"V"),look=(-.5,.9),brow=-.4,wob=.5+k)
    for i in range(6):q=(t*1.6+i*.17)%1;puff(c,X-470-170*q,1215-90*q,40+80*q,.8*(1-q))
    h=ease((e-D*.55)/.15);sp=(e-D*.55)*17 if h>0 else 0
    snail(c,380+12*h*sin(t*40),1425-60*abs(sin(t*9))*h,.66,t,hide=h,spin=sp,rot=.14*h*sin(t*17),look=(-.3,-1),brow=-.9,mood=-.5,sweat=1-h)
def s4(c,t):
    """night: up a steep slope under a huge moon, a silver trail behind"""
    p=u(t,4);e=t-ST[4];paint(c,field("night",1500),0,0);glow(c,690,560,700,"#cfd8ff",.55);circ(c,690,560,300);col(c,"#fff7d6");c.fill()
    for x,y,r in((600,470,44),(780,640,60),(740,430,26),(560,650,30)):circ(c,x,y,r);col(c,"#f0dfae",.8);c.fill()
    an=-.42;poly(c,[(-50,1420),(1130,1420-1180*.4466),(1130,2000),(-50,2000)]);both(c,"#241f5e",22)
    c.set_line_cap(1);r=random.Random(2)
    for i in range(30):x=r.random()*W;y=1440-x*.4466+r.random()*560+30;c.set_line_width(7);col(c,"#3c3a8c",.8);c.move_to(x,y);c.line_to(x-8,y-26);c.move_to(x,y);c.line_to(x+12,y-22);c.stroke()
    X=lerp(330,520,ease(p));Y=1408-(X+50)*.4466
    c.set_line_width(22);g=C.LinearGradient(-50,0,X,0);g.add_color_stop_rgba(0,.8,.9,1,.1);g.add_color_stop_rgba(1,.85,.95,1,.95);c.set_source(g);c.move_to(-50,1406);c.line_to(X-180,Y+80);c.stroke()
    for i in range(7):q=i/7;star_(c,(X-200)*q,1400-((X-200)*q+50)*.4466,15*abs(sin(t*4+i)),"#ffffff")
    snail(c,X,Y-4,1.12,t,rot=an,talk=lip(t,"G"),look=(.8,-.6),brow=.8,mood=.2,sweat=1)
    for i in range(12):r=random.Random(i+40);x=r.random()*W+50*sin(t*1.3+i);y=900+r.random()*900+40*sin(t*1.7+i*2);a=.5+.5*sin(t*4+i);glow(c,x,y,46,"#e9ff7a",.8*a);circ(c,x,y,6);col(c,"#fbffd0",a);c.fill()
def s5(c,t):
    """morning at Chiku's door: the van is there, its back is empty, the boy's ears are red with cold"""
    p=u(t,5);e=t-ST[5];paint(c,home());zoom(c,1+.06*ease(p),540,1000)
    chiku(c,262,870,1.0,t,arms=((-60,190),(60,190)),cold=1,look=(.9,-.3),brow=-.9,mood=-.9,foot=470)
    for i in range(2):q=(t*.8+i*.5)%1;puff(c,330+120*q,810-40*q,18+34*q,.75*(1-q),"#ffffff")
    vanf(c,750,1385,.80,t,rot=.03*sin(t*12),talk=lip(t,"V"),arms=((-330,-900+22*sin(t*14)),(330,-900-22*sin(t*14))),look=(.9*sin(t*6),-.2),brow=-1)
    for i in range(3):text(c,"?",560+i*190,500-30*abs(sin(t*5+i)),150,300,fg="#ffe14d",st=INK,stroke=20)
def s6(c,t):
    """doorstep, from the ground: first two eyes, then the whole snail rises over the edge with the sun behind"""
    p=u(t,6);e=t-ST[6];grad(c,0,0,0,H,[(0,"#ffb35c"),(.6,"#fff0b8"),(1,"#ffe08a")]);c.paint();rays(c,560,900,t*3,.55);glow(c,560,900,700,"#ffffff",.9)
    k=ease(e/.42);snail(c,470,lerp(1750,1335,k)-26*sin(pi*clamp((e-.3)/.3)),1.5,t,talk=lip(t,"G"),look=(.2,0),brow=-.4,mood=1)
    c.rectangle(-20,1335,1120,700);both(c,"#e88d62",26);col(c,"#ffb48a");c.rectangle(0,1349,W,26);c.fill();col(c,"#ffffff",.8)
    for i in range(10):x=40+i*112;poly(c,[(x,1690),(x+46,1630),(x+92,1690),(x+46,1750)]);c.fill()
    for i in range(7):a=i*.9+t;star_(c,540+440*cos(a),850+380*sin(a),30*abs(sin(t*5+i)),"#ffffff")
def s7(c,t):
    """memory: the van jumps over a pothole, the parcel flies out, the snail looks up"""
    p=u(t,7);e=t-ST[7];D=EN[7]-ST[7];paint(c,field());k=clamp(e/(D*.95))
    ell(c,520,1330,190,40);both(c,"#6b3f2a",16);ell(c,520,1342,150,24);col(c,"#4a2a20");c.fill()
    j=sin(pi*clamp((k-.12)/.4));vans(c,lerp(430,1250,k**1.5),1255-170*j,.88,t,rot=-.16*j,look=(.9,0),brow=.4,mood=.5,door=k>.14)
    q=clamp((e-.3)/.8)
    if q>0:
        x=lerp(260,250,q);y=lerp(930,1180,q*q)-230*sin(pi*q*.9);parcel(c,x,y+40,1.05,-.1+1.1*sin(pi*q)*(1-q)*2)
        if q<1:
            for i in range(3):c.set_line_width(10);col(c,"#ffffff",.8);c.move_to(x-60+i*60,y-230);c.line_to(x-60+i*60,y-290);c.stroke()
    snail(c,300,1420,.92,t,pack=0,look=(-.3,-1),brow=-1,mood=-.2)
    # soft white frame: this already happened
    c.push_group();col(c,"#ffffff");c.rectangle(0,0,W,H);rr(c,46,150,W-92,1500,110);c.set_fill_rule(1);c.fill();c.pop_group_to_source();c.paint_with_alpha(.9);c.set_fill_rule(0)
def s8(c,t):
    """the box is open: father's red cap is on, no more cold ears"""
    p=u(t,8);e=t-ST[8];paint(c,home(),0,0,1.35,540,760);glow(c,540,720,800,"#fff6c8",.65);zoom(c,1+.06*ease(p),540,900)
    k=ease((e-.5)/.25)
    chiku(c,540,940+(-16*abs(sin(t*9)) if k>=1 else 0),1.5,t,arms=((-150,lerp(150,-250,k)+(10*sin(t*14))),(150,lerp(150,-250,k)-(10*sin(t*14)))) if k<1 or e<1.2 else ((-120,210),(120,210)),cap=k>.5,talk=lip(t,"C"),look=(0,.8*(1-k)),brow=-.6,mood=1,tilt=.05*sin(t*6),cold=k<.3)
    parcel(c,540,1440,1.5,0,open_=1)
    for i in range(9):q=(e*.8+i*.11)%1;a=pi+pi*(i+.5)/9;star_(c,540+(260+330*q)*cos(a),1180+(300+620*q)*sin(a),34*sin(pi*q),("#ffd23f","#ffffff","#ff7f86")[i%3])
def s9(c,t):
    """quiet: the snail looks at us on the boy's palm, close"""
    p=u(t,9);paint(c,home(),0,-60,1.6,540,760);glow(c,540,900,820,"#fff3c0",.8);zoom(c,1+.06*ease(p),540,1000)
    chiku(c,540,700,1.25,t,cap=1,look=(0,1),brow=-.6,mood=1,tilt=.06*sin(t*2.2),shut=blink(t,.5))
    for m in(-1,1):line_(c,[(540+m*230,830),(540+m*420,1050),(540+m*420,1300),(540+m*190,1330)],"#b7dc3c",84,13)
    snail(c,520,1290,1.22,t,pack=0,talk=lip(t,"G"),look=(0,.1),brow=-.5,mood=1,shut=blink(t,1.1))
    c.new_path();c.move_to(200,1300);c.curve_to(300,1270,780,1270,880,1300);c.curve_to(880,1420,700,1450,540,1420);c.curve_to(380,1450,200,1420,200,1300);c.close_path();both(c,SKN,24)
    c.set_line_width(10);col(c,SKN2);c.move_to(540,1300);c.line_to(540,1410)
    for m in(-1,1):
        for i in(0,1):c.move_to(540+m*(130+i*84),1330);c.line_to(540+m*(100+i*84),1400)
    c.stroke()
def s10(c,t):
    """the van takes the snail home on its roof, very fast"""
    p=u(t,10);e=t-ST[10];paint(c,field(),-60*p,0,1.12,540,1100);speed(c,t,520,1230,a=.7,n=16);b=10*sin(t*26);r=.03*sin(t*13)
    vans(c,500,1300+b,1.08,t,rot=r,look=(.1,-1),brow=-.5,mood=1)
    snail(c,430-10*sin(t*9),738+b,.84,t,rot=-.16+.07*sin(t*15),pack=0,talk=lip(t,"G"),look=(.5+.3*sin(t*20),0),brow=-1,mood=-.6,sweat=1)
    for i in range(6):q=(t*2+i*.17)%1;puff(c,60-150*q,1290-90*q,36+70*q,.8*(1-q))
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
