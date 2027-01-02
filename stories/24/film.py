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
# ---- story 24: धुंध में पतंग? (a foggy beach at night; a fisherman's girl flies a patched kite with a lantern so that her father's boat finds the shore)
SUBY={k:1570 for k in range(1,10)};SUBY[1]=1600;SUBY[8]=1650
INK="#0d2338"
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
PK="#ff4f79";PK2="#ffb02e";RAIN="#ffd21f";RAIN2="#e0a500";RED="#f0522d";RED2="#c2371a"
def checks(c,x0,y0,w,h,z=34):
    """papa's shirt cloth, also the patch on the kite"""
    col(c,"#eaf7ff");c.rectangle(x0,y0,w,h);c.fill();col(c,"#2f7fd0",.55)
    for i in range(int(w/z/2)+1):c.rectangle(x0+i*2*z,y0,z,h);c.fill()
    for i in range(int(h/z/2)+1):c.rectangle(x0,y0+i*2*z,w,z);c.fill()
def lantern(c,x,y,s,t,rot=0,g=1):
    c.save();c.translate(x,y);c.rotate(rot);glow(c,0,50*s,330*s*g,"#ffc34d",.95);c.scale(s,s)
    c.set_line_width(8);col(c,INK);c.move_to(0,-34);c.line_to(0,0);c.stroke()
    c.new_path();c.move_to(-34,4);c.curve_to(-74,40,-74,80,-34,112);c.line_to(34,112);c.curve_to(74,80,74,40,34,4);c.close_path();both(c,"#ffdc6b",15)
    ell(c,0,60,26,36);col(c,"#fffbe0",.9+.1*sin(t*11));c.fill();rr(c,-40,-8,80,18,7);both(c,RED2,10);rr(c,-40,104,80,18,7);both(c,RED2,10);c.restore();c.new_path()
def patang(c,x,y,s,t,rot=0,talk=0,mood=.3,brow=0,tail=1,lamp=True,wave=1,tailrot=0,**f):
    """पतंग: pink and amber diamond with a checked patch; origin = centre, about 500 high"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    if tail:
        c.save();c.translate(0,262);c.rotate(tailrot-rot*.7);P=[(wave*34*sin(q/20*7-t*6)*q/20,q/20*330*tail) for q in range(21)]
        for w,k in((20,INK),(9,"#ffffff")):c.new_path();[c.line_to(*p_) for p_ in P];c.set_line_width(w);c.set_line_join(1);col(c,k);c.stroke()
        for i,k in((5,"#27c3b0"),(10,PK2),(15,PK)):
            X,Y=P[i]
            for m in(-1,1):poly(c,[(X,Y),(X+m*50,Y-24),(X+m*50,Y+24)]);both(c,k,12)
        if lamp:lantern(c,*P[20],.9,t,.2*sin(t*5))
        c.restore();c.new_path()
    D=[(0,-270),(215,-20),(0,262),(-215,-20)]
    poly(c,D);both(c,PK,26);c.save();poly(c,D);c.clip();col(c,PK2);poly(c,[(0,-280),(230,-20),(110,-20),(0,-150),(-110,-20),(-230,-20)]);c.fill()
    col(c,"#ff86a4");poly(c,[(0,262),(-215,-20),(-170,-20),(0,200)]);c.fill()
    c.restore();c.set_line_width(9);col(c,"#8c2a45",.55);c.move_to(0,-260);c.line_to(0,250);c.stroke()
    c.save();c.translate(108,-96);c.rotate(.72);c.rectangle(-58,-50,116,100);both(c,"#eaf7ff",14);c.save();c.rectangle(-58,-50,116,100);c.clip();checks(c,-58,-50,116,100,19);c.restore();c.new_path();c.set_dash([13,11]);c.set_line_width(7);col(c,"#ffffff");c.rectangle(-70,-62,140,124);c.stroke();c.set_dash([]);c.restore();c.new_path()
    for m in(-1,1):eye(c,m*60,-6,42,**f);ell(c,m*112,48,22,14);col(c,"#ffd0da",.9);c.fill()
    brows(c,-78,60,28,brow);mouth(c,0,82,1.15,talk,mood);c.restore();c.new_path()
def crab(c,x,y,s,t,talk=0,mood=.4,st=(0,0),claws=(0,0),brow=0,hang=0,**f):
    """केकड़ा: origin = body centre; st = extra length of the two eye stalks, claws = how far each claw is lifted"""
    c.save();c.translate(x,y);c.scale(s,s)
    for m in(-1,1):
        for i in range(3):
            w=12*sin(t*9+i*2+m);line_(c,[(m*130,50+i*26),(m*(215+i*4),20+i*40),(m*(238-i*14),60+i*36),(m*(232-i*26)+w*.4,(136+i*26) if not hang else 150+i*40+w)],RED2,20,8)
        cl=claws[(m+1)//2];hx,hy=m*(250-40*cl),-30-190*cl;line_(c,[(m*150,-10),(m*235,20),(m*270,-10),(hx,hy+40)],RED,30,9)
        c.save();c.translate(hx,hy);c.rotate(m*(.25-.15*cl)+.07*sin(t*8));o=.32+.16*sin(t*8+m)
        for sgn in(-1,1):
            c.save();c.rotate(sgn*o);c.new_path();c.move_to(0,42);c.curve_to(sgn*78,20,sgn*84,-66,sgn*16,-112);c.curve_to(sgn*26,-60,sgn*10,-20,0,42);c.close_path();both(c,RED,15);c.restore()
        c.restore();c.new_path()
    for m in(-1,1):line_(c,[(m*56,-90),(m*58,-120),(m*66,-140-st[(m+1)//2]*.5),(m*66,-165-st[(m+1)//2])],RED2,20,8)
    c.new_path();c.move_to(-190,0);c.curve_to(-200,-130,200,-130,190,0);c.curve_to(170,120,-170,120,-190,0);c.close_path();both(c,RED,22)
    for X,Y,r in((-112,-52,14),(-76,-74,9),(112,-52,14),(80,-76,9),(0,-82,10)):circ(c,X,Y,r);col(c,"#ff9a6b");c.fill()
    for m in(-1,1):ell(c,m*122,26,24,15);col(c,"#ffb08a",.8);c.fill()
    for m in(-1,1):eye(c,m*66,-196-st[(m+1)//2],46,**f)
    if st[0]<5:c.save();c.translate(0,-196);brows(c,-72,66,30,brow,14);c.restore()
    mouth(c,0,22,1.5,talk,mood);c.restore();c.new_path()
def bitiya(c,x,y,s,t,tilt=0,talk=0,mood=.5,brow=0,hands=None,legs=True,hood=1,tear=0,wind=1,**f):
    """बिटिया: round face in a big yellow raincoat, two loose wisps of hair; origin = chin; hands in own coordinates"""
    S1="#b87647";S2="#96592f";c.save();c.translate(x,y);c.scale(s,s);fl=16*sin(t*9)*wind
    if legs:
        for m in(-1,1):rr(c,m*62-36,470,72,160,20);both(c,"#234a7a",17);c.new_path();c.move_to(m*62-44,590);c.line_to(m*62+44,590);c.line_to(m*62+(44 if m<0 else 74),672);c.line_to(m*62-(44 if m>0 else 74),672);c.close_path();both(c,"#e5484d",17)
    c.new_path();c.move_to(-80,10);c.curve_to(-170,60,-190,300,-226,520+fl*.4);c.curve_to(-120,548,-40,530+fl,20,540);c.curve_to(100,552+fl,170,540,232,514+fl);c.curve_to(190,300,170,60,80,10);c.close_path();both(c,RAIN,22)
    c.set_line_width(9);col(c,RAIN2);c.move_to(0,70);c.line_to(4,532);c.stroke()
    for i in range(3):circ(c,30,150+i*120,15);both(c,"#ffffff",11)
    for m in(-1,1):rr(c,m*112-44,330,88,80,14);both(c,RAIN,11)
    c.save();c.rotate(tilt)
    if hood:
        c.new_path();c.move_to(-188,-60);c.curve_to(-230,-330,-90,-400,10,-404);c.curve_to(110,-400,230,-330,188,-60);c.curve_to(160,50,-160,50,-188,-60);c.close_path();both(c,RAIN,22)
        ell(c,0,-142,160,166);both(c,RAIN2,14)
    else:
        line_(c,[(-150,-180),(-250,-120),(-210,20),(-236,90)],"#22182c",50);line_(c,[(150,-180),(250,-120),(210,20),(236,90)],"#22182c",50)
        for m in(-1,1):circ(c,m*226,20,24);both(c,"#e5484d",13)
        ell(c,0,-170,186,180);both(c,"#22182c",20)
    ell(c,0,-128,146,140);col(c,S1);c.fill()
    c.save();ell(c,0,-136,148,148);c.clip();col(c,"#22182c");c.new_path();c.move_to(-170,-130);c.curve_to(-120,-180,-80,-236,-20,-262);c.curve_to(50,-196,120,-190,170,-130);c.line_to(170,-330);c.line_to(-170,-330);c.close_path();c.fill();c.restore();c.new_path()
    if wind:line_(c,[(-60,-262),(-20,-300),(70,-250),(110+fl,-216)],"#22182c",13,0)
    for m in(-1,1):eye(c,m*60,-118,35,**f);ell(c,m*100,-62,26,17);col(c,"#ff6f61",.55);c.fill()
    brows(c,-180,60,25,brow,12);ell(c,0,-76,15,11);col(c,S2);c.fill();mouth(c,0,-32,1,talk,mood)
    if tear:
        for m in(-1,1):q=(t*.6+(m>0)*.45)%1;ell(c,m*(74+10*q),-74+70*q,10,14);col(c,"#a8ebff",1-q*.6);c.fill()
    c.restore()
    for m,h in zip((-1,1),hands or()):
        if h:line_(c,[(m*120,110),(m*(190),200),(h[0]+m*40,h[1]+110),h],RAIN,70,10);circ(c,*h,40);both(c,S1,18)
    c.restore();c.new_path()
def papa(c,x,y,s,t,tilt=0,talk=0,mood=.3,brow=0,hands=None,tear=0,**f):
    """पापा: fisherman, red checked gamchha on the head, stubble, the blue checked shirt the patch was cut from; origin = chin"""
    S1="#9a5c36";S2="#7a4323";c.save();c.translate(x,y);c.scale(s,s)
    def sh():c.new_path();c.move_to(-84,10);c.curve_to(-220,40,-250,140,-262,320);c.line_to(-250,900);c.line_to(250,900);c.line_to(262,320);c.curve_to(250,140,220,40,84,10);c.close_path()
    sh();both(c,"#eaf7ff",22);c.save();sh();c.clip();checks(c,-270,0,540,900,30);c.restore();c.new_path();poly(c,[(-84,6),(0,130),(84,6)]);both(c,S2,14);rr(c,-54,-40,108,90,26);both(c,S2,16)
    c.save();c.rotate(tilt)
    for m in(-1,1):ell(c,m*164,-118,30,40);both(c,S2,17)
    c.new_path();c.move_to(-164,-170);c.curve_to(-184,-60,-120,30,0,30);c.curve_to(120,30,184,-60,164,-170);c.curve_to(150,-320,-150,-320,-164,-170);both(c,S1,20)
    c.save();c.new_path();c.move_to(-160,-90);c.curve_to(-150,-20,-110,26,0,26);c.curve_to(110,26,150,-20,160,-90);c.curve_to(110,-46,60,-62,0,-62);c.curve_to(-60,-62,-110,-46,-160,-90);c.close_path();col(c,"#2c2230",.55);c.fill();c.restore()
    c.new_path();c.move_to(-182,-176);c.curve_to(-210,-350,-60,-372,0,-366);c.curve_to(80,-372,214,-340,182,-176);c.curve_to(90,-226,-90,-226,-182,-176);c.close_path();both(c,"#e5484d",20)
    c.save();c.new_path();c.move_to(-182,-176);c.curve_to(-210,-350,-60,-372,0,-366);c.curve_to(80,-372,214,-340,182,-176);c.curve_to(90,-226,-90,-226,-182,-176);c.close_path();c.clip();c.set_line_width(9);col(c,"#ffffff",.8)
    for i in range(-4,5):c.move_to(i*52-60,-380);c.line_to(i*52+60,-160);c.move_to(i*52+60,-380);c.line_to(i*52-60,-160)
    c.stroke();c.restore();c.new_path();line_(c,[(176,-210),(240,-220),(250,-150),(286+10*sin(t*8),-120)],"#e5484d",30,8)
    for m in(-1,1):eye(c,m*62,-122,35,**f)
    brows(c,-184,62,28,brow,17);ell(c,0,-76,26,19);col(c,S2);c.fill();mouth(c,0,-26,1.1,talk,mood)
    if tear:
        for m in(-1,1):q=(t*.6+(m>0)*.45)%1;ell(c,m*(76+10*q),-76+74*q,10,14);col(c,"#a8ebff",1-q*.6);c.fill()
    c.restore()
    for m,h in zip((-1,1),hands or()):
        if h:line_(c,[(m*200,110),(m*280,220),(h[0]+m*50,h[1]+120),h],"#8fbfe8",84,10);circ(c,*h,46);both(c,S1,18)
    c.restore();c.new_path()
# ---- places
def surf(k,fn):
    if k not in BG:s=C.ImageSurface(C.FORMAT_RGB24,W,H);fn(C.Context(s));BG[k]=s
    return BG[k]
def fogband(c,y,h,k,a,t,sp,seed):
    r=random.Random(seed)
    for i in range(9):
        x=(r.random()*1700+t*sp)%1700-310;rx=r.uniform(260,430);Y=y+r.uniform(-h,h);c.save();c.translate(x,Y);c.scale(1,.30);glow(c,0,0,rx,k,a);c.restore()
def waves(c,t,y,k1,k2,foam="#eafffb",rows=6,gap=62):
    for j in range(rows):
        Y=y+j*gap*(1+.16*j);col(c,mix(k1,k2,j/(rows-1)));c.new_path();c.move_to(-60,H);c.line_to(-60,Y)
        for i in range(8):X=-60+i*160+50*sin(t*1.3+j);c.curve_to(X+40,Y-26-j*4,X+100,Y-26-j*4,X+160,Y)
        c.line_to(W+300,H);c.close_path();c.fill_preserve();c.set_line_width(7);col(c,foam,.4);c.stroke()
def mix(a,b,x):
    A,B=rgb(a),rgb(b);return "#"+"".join("%02x"%int(255*lerp(A[i],B[i],clamp(x))) for i in range(3))
def nightsea(c,t,sea=900,sand=1230):
    def f(q):
        grad(q,0,0,0,1100,[(0,"#0b3a52"),(.6,"#2b8a92"),(1,"#9fdccb")]);q.paint()
    paint(c,surf("ns",f));fogband(c,420,170,"#d8fff2",.35,t,26,2);waves(c,t,sea,"#3fa6a2","#14576c",rows=5,gap=54);fogband(c,sea-10,70,"#e6fff6",.75,t,45,4)
    c.new_path();c.move_to(-20,sand);c.curve_to(300,sand-50+10*sin(t*1.5),700,sand+40,1120,sand-10);c.line_to(1120,H);c.line_to(-20,H);c.close_path();col(c,"#eafffb");c.set_line_width(26);c.stroke_preserve();grad(c,0,sand,0,H,[(0,"#c9a878"),(1,"#7d6a68")]);c.fill()
    r=random.Random(6)
    for i in range(40):ell(c,r.random()*W,sand+60+r.random()*620,r.uniform(4,11),4);col(c,"#8d7257",.6);c.fill()
def windl(c,t,a=.7,d=1,n=11,y0=150,y1=1300):
    r=random.Random(7);c.set_line_cap(1);c.set_line_width(9)
    for i in range(n):
        q=(t*1.5*r.uniform(.8,1.2)+r.random())%1;y=lerp(y0,y1,r.random());x=1300-1800*q;col(c,"#ffffff",a*r.uniform(.4,1));c.new_path();c.move_to(x,y);c.curve_to(x+90,y-26,x+180,y+26,x+290,y-6)
        if i%3==0:c.curve_to(x+350,y-34,x+330,y-84,x+290,y-60)
        c.stroke()
def stars(c,t,y1,n=60,seed=3):
    r=random.Random(seed)
    for i in range(n):X,Y,z=r.random()*W,r.random()*y1,r.uniform(5,13);col(c,"#fff6d0",.5+.5*sin(t*3+i));poly(c,[(X+(z if j%2==0 else z*.35)*sin(j*pi/4),Y-(z if j%2==0 else z*.35)*cos(j*pi/4)) for j in range(8)]);c.fill()
def boat(c,x,y,s,rot=0):
    """front of a wooden boat, origin = rim centre; painted eyes are avoided, only stripes"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.new_path();c.move_to(-430,-20);c.curve_to(-250,40,250,40,430,-20);c.curve_to(390,200,220,420,0,470);c.curve_to(-220,420,-390,200,-430,-20);c.close_path();both(c,"#e8742c",26)
    c.save();c.new_path();c.move_to(-430,-20);c.curve_to(-250,40,250,40,430,-20);c.curve_to(390,200,220,420,0,470);c.curve_to(-220,420,-390,200,-430,-20);c.close_path();c.clip();c.set_line_width(56);col(c,"#ffffff");c.move_to(-440,90);c.curve_to(-250,160,250,160,440,90);c.stroke();c.set_line_width(40);col(c,"#1f8f9c");c.move_to(-440,170);c.curve_to(-250,250,250,250,440,170);c.stroke();c.restore()
    c.new_path();c.move_to(0,20);c.line_to(0,460);c.set_line_width(26);col(c,INK);c.stroke();c.restore();c.new_path()
def rope(c,p,q,sag=0,a=1):c.set_line_width(7);col(c,"#ffffff",a);c.new_path();c.move_to(*p);m=((p[0]+q[0])/2,(p[1]+q[1])/2+sag);c.curve_to(*m,*m,*q);c.stroke()
def s1(c,t):
    """foggy beach: a little girl in a raincoat struggles with a kite; a crab wonders"""
    p=u(t,1);zoom(c,1+.06*ease(p),620,1000);nightsea(c,t,900,1190)
    sh=5*sin(t*33);glow(c,760,1000,620,"#ffd36b",.55)
    bitiya(c,800,850,.84,t,tilt=.05*sin(t*3),look=(-.5,-.4),brow=.5,mood=.2,hands=((-225,10),(-90,250)))
    patang(c,470+sh,800,.98,t,rot=-.16+.05*sin(t*12),look=(.2,-.2),brow=-.9,mood=-.8,tail=.62,tailrot=-.25,talk=0)
    circ(c,800-225*.84,850+10*.84,34);both(c,"#b87647",15)
    fogband(c,1260,60,"#e6fff6",.5,t,60,9);windl(c,t,.55,n=6,y0=600)
    crab(c,305,1285,.98,t,talk=max(lip(t,"C"),.7 if t<.12 else 0),look=(.6,-.7) if not .9<t<1.3 else (0,.1),claws=(.1,.75),brow=-.3,mood=-.2)
    c.identity_matrix();text(c,"धुंध में",540,255,190,1060,fg="#ffe14d",st="#0b2c48",stroke=24);text(c,"पतंग क्यों?",540,460,170,1060,fg="#ffffff",st="#0b2c48",stroke=24)
def s2(c,t):
    """close: the trembling kite, held by two small hands"""
    p=u(t,2);grad(c,0,0,0,H,[(0,"#12566b"),(1,"#7fd0c0")]);c.paint();fogband(c,700,500,"#e6fff6",.5,t,90,3);windl(c,t,.9,n=12)
    zoom(c,1+.08*ease(p),540,850);x=540+9*sin(t*41);patang(c,x,830,2.15,t,rot=.07*sin(t*17),talk=lip(t,"K"),look=(.7*sin(t*5),-.15),brow=-1,mood=-1,tail=0)
    for m in(-1,1):
        line_(c,[(540+m*620,1500),(540+m*560,1250),(540+m*500,1120),(x+m*395,880)],RAIN,120,13)
        c.save();c.translate(x+m*385,850);c.scale(m,1);rr(c,-60,-70,150,150,60);both(c,"#b87647",22)
        for i in range(3):rr(c,-104,-62+i*44,100,44,22);both(c,"#b87647",13)
        c.restore();c.new_path()
def s3(c,t):
    """the girl ties the lantern to the tail and looks out to sea"""
    p=u(t,3);e=t-ST[3];nightsea(c,t,760,1420);zoom(c,1+.06*ease(p),540,900);glow(c,760,1130,620,"#ffd36b",.7)
    far=e>1.15
    bitiya(c,400,900,1.62,t,tilt=-.05 if not far else .07,talk=lip(t,"G"),look=(.8,.55) if not far else (.95,-.35),brow=.25 if not far else -.5,mood=.7,hands=(None,(262,150)))
    c.save();c.translate(880,585);patang(c,0,0,.72,t,rot=.12+.04*sin(t*8),look=(-.8,.5),brow=-.7,mood=-.3,tail=.9,tailrot=.10);c.restore()
    circ(c,400+262*1.62,900+150*1.62,62);both(c,"#b87647",20)
    fogband(c,1500,70,"#e6fff6",.45,t,60,9)
def s4(c,t):
    """she runs; the headwind throws the kite low over the waves, then it catches the wind"""
    p=u(t,4);e=t-ST[4];D=EN[4]-ST[4];nightsea(c,t,820,1330);k=ease((e-D*.58)/(D*.42))
    x=lerp(700,560,k)+14*sin(t*7);y=lerp(740,420,k)+40*sin(t*9)*(1-k);r=lerp(.75+.35*sin(t*8),-.1,k)
    gx,gy=250,1120;rope(c,(gx+120,gy+10),(x,y+10),90*(1-k));bitiya(c,gx,gy-12*abs(sin(t*10)),.62,t,tilt=-.08,look=(.8,-.8),brow=.5,mood=.5,hands=((60,120),(200,0)))
    patang(c,x,y,1.22,t,rot=r,talk=lip(t,"K"),look=(.8,.1) if k<.5 else (0,-.6),brow=-1 if k<.6 else -.4,mood=-1 if k<.6 else .7,tail=.8,tailrot=-.6+.3*k,wave=1.6);windl(c,t,1,n=16)
def s5(c,t):
    """the crab's eyes stretch on their stalks as the kite climbs out of the fog into the stars"""
    p=u(t,5);e=t-ST[5];k=ease(e/1.3);grad(c,0,0,0,H,[(0,"#14104a"),(.42,"#3a3f9a"),(.56,"#7fd0c0"),(1,"#2b8a92")]);c.paint();stars(c,t,760)
    ky=lerp(900,395,k);kx=lerp(700,620,k)+16*sin(t*2);rope(c,(1120,1500),(kx,ky),60,.8);glow(c,kx,ky+150,520,"#ffd36b",.55)
    fogband(c,1010,120,"#e9fff7",1,t,40,4);fogband(c,1130,120,"#c9f3e6",1,t,60,8)
    patang(c,kx,ky,lerp(1.0,.86,k),t,rot=-.1+.06*sin(t*3),look=(-.3,.8),brow=-.5,mood=1,tail=.85,wave=1.1)
    a=430*ease((e-.15)/.7);crab(c,345,1310,1.05,t,talk=lip(t,"C"),st=(a*(1+.05*sin(t*7)),a*(.84+.05*sin(t*7+1))),look=(.7,-.8),claws=(.5,.6),mood=.8)
def s6(c,t):
    """far out: papa alone in the boat; a light hangs above the fog"""
    p=u(t,6);e=t-ST[6];grad(c,0,0,0,H,[(0,"#14104a"),(.35,"#2f5c93"),(.6,"#8fd8c8")]);c.paint();stars(c,t,420,40);b=12*sin(t*2.2)
    kx,ky=800,400;q=ease(e/.5);glow(c,kx,ky+110,lerp(200,560,q),"#ffd36b",.9);patang(c,kx+40,ky-50,.50,t,rot=-.08+.05*sin(t*3),look=(-.5,.6),brow=-.4,mood=1,tail=.9)
    fogband(c,760,120,"#e9fff7",.9,t,-40,4);waves(c,t,930,"#4fb0a8","#14576c",rows=5,gap=70)
    poly(c,[(kx-30,1000),(kx+30,1000),(560,1350),(400,1350)]);col(c,"#ffe08a",.25*q);c.fill();zoom(c,1+.06*ease(p),400,900)
    h=ease((e-.35)/.25);c.save();c.rectangle(-100,0,1300,1330);c.clip();papa(c,420,860+b,1.06,t,tilt=.08*h,talk=lip(t,"F"),look=(lerp(-.6,.95,h),lerp(.5,-.8,h)),brow=lerp(-.9,-.5,h),mood=lerp(-.7,1,h),hands=(None,(lerp(190,395,h),lerp(330,-20,h))));c.restore();c.new_path()
    c.save();c.translate(0,0);line_(c,[(60,820+b),(120,1000+b),(200,1200+b),(260,1420+b)],"#a8623e",26,9);boat(c,440,1250+b,1.12,.02*sin(t*2.2));c.restore()
    fogband(c,1560,70,"#e9fff7",.6,t,-60,9)
def dawnsky(c,t,sea=930):
    def f(q):
        grad(q,0,0,0,1100,[(0,"#ff8f5a"),(.5,"#ffc15e"),(1,"#fff0b8")]);q.paint();glow(q,540,900,760,"#fff8d8",1);circ(q,540,880,170);col(q,"#fffbe6");q.fill()
    paint(c,surf("dw",f))
    for i in range(4):x=(i*330+t*14)%1400-150;cloud(c,x,250+i*120,1.0,"#fff3dc",.7)
    waves(c,t,sea,"#ffb36b","#1f9c9c","#fff8dc",rows=5,gap=60)
def s7(c,t):
    """sunrise: she jumps into his arms"""
    p=u(t,7);e=t-ST[7];dawnsky(c,t);boat(c,860,1010,.5,-.06);col(c,"#f0c98c");c.new_path();c.move_to(-20,1250);c.curve_to(400,1190,700,1270,1120,1210);c.line_to(1120,H);c.line_to(-20,H);c.fill();zoom(c,1+.08*ease(p),540,900)
    k=ease(e/.3);sw=.03*sin(t*3);papa(c,380,760,1.28,t,tilt=.14+sw,happy=True,brow=-.5,mood=1,tear=1)
    bitiya(c,lerp(1000,720,k),880-60*sin(pi*k),1.14,t,tilt=-.16+sw,talk=lip(t,"G"),happy=True,brow=-.5,mood=1,hood=0,wind=0,hands=((-190,60),None))
    line_(c,[(170,950),(110,1280),(520,1330),(860,1150)],"#8fbfe8",112,13);circ(c,880,1136,60);both(c,"#9a5c36",20)
    for i in range(3):rr(c,896,1094+i*34,72,34,17);both(c,"#9a5c36",12)
def s8(c,t):
    """the kite, no longer afraid, fills the morning sky"""
    p=u(t,8);e=t-ST[8];grad(c,0,0,0,H,[(0,"#1aa7c9"),(.6,"#a6ecd9"),(1,"#ffe08a")]);c.paint();rays(c,540,820,t,.35)
    for i in range(5):x=(i*300-t*120)%1500-200;cloud(c,x,[300,1180,560,1380,210][i],1.35,"#ffffff",.9)
    for i in range(4):
        X,Y=180+i*230+30*t%60,250+60*sin(i*2.1);w=18*sin(t*12+i);c.set_line_width(9);c.set_line_cap(1);col(c,INK);c.new_path();c.move_to(X-34,Y-w);c.curve_to(X-14,Y-14,X-6,Y-6,X,Y);c.curve_to(X+6,Y-6,X+14,Y-14,X+34,Y-w);c.stroke()
    zoom(c,1+.07*ease(p),540,800);rope(c,(-40,1900),(540,800),30)
    patang(c,540,760+14*sin(t*2.6),1.72,t,rot=-.08+.05*sin(t*2.6),talk=lip(t,"K"),look=(0,0),brow=.35,mood=1,tail=.55,tailrot=.35,lamp=False);windl(c,t,.9,n=9,y0=300,y1=1350)
def s9(c,t):
    """the crab has grabbed the tail and flies too"""
    p=u(t,9);e=t-ST[9];grad(c,0,0,0,H,[(0,"#1aa7c9"),(.7,"#a6ecd9"),(1,"#ffe9a8")]);c.paint();y=lerp(120,-20,ease(e/.6))
    for i in range(4):cloud(c,(i*330-t*90)%1500-200,300+i*190,1.2,"#ffffff",.85)
    waves(c,t,1390,"#3fb8b2","#1f7f95",rows=4,gap=60);c.new_path();c.move_to(-20,1720);c.curve_to(300,1640,700,1700,1120,1660);c.line_to(1120,H);c.line_to(-20,H);c.close_path();col(c,"#f0c98c");c.fill()
    sw=.16*sin(t*3.2);c.save();c.translate(540,300+y);c.rotate(sw);rope(c,(0,0),(-700,1700),80);[line_(c,[(0,500),(m*90,540),(m*170,560),(m*250,610)],'#ffffff',9,6) for m in(-1,1)];patang(c,0,70,1.0,t,look=(0,.95),brow=-.9,mood=-.1,tail=.55,lamp=False,wave=.3)
    for i in range(3):q=(t*1.5+i/3)%1;c.set_line_width(9);col(c,"#ffffff",1-q)
    crab(c,0,870,1.25,t,talk=lip(t,"C"),claws=(1.0,1.0),look=(0,-.1) if e<1.3 else (0,.9),brow=-.5,mood=1,hang=1);c.restore()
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
