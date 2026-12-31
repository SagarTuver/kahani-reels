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
# ---- story 13: मोज़ा चोर कौन? (red sock who lost his twin, offended washing machine, cold street puppy; the girl Muniya without lines)
INK="#22161c"
MUNI=dict(BOY,shirt="#ffc531",sh2="#dd9f12",pants="#7a3fa0",stripe="#ff5f8f",hair="#2a1a1f",braid=True,skin="#cf9468",sk2="#b97d53",shoe="#a8325e")
RED=("#e8343f","#ffffff","#a81c2c");YEL=("#ffc21f","#7a3fd0","#d98a00");BLU=("#2f8fff","#ffe14a","#1d5fc0")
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
def sockpath(c):
    c.new_path();c.move_to(-118,-560);c.line_to(-118,-150);c.curve_to(-118,-30,-50,0,40,0);c.line_to(230,0);c.curve_to(345,0,345,-185,225,-190);c.curve_to(150,-192,118,-215,118,-270);c.line_to(118,-560);c.close_path()
def sock(c,x,y,s,t,K=RED,hands=None,rot=0,squash=0,flip=1,face_=True,fs=1.1,**f):
    """standing sock, origin = sole, about 620 high; toe points right (flip=-1: left)"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*(1+squash*.5),s*(1-squash))
    c.save();c.scale(flip,1);c.set_line_join(1)
    sockpath(c);c.set_line_width(24);col(c,INK);c.stroke();sockpath(c);c.save();c.clip();col(c,K[0]);c.paint()
    col(c,K[1])
    for yy in(-268,-214):c.rectangle(-150,yy,300,28);c.fill()
    circ(c,305,-90,112);c.fill();circ(c,-112,-18,92);c.fill()
    c.set_line_width(6);col(c,K[2],.35)
    for i in range(6):c.move_to(-90+i*36,-560);c.line_to(-90+i*36,-285)
    c.stroke();col(c,K[2],.35);c.rectangle(84,-600,60,340);c.fill();c.restore();c.new_path()
    c.restore()
    if hands:
        for (sx,sy),(hx,hy) in zip(((-112,-290),(112,-290)),hands):noodle(c,sx,sy,(sx+hx)/2+(35 if sx>0 else -35),(sy+hy)/2+40,hx,hy,K[0],22)
    col(c,INK);rr(c,-148,-648,296,122,36);c.fill();col(c,K[1]);rr(c,-137,-637,274,100,28);c.fill()
    c.set_line_width(7);col(c,K[0],.55)
    for i in range(8):c.move_to(-105+i*30,-626);c.line_to(-105+i*30,-548)
    c.stroke()
    if face_:
        for m in(-1,1):ell(c,m*84,-345,20,13);col(c,"#ff9aa8",.65);c.fill()
        face(c,0,-425,fs,gap=46,**f)
    c.restore()
def peg(c,x,y,s=1,k="#ff8a1f"):
    c.save();c.translate(x,y);c.scale(s,s);col(c,INK);rr(c,-24,-56,48,120,14);c.fill();col(c,k);rr(c,-15,-47,30,102,9);c.fill();col(c,INK);c.rectangle(-15,-4,30,8);c.fill();c.restore()
def machine(c,x,y,s,t,rot=0,hands=None,spin=1,**f):
    """front loading washing machine whose round door is the face; origin = bottom, 660 wide, 860 high"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    for m in(-1,1):col(c,INK);rr(c,m*230-50,-30,100,44,12);c.fill()
    if hands:
        for (sx,sy),(hx,hy) in zip(((-320,-380),(320,-380)),hands):noodle(c,sx,sy,(sx+hx)/2+(40 if sx>0 else -40),(sy+hy)/2+50,hx,hy,"#8fa3c8",28)
    col(c,INK);rr(c,-342,-872,684,858,58);c.fill();grad(c,-330,0,330,0,[(0,"#ffffff"),(.65,"#eef3ff"),(1,"#b9c6e6")]);rr(c,-330,-860,660,834,48);c.fill()
    c.save();rr(c,-330,-860,660,834,48);c.clip();col(c,"#ff7a6b");c.rectangle(-330,-860,660,150);c.fill();col(c,INK);c.rectangle(-330,-714,660,10);c.fill();c.restore();c.new_path()
    col(c,INK);rr(c,-290,-826,210,84,18);c.fill();col(c,"#ffffff");rr(c,-280,-816,190,64,12);c.fill()
    for i,k in enumerate(("#ffd23f","#3fd08a")):col(c,INK);circ(c,20+i*90,-784,34);c.fill();col(c,k);circ(c,20+i*90,-784,25);c.fill()
    col(c,INK);circ(c,240,-784,54);c.fill();col(c,"#ffffff");circ(c,240,-784,44);c.fill();c.set_line_width(12);col(c,INK);a=t*3*spin;c.move_to(240,-784);c.line_to(240+36*cos(a),-784+36*sin(a));c.stroke()
    # door
    col(c,INK);circ(c,0,-372,298);c.fill();col(c,"#c5d0e6");circ(c,0,-372,286);c.fill();col(c,INK);circ(c,0,-372,246);c.fill()
    c.save();circ(c,0,-372,236);c.clip();grad(c,0,-610,0,-130,[(0,"#c9f3ff"),(1,"#4fb7f0")]);c.paint()
    r=random.Random(3)
    for i in range(22):
        q=r.uniform(0,2*pi)+t*2.2*spin;d=r.uniform(170,232);col(c,"#ffffff",.75);circ(c,d*cos(q),-372+d*sin(q),r.uniform(12,34));c.fill()
    c.restore();c.new_path()
    face(c,0,-400,2.0,gap=52,**f)
    col(c,"#ffffff",.55);c.save();c.translate(-150,-520);c.rotate(-.75);ell(c,0,0,60,18);c.fill();c.restore()
    c.restore()
FUR="#d98f4e";FUR2="#b87036";CREAM="#fff0d8"
def minisock(c,x,y,K,t=0,fc=False,s=1,**f):
    """little sock pulled over a paw, origin = sole"""
    c.save();c.translate(x,y);c.scale(s,s)
    def p():
        c.new_path();c.move_to(-37,-128);c.line_to(-37,-34);c.curve_to(-37,-6,-18,0,0,0);c.line_to(-30,0);c.curve_to(-78,0,-78,-60,-34,-62);c.line_to(-37,-62)
        c.line_to(-37,-128);c.line_to(37,-128);c.line_to(37,-30);c.curve_to(37,-8,28,0,10,0);c.line_to(-30,0);c.close_path()
    p();c.set_line_join(1);c.set_line_width(16);col(c,INK);c.stroke();p();col(c,K[0]);c.fill();col(c,K[1]);c.rectangle(-37,-56,74,13);c.fill()
    col(c,INK);rr(c,-49,-154,98,42,13);c.fill();col(c,K[1]);rr(c,-42,-147,84,28,9);c.fill()
    if fc:face(c,0,-90,.36,gap=46,**f)
    c.restore()
def pup(c,x,y,s,t,socks=(None,)*4,cold=0,lift=None,step=0,tail=1,fc=False,flip=1,**f):
    """street puppy looking left, origin = ground; socks: colours for the legs from left to right"""
    c.save();c.translate(x+cold*5*sin(t*60),y);c.scale(s*flip,s);c.set_line_cap(1);c.set_line_join(1)
    a=.35*sin(t*14)*tail
    for o,k in((22,INK),(0,FUR)):
        c.set_line_width(40+o);col(c,k);c.move_to(235,-330);c.curve_to(300,-360,330+60*a,-430,300+150*a,-500);c.stroke()
    LX=(-165,-75,125,215)
    def leg(i):
        up=abs(sin(t*10+(0 if i in(0,2) else pi/2)))*34*step
        if lift is not None and i==lift:up+=46
        X=LX[i]
        for o,k in((22,INK),(0,FUR if i in(0,2) else FUR2)):c.set_line_width(58+o);col(c,k);c.move_to(X,-210);c.line_to(X,-32-up);c.stroke()
        if socks[i]:minisock(c,X,-up,socks[i],t,fc=fc and i==0,mood=1,talk=0)
        else:
            col(c,INK);ell(c,X-10,-24-up,54,34);c.fill();col(c,CREAM);ell(c,X-10,-26-up,43,23);c.fill();c.set_line_width(5);col(c,INK)
            for d in(-22,2):c.move_to(X-10+d,-14-up);c.line_to(X-10+d,-28-up)
            c.stroke()
    leg(1);leg(3)
    col(c,INK);ell(c,30,-275,262,142);c.fill();col(c,FUR);ell(c,30,-277,250,130);c.fill();col(c,CREAM);ell(c,20,-215,165,58);c.fill();col(c,FUR2);ell(c,130,-345,90,48);c.fill()
    leg(0);leg(2)
    c.translate(-140,-470);c.rotate(.04*sin(t*3))
    for m in(-1,1):
        c.save();c.translate(m*165,-95);c.rotate(-m*(.42+.06*sin(t*7)));col(c,INK);ell(c,0,78,68,134);c.fill();col(c,FUR2);ell(c,0,78,56,122);c.fill();c.restore()
    col(c,INK);ell(c,0,0,212,186);c.fill();col(c,FUR);ell(c,0,0,200,174);c.fill();col(c,CREAM);poly(c,[(-22,-172),(22,-172),(34,-20),(-34,-20)]);c.fill();ell(c,0,74,112,78);c.fill();col(c,FUR2);ell(c,86,-34,62,70);c.fill()
    for m in(-1,1):ell(c,m*142,62,28,17);col(c,"#ff7f86",.5);c.fill()
    face(c,0,-28,1.35,gap=62,**f)
    col(c,INK);ell(c,0,32,33,23);c.fill();col(c,"#ffffff",.7);ell(c,-9,25,9,5);c.fill()
    c.restore()
def wash():
    """sunny laundry corner: yellow tiles, shelf with soap powder, clothes line"""
    if "wash" in BG:return BG["wash"]
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);grad(c,0,0,0,1300,[(0,"#ffd95a"),(1,"#ffb347")]);c.paint()
    for i in range(7):
        for j in range(9):col(c,"#ffffff",.16+.10*((i+j)%2));rr(c,i*160-16,j*150+4,150,140,12);c.fill()
    col(c,INK);c.rectangle(0,1246,W,H);c.fill();grad(c,0,1258,0,H,[(0,"#1fa89a"),(1,"#0a4f5a")]);c.rectangle(0,1258,W,H);c.fill()
    for i in range(-2,9):col(c,"#ffffff",.13);poly(c,[(i*170,1258),(i*170+80,1258),(i*170-60,H),(i*170-180,H)]);c.fill()
    BG["wash"]=s;return s
def rope(c,y=560,pegs=()):
    c.set_line_width(18);col(c,INK);c.move_to(-40,y-20);c.curve_to(300,y+26,780,y+26,1120,y-20);c.stroke();c.set_line_width(8);col(c,"#ffffff");c.move_to(-40,y-20);c.curve_to(300,y+26,780,y+26,1120,y-20);c.stroke()
    for x,k in pegs:peg(c,x,y+10,1,k)
def lane(night=0):
    """foggy winter lane with houses and a lamp post"""
    k="lane%d"%night
    if k in BG:return BG[k]
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s)
    grad(c,0,0,0,1250,[(0,"#121a52"),(1,"#4a5fb8")] if night else [(0,"#8fbfe8"),(.7,"#dfeefa"),(1,"#f6fbff")]);c.paint()
    r=random.Random(8)
    if night:
        for i in range(60):col(c,"#ffffff",r.uniform(.3,.9));circ(c,r.random()*W,r.random()*620,r.uniform(1.5,4));c.fill()
    for i,(x,w,h,kk) in enumerate(((-40,330,760,"#e58a7a"),(290,270,610,"#f1c27a"),(560,300,820,"#86b7c9"),(860,280,660,"#c79ad0"))):
        y=1240-h;col(c,INK);c.rectangle(x-8,y-8,w+8,h+8);c.fill();col(c,kk);c.rectangle(x,y,w-8,h);c.fill()
        if night:col(c,"#1b2468",.62);c.rectangle(x,y,w-8,h);c.fill()
        col(c,INK);c.rectangle(x-18,y-26,w+20,34);c.fill();col(c,"#ffffff" if not night else "#6a78c0");c.rectangle(x-10,y-19,w+4,20);c.fill()
        for a in range(2):
            for b in range(3):
                X,Y=x+40+a*(w/2-10),y+70+b*190
                if Y>1060:continue
                col(c,INK);rr(c,X-8,Y-8,86,116,10);c.fill();col(c,"#ffd76a" if (night and (a+b+i)%3==0) else ("#2a3a86" if night else "#bfe3f5"));c.rectangle(X,Y,70,100);c.fill();col(c,INK);c.rectangle(X+32,Y,6,100);c.fill()
    if not night:
        for i in range(9):glow(c,r.random()*W,r.uniform(700,1250),r.uniform(260,420),"#ffffff",.55)
    col(c,INK);c.rectangle(0,1238,W,H);c.fill();grad(c,0,1250,0,H,[(0,"#4653a8"),(1,"#151a4a")] if night else [(0,"#b9cfe0"),(1,"#5f7f9f")]);c.rectangle(0,1250,W,H);c.fill()
    for i in range(16):col(c,"#ffffff",.12 if night else .3);ell(c,r.random()*W,1290+r.random()*520,r.uniform(40,110),12);c.fill()
    BG[k]=s;return s
def fog(c,t,a=.4):
    for i in range(5):glow(c,((i*330+t*70)%1700)-300,1000+90*sin(i*2),380,"#ffffff",a)
def puff(c,x,y,t,s=1,d=1):
    for i in range(3):q=(t*.8+i/3)%1;col(c,"#ffffff",.85*(1-q));circ(c,x+d*150*q*s,y-60*q*s,(16+34*q)*s);c.fill()
def ghost(c,x,y,s,t):
    """dashed outline of the missing twin with a question mark"""
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(.05*sin(t*4))
    sockpath(c);col(c,"#ffffff",.45);c.fill_preserve();c.set_dash([46,30],-t*90);c.set_line_cap(1);c.set_line_width(20);col(c,INK);c.stroke();c.set_dash([]);c.restore()
    k=1+.12*abs(sin(t*6));text(c,"?",x+10,y-170*s,300,400,fg="#e8343f",stroke=18,scale=k)
def box(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);col(c,INK);poly(c,[(-330,-330),(330,-330),(290,14),(-290,14)]);c.fill();col(c,"#c9985c");poly(c,[(-314,-318),(314,-318),(278,2),(-278,2)]);c.fill();col(c,"#a87840");c.rectangle(-300,-318,600,40);c.fill();col(c,"#f4e3c0");c.rectangle(-60,-278,120,278);c.fill();c.restore()
def s1(c,t):
    p=u(t,1);c.save();zoom(c,1+.07*ease(p),540,1000);paint(c,wash());rays(c,540,950,t*3,.22)
    rope(c,575,((770,"#ff5f8f"),));ghost(c,745,1135,.86,t)
    k=abs(sin(t*9));shadow(c,335,1310,230)
    sock(c,310,1310-24*k,1.12,t,rot=.05*sin(t*9),hands=[(-215,-470+30*sin(t*16)),(235,-400+18*sin(t*16))],mood=-.8,brow=.35,look=(.9,-.1) if t<1.3 else (.1,.1),talk=max(lip(t,"S"),.6 if t<.2 else 0),fs=1.2)
    c.restore();text(c,"मोज़ा चोर कौन?",540,340,158,1040,fg="#ffd23f",stroke=22)
def s2(c,t):
    p=u(t,2);e=t-ST[2];c.save();zoom(c,1+.1*ease(p),600,850);paint(c,wash());lines(c,600,900,560,t,a=.3)
    j=7*sin(t*46);machine(c,610+j,1330,1.2,t,rot=.02*sin(t*9),hands=[(-390,-560-50*abs(sin(t*8))),(375,-560-50*abs(sin(t*8)))],mood=-.8,brow=.7,look=(-.8,.5) if e<1.2 else (0,-.2),talk=lip(t,"W"))
    r=random.Random(5)
    for i in range(12):
        q=(t*.55+i/12)%1;x=140+r.random()*820;R_=r.uniform(16,44);col(c,"#ffffff",.75*(1-q));circ(c,x+30*sin(t*3+i),1150-950*q,R_);c.fill_preserve();c.set_line_width(5);col(c,"#5fc0f0",1-q);c.stroke()
    k=ease(e/.2);sock(c,lerp(-100,165,k),1325,.74,t,rot=.12,hands=[(-160,-200),(250,-520+26*sin(t*13))],mood=-.6,brow=.8,look=(.8,-.5),talk=0);c.restore()
def lines(c,x,y,r0,t,k="#ffffff",a=.35,n=18):
    col(c,k,a);r=random.Random(int(t*12))
    for i in range(n):
        q=2*pi*i/n+r.uniform(-.06,.06);d=.035;R0=r0+r.uniform(0,90);poly(c,[(x+R0*cos(q),y+R0*sin(q)),(x+1500*cos(q-d),y+1500*sin(q-d)),(x+1500*cos(q+d),y+1500*sin(q+d))]);c.fill()
def s3(c,t):
    p=u(t,3);c.save();zoom(c,1+.06*ease(p),540,950);paint(c,wash());c.set_source_rgba(*rgb("#141a66",.72));c.paint()
    # open door with the night outside
    col(c,INK);c.rectangle(688,440,400,830);c.fill();c.save();c.rectangle(706,458,400,800);c.clip();paint(c,lane(1),x=250,y=20);col(c,"#fff3c0");circ(c,930,560,52);c.fill();c.restore();c.new_path()
    machine(c,215,1290,.72,t,spin=.2,mood=.1,brow=-.3,look=(.9,-.1),talk=lip(t,"W"))
    x=lerp(430,900,p);b=abs(sin(t*9));shadow(c,x,1370,120)
    w=dict(legs=(22*sin(t*9),22*sin(t*9)-20*b,-22*sin(t*9),-22*sin(t*9)-20*b),bob=-6*b,lean=10)
    hn,hf=person(c,x,1370,2.1,1,MUNI,arms=(62,100,50,95),look=(.7,.3),smile=.9,brow=-.2,**w)
    c.save();c.translate(*hn);c.rotate(.25*sin(t*7));sock(c,0,205,.38,t,mood=.8,look=(.6,-.6),fs=1.25);c.restore()
    c.restore();badge(c,"कल रात",t-ST[3]+.1,y=300)
def s4(c,t):
    p=u(t,4);e=t-ST[4];c.save();zoom(c,1.02+.12*ease(p),500,980);paint(c,lane(0));fog(c,t)
    k=ease(e/.3);sh=6*sin(t*62);shadow(c,520,1330,280);x=lerp(330,520,k)
    sock(c,x+sh,1330-60*abs(sin(e*9))*(1-k),1.42,t,rot=.02*sin(t*30),hands=[(60,-215),(-60,-245)],mood=-.9,brow=-.8,look=(.8*sin(e*4),0),talk=lip(t,"S"),fs=1.2)
    puff(c,x+130,800,t,1.3)
    r=random.Random(2);c.set_line_width(7);c.set_line_cap(1)
    for i in range(10):q=(t*1.6+r.random())%1;y=300+r.random()*950;X=1300-1600*q;col(c,"#ffffff",.8);c.move_to(X,y);c.line_to(X+130,y-8);c.stroke()
    c.restore()
def s5(c,t):
    p=u(t,5);e=t-ST[5];pan=ease((e-.25)/.35);c.save();zoom(c,1.0+.08*ease(p),600,1050);paint(c,lane(0),z=1.08);fog(c,t,.3);lines(c,480,1190,330,t,a=.35*pan)
    box(c,770,1235,.98)
    pup(c,700,1275,1.12,t,socks=(RED,None,None,None),cold=1,tail=.3,mood=-.3,brow=-.9,look=(-.8,.2),blink=blink(t))
    sock(c,130,1325,.86,t,rot=.1+.05*sin(t*9),hands=[(-150,-180),(290,-300+26*sin(t*14))],mood=-.2,brow=-.5,look=(.9,.3),talk=lip(t,"S"))
    if e>.3:
        k=ease((e-.3)/.2);col(c,"#e8343f");c.set_line_width(16);c.new_sub_path();c.arc(510,1205,lerp(260,118,k),0,2*pi);c.stroke()
    c.restore()
def s6(c,t):
    p=u(t,6);e=t-ST[6];c.save();zoom(c,1.0+.09*ease(p),520,1050);paint(c,lane(1));glow(c,520,760,760,"#ffd98a",.6)
    on=e>1.0;box(c,870,1275,.8)
    pup(c,825,1330,1.02,t,socks=(RED if on else None,None,None,None),cold=0 if on else 1,lift=0 if not on else None,tail=1 if on else .2,mood=1 if on else -.5,brow=-.8,look=(-.7,.1),talk=lip(t,"P"))
    k=ease(e/.9)
    hn,hf=person(c,175,1350,2.5,1,MUNI,hip=78,legs=(96,-20,30,-88),arms=(lerp(40,62,k),lerp(70,80,k),44,66),lean=14,look=(.8,.3),smile=1,brow=-.3,eye=0 if e>1.5 else 1)
    if not on:sock(c,hn[0]+38,hn[1]+130-15*sin(e*6),.27,t,fs=1.3,mood=1,look=(.5,.5))
    for i in range(5):
        q=(e*.5+i/5)%1
        if on:heart(c,300+i*120+20*sin(t*3+i),700-380*q,34*(1-.3*q),k="#ff6f91",o=6)
    c.restore()
def paws(c,t,socks,cold=1,face0=1,y=1290,s=2.5):
    """huge close-up of the four paws under the belly"""
    c.set_line_cap(1)
    for i in range(4):
        x=165+i*250;sh=cold*7*sin(t*58+i) if not socks[i] else 0
        for o,k in((26,INK),(0,FUR if i%2==0 else FUR2)):c.set_line_width(138+o);col(c,k);c.move_to(x,560);c.line_to(x+sh,y-75);c.stroke()
        if socks[i]:minisock(c,x,y+8,socks[i],t,s=2.15,fc=True,mood=1,brow=-.3,look=(.7,.7),blink=blink(t))
        else:
            col(c,INK);ell(c,x-14+sh,y-48,112,72);c.fill();col(c,CREAM);ell(c,x-14+sh,y-50,98,58);c.fill();c.set_line_width(9);col(c,INK)
            for d in(-44,10):c.move_to(x-14+d+sh,y-20);c.line_to(x-14+d+sh,y-52)
            c.stroke()
            c.set_line_width(9);col(c,"#ffffff")
            for m in(-1,1):c.new_sub_path();c.arc(x-14,y-60,136,-.35 if m>0 else pi-.35,.35 if m>0 else pi+.35);c.stroke()
    col(c,INK);ell(c,540,470,760,215);c.fill();col(c,FUR);ell(c,540,460,750,205);c.fill();col(c,CREAM);ell(c,540,560,480,92);c.fill()
def s7(c,t):
    p=u(t,7);e=t-ST[7];c.save();zoom(c,1+.06*ease(p),540,1000);paint(c,lane(0),z=1.25);fog(c,t,.3)
    c.translate(0,-370);paws(c,t,(RED,None,None,None));c.restore()
    k=ease(e/.25);shadow(c,640,1345,170);sock(c,lerp(1300,640,k),1345,.62,t,rot=-.08,flip=-1,hands=[(-210,-590+20*sin(t*12)),(170,-200)],mood=-.8,brow=-1,look=(-.5,-1),talk=lip(t,"S"))
def s8(c,t):
    p=u(t,8);e=t-ST[8];L=EN[8]-ST[8];c.save();paint(c,lane(0),z=1.1);lines(c,540,900,430,t,a=.4)
    q=clamp((e-.25)/(L-.55));land=q>=1
    pup(c,640,1315,1.22,t,socks=(RED,RED if land else None,None,None),lift=1 if not land else None,cold=0,tail=1,mood=1 if land else .3,brow=-.7,look=(-.6,-.5) if not land else (0,.2),talk=.6 if land else .15)
    if not land:
        x=lerp(140,560,q);y=lerp(1330,1170,q)-520*sin(pi*q);sock(c,x,y,lerp(.95,.42,q),t,rot=lerp(-.15,6.28,ease(q)),hands=[(-220,-520),(240,-520)],mood=1,brow=.3,look=(.7,.2),talk=lip(t,"S"))
    else:
        for i in range(10):a=i*pi/5;r=80+500*(e-L+.3);c.set_line_width(14);c.set_line_cap(1);col(c,"#ffd23f",clamp(1-(e-L+.3)*2));c.move_to(550+r*cos(a),1240+r*sin(a));c.line_to(550+(r+50)*cos(a),1240+(r+50)*sin(a));c.stroke()
    c.restore()
def s9(c,t):
    p=u(t,9);e=t-ST[9];c.save();zoom(c,1.02+.12*ease(p),500,900);grad(c,0,0,0,H,[(0,"#ff7fb0"),(1,"#8a2a8f")]);c.paint();rays(c,520,900,t*6,.3)
    shadow(c,560,1310,360);pup(c,625,1310-26*abs(sin(t*9)),1.36,t,socks=(RED,RED,None,None),step=.6,tail=1.4,fc=False,mood=1,brow=.12 if e>.7 else -.3,look=(.8*sin(e*4),-.1),talk=lip(t,"P"));c.restore()
def s10(c,t):
    p=u(t,10);v=lip(t,"S");c.save();zoom(c,1.06-.06*ease(p),540,900);paint(c,wash());rays(c,540,950,t*3,.22);rope(c,400)
    for i,(x,K) in enumerate(((290,YEL),(770,BLU))):
        c.save();c.translate(x,410);c.rotate(.09*sin(t*7+i*1.4));sock(c,0,640*.92,.92,t+i*.3,K=K,hands=[(-205,-470-26*sin(t*15+i)),(205,-470+26*sin(t*15+i))],mood=-.9,brow=-.6,look=(0,-.2),talk=v*(.8+.2*sin(i+t*19)),fs=1.2);peg(c,-70,0,1,"#ff8a1f");peg(c,70,0,1,"#2fb56b");c.restore()
    # the puppy tiptoes past with four socks
    x=lerp(1180,250,ease(p*.95+.05));shadow(c,x,1335,230)
    pup(c,x,1335,.68,t,socks=(RED,RED,YEL,BLU),step=1,tail=1.4,mood=1,brow=.2,look=(-.4,-.9));c.restore()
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
