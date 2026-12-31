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
# ---- story 14: SERIES A "ठंडी रात का इनाम", part 1/3. Look: Rajasthani string puppets (kathputli) on a little stage. Keep puppet(), KING/RAMU/BITI/MANTRI, night(), court(), stage() for parts 2 and 3.
OUT="#3a1020"
KING=dict(skin="#c98352",sk2="#a9653c",robe="#c2183c",robe2="#8e0f30",trim="#ffc83a",turban="#ff9d1e",tur2="#d9700b",jewel=True,mus="king",sash="#0f8f86",hair="#24121a")
RAMU=dict(skin="#b97549",sk2="#985a35",robe="#5b86a6",robe2="#426a88",trim="#d8cfb4",turban="#e9e0c6",tur2="#b9ad8a",mus="small",shawl="#8a6a4d",hair="#24121a")
BITI=dict(skin="#cf8d5d",sk2="#b0714a",robe="#f0628c",robe2="#c93f6c",trim="#ffe08a",braid=True,hair="#24121a")
MANTRI=dict(skin="#c08050",sk2="#9e6238",robe="#1d8a5f",robe2="#126345",trim="#ffe08a",turban="#f4f0e2",tur2="#c9c0a2",mus="white",beard=True,hair="#f2efe8")
def u(t,sc):return (t-ST[sc])/(EN[sc]-ST[sc])
def blink(t,o=0):return (t+o)%2.7<.12
def ell(c,x,y,rx,ry):
    c.save();c.translate(x,y);c.scale(rx,ry);circ(c,0,0,1);c.restore()
def fo(c,k,o=OUT,w=7):
    col(c,k);c.fill_preserve();c.set_line_width(w);c.set_line_join(1);col(c,o);c.stroke()
def almond(c,w,h):c.new_path();c.move_to(-w,3);c.curve_to(-w*.45,-h*1.35,w*.45,-h*1.35,w,-3);c.curve_to(w*.45,h*1.15,-w*.45,h*1.15,-w,3);c.close_path()
def pface(c,K,brow=0,mood=0,look=(0,0),talk=0,shut=False,wide=0,frost=0,glint=0,chatter=0):
    for m in(-1,1):
        c.save();c.translate(m*53,-8)
        if shut:c.set_line_width(8);c.set_line_cap(1);col(c,OUT);c.move_to(-34,0);c.curve_to(-14,16,14,16,34,0);c.stroke()
        else:
            h=31+10*wide;almond(c,41,h);col(c,"#fffaf0");c.fill_preserve();c.save();c.clip()
            X,Y=look[0]*17,look[1]*13;col(c,"#2a0f14");circ(c,X,Y,19-3*wide);c.fill();col(c,"#ffffff");circ(c,X+7,Y-8,5.5);c.fill()
            if glint:glow(c,X,Y,24,"#ffb02e",glint);col(c,"#ffdf7a",glint);circ(c,X-3,Y+2,6);c.fill()
            c.restore();almond(c,41,h);c.set_line_width(7);col(c,"#2a0f14");c.stroke()
        c.set_line_width(13);c.set_line_cap(1);col(c,"#f7f5ee" if K.get("beard") else lerpc(K["hair"],"#eaf6ff",frost*.9));c.move_to(-m*30,-46-8*wide+brow*15);c.curve_to(0,-62-8*wide,m*20,-60-8*wide,m*40,-44-8*wide-brow*10);c.stroke();c.restore()
    for m in(-1,1):ell(c,m*88,40,22,15);col(c,"#ff5a5f" if frost<.3 else "#7fb4e8",.35);c.fill()
    c.set_line_width(7);col(c,K["sk2"]);c.move_to(-3,4);c.curve_to(-20,34,-18,44,6,42);c.stroke()
    my=82
    if talk>.06:
        ell(c,0,my,30-6*talk,8+24*talk);col(c,"#5b1020");c.fill_preserve();c.save();c.clip();col(c,"#fff6ea");c.rectangle(-40,my-34-18*talk,80,28);c.fill();col(c,"#e8606c");ell(c,0,my+8+20*talk,20,12);c.fill();c.restore();c.new_path()
    elif chatter:
        rr(c,-30,my-12,60,22,10);col(c,"#fff6ea");c.fill_preserve();c.set_line_width(6);col(c,"#5b1020");c.stroke();c.set_line_width(4);c.move_to(-26,my-1);y=my-1
        for i in range(9):c.line_to(-26+i*6.5,y+(4 if i%2 else -4))
        c.stroke()
    else:c.set_line_width(9);col(c,"#5b1020");c.move_to(-28,my-mood*8);c.curve_to(-12,my+mood*20,12,my+mood*20,28,my-mood*8);c.stroke()
    mk=K.get("mus");k=lerpc("#24121a","#eaf6ff",frost*.85)
    if mk=="king":
        for m in(-1,1):c.new_path();c.move_to(0,52);c.curve_to(m*40,40,m*70,72,m*104,46);c.curve_to(m*122,30,m*112,12,m*98,20);c.curve_to(m*130,4,m*140,44,m*110,66);c.curve_to(m*74,90,m*30,72,0,66);c.close_path();col(c,k);c.fill()
    elif mk=="small":
        for m in(-1,1):c.new_path();c.move_to(0,50);c.curve_to(m*24,44,m*46,58,m*62,76);c.curve_to(m*40,74,m*20,72,0,64);c.close_path();col(c,k);c.fill()
def lerpc(a,b,x):
    A,B=rgb(a),rgb(b);return "#"+"".join("%02x"%int(255*lerp(A[i],B[i],clamp(x))) for i in range(3))
def puppet(c,x,y,s,t,K,hands=None,rot=0,head=0,flip=1,strings=.35,frost=0,shiver=0,nohead=False,**f):
    """string puppet, origin = hem of the robe, about 850 high; hands in own coordinates"""
    x+=shiver*5*sin(t*57);c.save();c.translate(x,y);c.rotate(rot);c.scale(s*flip,s);c.set_line_cap(1)
    if strings:
        c.set_line_width(4);col(c,"#fff3d0",strings)
        for X,Y in((0,-820),)+tuple(hands or ()):c.move_to(X,Y);c.line_to(X*.6,-2600)
        c.stroke()
    sw=10*sin(t*3)
    if K.get("braid"):
        for m in(-1,1):
            c.set_line_width(40);col(c,OUT);c.move_to(m*108,-560);c.curve_to(m*165,-480,m*150,-420,m*160+sw,-350);c.stroke();c.set_line_width(28);col(c,K["hair"]);c.move_to(m*108,-560);c.curve_to(m*165,-480,m*150,-420,m*160+sw,-350);c.stroke();circ(c,m*160+sw,-345,22);fo(c,"#ffd23f")
    def robe():
        c.new_path();c.move_to(-92,-440);c.curve_to(-130,-300,-190,-140,-236+sw,-14)
        for i in range(6):a=-236+sw+i*78.6;c.curve_to(a+20,16,a+58,16,a+78.6,-14 if i<5 else -14)
        c.curve_to(190,-140,130,-300,92,-440);c.curve_to(40,-462,-40,-462,-92,-440);c.close_path()
    robe();fo(c,K["robe"],w=9);c.save();robe();c.clip();col(c,K["robe2"])
    for i in range(-2,3):
        if i:poly(c,[(i*22,-400),(i*82-18+sw,30),(i*82+18+sw,30)]);c.fill()
    col(c,K["trim"]);c.rectangle(-300,-74,600,34);c.fill();col(c,K["robe2"])
    for i in range(15):circ(c,-280+i*40+sw,-57,8);c.fill()
    col(c,K["trim"]);c.rectangle(-13,-460,26,390);c.fill()
    if K.get("shawl"):
        col(c,OUT);poly(c,[(-150,-470),(30,-470),(200,-150),(80,-110)]);c.fill();col(c,K["shawl"]);poly(c,[(-150,-460),(14,-460),(184,-155),(88,-122)]);c.fill()
        col(c,"#c08a4a");c.save();c.translate(70,-250);c.rotate(.4);c.rectangle(-26,-26,52,52);fo(c,"#c9a04e",w=4);c.restore()
    if K.get("sash"):col(c,K["sash"]);c.rectangle(-200,-300,400,46);c.fill();col(c,K["trim"]);c.rectangle(-200,-262,400,9);c.fill()
    if frost:
        for i in range(14):r=random.Random(i);col(c,"#eaf6ff",frost*.8);circ(c,r.uniform(-110,110),r.uniform(-450,-380),r.uniform(6,18));c.fill()
    c.restore();c.new_path()
    if K.get("jewel"):
        for i in range(9):a=pi*(.12+.095*i);circ(c,98*cos(a),-450+88*sin(a),13);fo(c,"#fff4d6",w=4)
        circ(c,0,-352,22);fo(c,"#18b8a6",w=5)
    c.rectangle(-34,-490,68,56);col(c,K["sk2"]);c.fill()
    if not nohead:
        c.save();c.translate(0,-490);c.rotate(head);c.translate(0,-106)
        for m in(-1,1):circ(c,m*126,8,23);fo(c,K["sk2"]);circ(c,m*130,36,9);fo(c,"#ffd23f",w=3)
        if K.get("braid"):circ(c,0,-22,136);fo(c,K["hair"])
        c.new_path();c.move_to(-124,-30);c.curve_to(-128,70,-60,128,0,130);c.curve_to(60,128,128,70,124,-30);c.curve_to(110,-140,-110,-140,-124,-30);c.close_path();fo(c,K["skin"],w=8)
        if K.get("beard"):
            c.new_path();c.move_to(-122,0);c.curve_to(-128,120,-60,200,0,230);c.curve_to(60,200,128,120,122,0);c.curve_to(96,60,50,46,0,46);c.curve_to(-50,46,-96,60,-122,0);c.close_path();fo(c,"#f7f5ee",w=7)
        if K.get("braid"):
            c.new_path();c.move_to(-126,-20);c.curve_to(-120,-150,120,-150,126,-20);c.curve_to(90,-90,40,-96,0,-100);c.curve_to(-40,-96,-90,-90,-126,-20);c.close_path();col(c,K["hair"]);c.fill();circ(c,0,-84,13);fo(c,"#ffd23f",w=4)
        pface(c,K,frost=frost,**f)
        if K.get("turban"):
            c.new_path();c.move_to(-142,-52);c.curve_to(-190,-190,-90,-262,10,-250);c.curve_to(120,-262,186,-170,142,-52);c.curve_to(70,-96,-70,-96,-142,-52);c.close_path();fo(c,K["turban"],w=8)
            c.set_line_width(9);col(c,K["tur2"])
            for q in(0,1,2,3):c.move_to(-138+q*12,-84-q*38);c.curve_to(-60,-150-q*28,40,-108-q*34,134-q*14,-92-q*38);c.stroke()
            if K.get("jewel"):
                c.save();c.translate(0,-150);c.new_path();c.move_to(0,-30);c.curve_to(-60,-120,-16,-190,46,-206);c.curve_to(26,-150,40,-90,0,-30);c.close_path();fo(c,"#1fb39f",w=6);circ(c,18,-136,15);fo(c,"#ffd23f",w=4);ell(c,0,0,32,40);fo(c,"#ffd23f",w=6);circ(c,0,0,17);fo(c,"#e01f4f",w=4);c.restore()
            if frost:
                for i in range(12):r=random.Random(i+40);a=pi+pi*(i+.5)/12;col(c,"#f2faff",frost);circ(c,120*cos(a),-120+118*sin(a),r.uniform(10,24));c.fill()
        c.restore()
    for (hx,hy),m in zip(hands or(),(-1,1)):
        sx,sy=m*84,-404;ex,ey=(sx+hx)/2+m*46,(sy+hy)/2+44
        for w,k in((74,OUT),(58,K["robe"])):c.set_line_width(w);col(c,k);c.move_to(sx,sy);c.curve_to(ex,ey,ex,ey,hx,hy);c.stroke()
        circ(c,hx,hy,36);fo(c,K["trim"],w=6);circ(c,hx,hy,26);fo(c,K["skin"],w=5)
    c.restore()
# ---- places
def surf(k,fn):
    if k not in BG:s=C.ImageSurface(C.FORMAT_RGB24,W,H);fn(C.Context(s));BG[k]=s
    return BG[k]
def dome(c,x,y,r):
    c.new_path();c.move_to(x-r,y);c.curve_to(x-r*1.35,y-r*.9,x-r*.3,y-r*1.1,x,y-r*1.75);c.curve_to(x+r*.3,y-r*1.1,x+r*1.35,y-r*.9,x+r,y);c.close_path();c.fill()
def palace(c,x,y,s,k,lit=0,t=0):
    """far palace; one window is lit (the clue for part 2)"""
    c.save();c.translate(x,y);c.scale(s,s);col(c,k);c.rectangle(-190,-120,380,130);c.fill();c.rectangle(-70,-190,140,90);c.fill();dome(c,0,-188,66)
    for m in(-1,1):c.rectangle(m*165-34,-210,68,220);c.fill();dome(c,m*165,-208,40);dome(c,m*105,-118,26)
    c.set_line_width(5)
    for X,Y in((0,-300),(-165,-275),(165,-275)):c.move_to(X,Y);c.line_to(X,Y-34);c.stroke()
    if lit:
        q=lit*(.85+.15*sin(t*9));glow(c,165,-150,85,"#ff9b2e",q);col(c,"#ffd97a",q);rr(c,156,-166,18,30,8);c.fill()
    c.restore()
def skyfill(c,top,mid,low):grad(c,0,0,0,1250,[(0,top),(.6,mid),(1,low)]);c.paint()
def folkground(c,y,k1,k2,k3):
    hill(c,y,16,260,1,k1);hill(c,y+90,12,200,2.4,k2)
    r=random.Random(5)
    for i in range(46):
        x,Y=r.random()*W,y+130+r.random()*560;c.set_line_width(5);c.set_line_cap(1);col(c,k3,.6)
        for d in(-16,-6,6,16):c.move_to(x,Y);c.curve_to(x+d*.4,Y-14,x+d,Y-24,x+d*1.5,Y-28)
        c.stroke()
def tree(c,x,y,s,k,k2):
    c.save();c.translate(x,y);c.scale(s,s);c.set_line_cap(1);col(c,k)
    def br(x,y,a,l,w):
        X,Y=x+l*sin(a),y-l*cos(a);c.set_line_width(w);c.move_to(x,y);c.line_to(X,Y);c.stroke()
        if w>6:br(X,Y,a-.45,l*.74,w*.64);br(X,Y,a+.38,l*.78,w*.62)
    br(0,0,.06,170,44);c.restore()
def night():
    def f(c):
        skyfill(c,"#0a1240","#1c3d86","#5b8fc9");r=random.Random(3)
        for i in range(90):
            x,y=r.random()*W,r.random()*860;q=r.uniform(3,9);col(c,"#fff6d8",r.uniform(.4,1));poly(c,[(x,y-q),(x+q*.3,y-q*.3),(x+q,y),(x+q*.3,y+q*.3),(x,y+q),(x-q*.3,y+q*.3),(x-q,y),(x-q*.3,y-q*.3)]);c.fill()
        hill(c,1120,36,210,.4,"#2c559c");palace(c,265,1105,.95,"#173a78");hill(c,1165,20,170,2,"#234a8e")
        folkground(c,1215,"#9cc4e6","#6f9fcf","#eaf6ff")
    return surf("night",f)
def dawn():
    def f(c):
        skyfill(c,"#4d6fc4","#ff9f8a","#ffe0a0");glow(c,800,1010,560,"#fff0b0",.9);col(c,"#fff3c4");circ(c,800,1020,95);c.fill()
        r=random.Random(3)
        for i in range(5):cloud(c,r.random()*W,380+i*110,1.1,"#ffffff",.4)
        hill(c,1120,36,210,.4,"#c97f9c");palace(c,265,1105,.95,"#9a5583");hill(c,1165,20,170,2,"#a8688e")
        folkground(c,1215,"#ffe3c4","#e9b58f","#ffffff")
    return surf("dawn",f)
def court():
    def f(c):
        grad(c,0,0,0,1300,[(0,"#6b0f3a"),(1,"#c23a3a")]);c.paint()
        for i in range(8):
            for j in range(12):
                x,y=70+i*135+(j%2)*67,60+j*110;col(c,"#ff8a5a",.22)
                for a in range(4):ell(c,x+20*cos(a*pi/2),y+20*sin(a*pi/2),12,12);c.fill()
        # big scalloped arch behind the throne
        c.new_path();c.move_to(150,1260);c.line_to(150,700)
        for i in range(6):
            a0=pi+pi*i/6;a1=pi+pi*(i+1)/6;am=(a0+a1)/2;c.curve_to(540+470*cos(am),700+400*sin(am),540+470*cos(am),700+400*sin(am),540+390*cos(a1),700+330*sin(a1))
        c.line_to(930,1260);c.close_path();c.set_line_width(38);col(c,"#ffc83a");c.stroke_preserve();grad(c,0,300,0,1260,[(0,"#0f5f7a"),(1,"#19a59a")]);c.fill()
        for x in(60,1020):col(c,"#3a1020");c.rectangle(x-62,240,124,1030);c.fill();grad(c,x-52,0,x+52,0,[(0,"#ffe08a"),(.5,"#ffb93a"),(1,"#c97a1c")]);c.rectangle(x-52,240,104,1030);c.fill();col(c,"#c2183c");c.rectangle(x-62,330,124,40);c.rectangle(x-62,1180,124,40);c.fill()
        col(c,OUT);c.rectangle(0,1255,W,H);c.fill();grad(c,0,1265,0,H,[(0,"#8c1d4f"),(1,"#3a0a2c")]);c.rectangle(0,1265,W,H);c.fill()
        for i in range(-3,12):col(c,"#ffc83a",.22);poly(c,[(i*110,1500),(i*110+55,1420),(i*110+110,1500),(i*110+55,1580)]);c.fill()
    return surf("court",f)
def mandala(c,x,y,t,k1,k2,k3):
    col(c,k1);c.paint()
    for n,R0,k,sp in((24,1250,k2,.1),(20,900,k3,-.14),(16,600,k2,.2),(12,350,k3,-.25)):
        col(c,k)
        for i in range(n):
            a=2*pi*i/n+t*sp;c.save();c.translate(x,y);c.rotate(a);c.new_path();c.move_to(R0*.62,0);c.curve_to(R0*.75,-R0*pi/n*.9,R0*.9,-R0*pi/n*.7,R0,0);c.curve_to(R0*.9,R0*pi/n*.7,R0*.75,R0*pi/n*.9,R0*.62,0);c.close_path();c.fill();c.restore()
def stage(c,t):
    """puppet stage curtain: the frame of the whole series"""
    for i in range(9):
        x=i*135;c.new_path();c.move_to(x-5,-10);c.line_to(x-5,92);c.curve_to(x+10,168+4*sin(t*2+i),x+125,168+4*sin(t*2+i),x+140,92);c.line_to(x+140,-10);c.close_path();col(c,"#c2183c" if i%2 else "#e8542a");c.fill_preserve();c.set_line_width(10);col(c,"#ffc83a");c.stroke()
        circ(c,x+67,158+4*sin(t*2+i),13);col(c,"#ffc83a");c.fill()
    for m in(0,1):
        c.save()
        if m:c.translate(W,0);c.scale(-1,1)
        c.new_path();c.move_to(-10,0);c.line_to(46,0);c.curve_to(20,600,58,1200,30+5*sin(t*2),H);c.line_to(-10,H);c.close_path();col(c,"#a81438");c.fill_preserve();c.set_line_width(8);col(c,"#ffc83a");c.stroke();c.restore()
def moon(c,x,y,r=95):
    glow(c,x,y,r*3.6,"#cfe6ff",.6);col(c,"#fff6d8");circ(c,x,y,r);c.fill();col(c,"#e8dcae",.7)
    for dx,dy,q in((-.3,-.2,.2),(.35,.3,.15),(.1,-.5,.1)):circ(c,x+dx*r,y+dy*r,q*r);c.fill()
def windlines(c,t,n=11,a=.75,sp=1.3):
    r=random.Random(7);c.set_line_width(6);c.set_line_cap(1)
    for i in range(n):
        q=(t*sp*r.uniform(.7,1.2)+r.random())%1;y=280+r.random()*980;x=1350-1750*q;col(c,"#ffffff",a*r.uniform(.4,1));c.move_to(x,y);c.curve_to(x+70,y-22,x+140,y+22,x+230,y-6)
        if i%3==0:c.curve_to(x+280,y-24,x+270,y-60,x+240,y-46)
        c.stroke()
def flakes(c,t,n=46):
    r=random.Random(12)
    for i in range(n):x=(r.random()*1300-t*r.uniform(180,420))%1300-100;y=(r.random()*1500+t*r.uniform(40,110))%1500;col(c,"#ffffff",r.uniform(.4,.95));circ(c,x,y,r.uniform(3,8));c.fill()
def breath(c,x,y,t,d=-1,s=1):
    for i in range(3):q=(t*.7+i/3)%1;col(c,"#ffffff",.75*(1-q));circ(c,x+d*170*q*s,y-50*q*s,(14+40*q)*s);c.fill()
def coin(c,x,y,r,a):
    ell(c,x,y,r*max(.18,abs(cos(a))),r);col(c,"#fff0a0" if cos(a)>.9 else "#ffc52e");c.fill_preserve();c.set_line_width(6);col(c,"#8a4a08");c.stroke();ell(c,x,y,r*.55*max(.18,abs(cos(a))),r*.55);c.set_line_width(4);c.stroke()
def quilt(c,x,y,w,h,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);col(c,OUT);rr(c,-w/2-9,-h/2-9,w+18,h+18,30);c.fill();rr(c,-w/2,-h/2,w,h,24);c.clip();P=("#e8543f","#ffc52e","#19a59a","#f0628c","#5b3fa8")
    for i in range(6):
        for j in range(4):col(c,P[(i*2+j*3)%5]);c.rectangle(-w/2+i*w/6,-h/2+j*h/4,w/6+1,h/4+1);c.fill();col(c,"#fff6e0",.85);circ(c,-w/2+(i+.5)*w/6,-h/2+(j+.5)*h/4,w*.022);c.fill()
    c.restore();c.new_path()
def pill(c,s,x,y,w,bgk="#c2183c",fg="#ffffff",sz=62):
    col(c,"#ffc83a");rr(c,x-w/2-7,y-51,w+14,102,51);c.fill();col(c,bgk);rr(c,x-w/2,y-44,w,88,44);c.fill();text(c,s,x,y+13,sz,900,stroke=0,fg=fg)
# ---- scenes
def s1(c,t):
    p=u(t,1);c.save();zoom(c,1+.08*ease(p),700,1000);paint(c,night());palace(c,265,1105,.95,"#173a78",1,t);moon(c,890,300,62);windlines(c,t)
    ell(c,730,1335,260,26);col(c,"#123a70",.4);c.fill();ell(c,270,1345,150,18);c.fill()
    puppet(c,730,1330,1.04,t,RAMU,hands=[(85,-330),(-85,-300)],shiver=1,rot=.012*sin(t*20),frost=.35,brow=-.7,look=(-.8,.5),chatter=1)
    breath(c,640,815,t,-1,1.1)
    puppet(c,265,1345,.62,t,BITI,hands=[(-120,-250),(210,-470+26*sin(t*12))],rot=.04*sin(t*6),head=.1,brow=-.8,look=(.9,-.7),talk=max(lip(t,"G"),.55 if t<.15 else 0))
    flakes(c,t);c.restore()
    text(c,"रात भर",305,455,172,700,fg="#ffffff",st="#c2183c",stroke=18);text(c,"ठंड में?",310,635,172,700,fg="#ffe14a",st="#c2183c",stroke=18)
    pill(c,"भाग 1/3",225,262,290)
def s2(c,t):
    p=u(t,2);e=t-ST[2];c.save();zoom(c,1.12-.1*ease(e/.5),540,900);paint(c,court())
    glow(c,540,700,620,"#ffe08a",.45)
    puppet(c,205,1330,.72,t,MANTRI,hands=[(-60,-250),(70,-250)],brow=.1,look=(.8,-.1) if e<1.8 else (0,.2),shut=blink(t),mood=.3)
    k=ease((e-.1)/.35);wave=14*sin(t*11)
    puppet(c,610,1345,1.12,t,KING,hands=[(-250,-430+wave),(lerp(150,235,k),lerp(-250,-640,k)+wave)],head=.05*sin(t*5),rot=.02*sin(t*4),brow=.3,mood=.6,look=(0,0),talk=lip(t,"K"))
    X,Y=610+1.12*235,1345+1.12*(-690)+wave*1.1
    if e>.3:
        c.new_path();c.move_to(X-26,Y-52);c.curve_to(X-110,Y+20,X-90,Y+92,X,Y+92);c.curve_to(X+90,Y+92,X+110,Y+20,X+26,Y-52);c.close_path();fo(c,"#7a2fa0",w=8);rr(c,X-38,Y-74,76,28,12);fo(c,"#ffc83a",w=6);coin(c,X,Y+22,30,0)
    c.restore();r=random.Random(4)
    for i in range(18):
        t0=1.5+r.random()*1.3;q=e-t0;x=r.uniform(90,990)
        if q>0:coin(c,x,190+900*q*q+160*q,r.uniform(26,42),q*9+i)
    if e>1.75:
        z=ease((e-1.75)/.2);text(c,"100 मोहरें!",600,1165,150,1000,scale=.7+.3*z,a=z,fg="#ffe14a",st="#6b0f3a",stroke=16)
def s3(c,t):
    p=u(t,3);e=t-ST[3];c.save();zoom(c,1.0+.1*ease(p),560,1000);paint(c,night(),z=1.5,x=-190,y=-60);palace(c,-150,1155,1.4,"#173a78",0);glow(c,560,950,650,"#ff9b5a",.38);windlines(c,t,6,.4)
    puppet(c,745,1650,1.5,t,RAMU,hands=[(-215,-330),(110,-240)],rot=-.07,head=-.13,shiver=.35,frost=.35,brow=-.6,mood=.8,look=(-.75,.55),talk=lip(t,"R"),shut=e>2.6 and blink(t*1.3))
    puppet(c,270,1650,1.0,t,BITI,hands=[(-70,-330),(90,-330)],rot=.05,head=.1,brow=-.7,mood=.5,look=(.8,-.8),shut=blink(t,1))
    c.restore()
    k=ease((e-.75)/.3)
    if k>0:
        for x,y,r in((350,740,16),(325,670,26)):col(c,"#ffffff",k);circ(c,x,y,r);c.fill()
        c.save();c.translate(300,450);c.scale(k*.86,k*.86);col(c,"#ffffff")
        for a in range(10):ell(c,205*cos(a*pi/5),120*sin(a*pi/5),95,80);c.fill()
        ell(c,0,0,225,140);c.fill();quilt(c,0,4+5*sin(t*4),330,200,.05*sin(t*3));c.restore()
def s4(c,t):
    p=u(t,4);e=t-ST[4];q=clamp((e-.9)/1.3);c.save();zoom(c,1+.32*ease(e/2.4),620,1080)
    paint(c,night());palace(c,265,1105,.95,"#173a78",1,t)
    a=lerp(.15,1.05,ease(e/2.4));moon(c,540-460*cos(a*pi*.9),620-330*sin(a*pi*.9),70)
    if q>.55:
        c.push_group();paint(c,dawn());c.pop_group_to_source();c.paint_with_alpha(ease((q-.55)/.45))
    tree(c,965,1290,1.35,"#122a5c","#fff");ell(c,600,1322,150,16);col(c,"#123a70",.4);c.fill()
    fr=lerp(.35,1,ease(e/2.2));puppet(c,600,1318,.66,t,RAMU,hands=[(85,-330),(-85,-300)],shiver=1.1,frost=fr,brow=-.5 if e<1.3 else .5,look=(-.9,-.1),talk=lip(t,"R"),chatter=1)
    breath(c,545,985,t,-1,.7);windlines(c,t,16,.85*(1-q*.8),2.1);flakes(c,t*1.6,int(80*(1-q))+4);c.restore()
    h=("रात 10 बजे","रात 1 बजे","सुबह 4 बजे","सुबह 6 बजे")[min(3,int(e/2.45*4))]
    pill(c,h,540,330,470,"#0f1a52",sz=66)
def s5(c,t):
    p=u(t,5);e=t-ST[5];c.save();zoom(c,1+.07*ease(p),540,900);paint(c,dawn());glow(c,800,1010,620,"#fff0b0",.5)
    k=ease(e/.3);puppet(c,lerp(-260,130,k),1330,.7,t,MANTRI,hands=[(-60,-250),(70,-250)],mood=.6,look=(.9,0),brow=-.2,shut=blink(t))
    jump=30*abs(sin(e*9))*(e<.7)
    puppet(c,lerp(-60,405,k),1345-jump,1.06,t,KING,hands=[(-215,-560+15*sin(t*14)),(225,-560+15*sin(t*14))],rot=.04,wide=1,brow=-.5,look=(.9,.1),talk=lip(t,"K"))
    puppet(c,850,1338,.93,t,RAMU,hands=[(80,-330),(-80,-300)],shiver=.6,frost=1,brow=-.3,mood=.7,look=(-.7,-.1),shut=blink(t,.6));breath(c,780,880,t,-1,.7)
    c.restore();e2=clamp(1-abs(e-.5)*2)
def s6(c,t):
    e=t-ST[6];g=gs(6)[0];cut=g["t"]+g["d"]+.2
    if t<cut:
        p=(t-ST[6])/(cut-ST[6]);c.save();zoom(c,1+.22*ease(p),540,850);paint(c,dawn(),z=1.7,x=-160,y=60)
        puppet(c,540,1980,1.95,t,RAMU,hands=[(-60,-260),(60,-250)],shiver=.2,frost=.9,head=.03*sin(t*2),strings=0,brow=-.45,mood=.4,look=(lerp(-.1,-.9,ease(p*2)),-.25),talk=lip(t,"R"),glint=ease((p-.35)/.3));c.restore()
    else:
        q=t-cut;c.save();zoom(c,1.02+.1*ease(q/1.2),540,820);mandala(c,540,850,t*1.5,"#0c1c4c","#142a68","#1a377f")
        glow(c,540,820,600,"#6fa8ff",.35)
        puppet(c,262,1700,1.4,t,KING,hands=[(-120,-230),(190,-640)],rot=.05,head=.1,strings=0,brow=lerp(-.3,.5,ease((q-.6)/.4)),wide=.6,look=(.9,.1),mood=lerp(.2,-.6,ease((q-.6)/.4)))
        puppet(c,850,1700,1.28,t,RAMU,hands=[(-150,-560),(120,-230)],rot=-.12,head=-.12,strings=0,frost=.8,brow=-.2,look=(-.9,0),talk=.2+.3*abs(sin(t*15)))
        c.restore()
        for i in range(3):
            z=ease((q-.12-i*.16)/.12)
            if z>0:circ(c,700+i*95,430,32*z);fo(c,"#ffe14a",w=9)
def s7(c,t):
    p=u(t,7);e=t-ST[7];sh=10*sin(t*50)*clamp(1-e*2.5);c.save();zoom(c,1.25-.22*ease(e/.18)+.06*p,540,800);c.translate(sh,0);mandala(c,540,800,t*2,"#7a0a1e","#a3142c","#d2322c")
    puppet(c,540,2010,1.95,t,KING,hands=[(-215,-150),(200,-320-16*abs(sin(t*10)))],strings=0,head=.03*sin(t*16),brow=1.1,mood=-.9,look=(0,.05),talk=lip(t,"K"));c.restore()
    if e>.95:
        z=ease((e-.95)/.15);c.save();c.translate(300,1225);c.rotate(-.12);c.scale(1.6-.6*z,1.6-.6*z);text(c,"100 मोहरें",0,0,84,600,a=z,fg="#ffe14a",stroke=10);c.set_line_width(20);c.set_line_cap(1);col(c,"#ffffff",z);c.move_to(-190,-4);c.line_to(lerp(-190,190,ease((e-1.1)/.2)),-14);c.stroke();c.restore()
def s8(c,t):
    p=u(t,8);e=t-ST[8];g=gs(8)[0];c.save();zoom(c,1+.1*ease(p),540,1000);mandala(c,540,760,t*.8,"#170f45","#241a63","#30237d");glow(c,540,800,640,"#8f7bff",.4)
    for i,(x,y,s,o) in enumerate(((190,700,170,0),(890,690,200,.5),(170,1050,120,.9),(930,1040,130,1.3))):
        z=ease((e-.2-o*.4)/.25);text(c,"?",x,y+16*sin(t*3+o*4),int(s),400,a=z*.9,fg=("#ffe14a","#ff7fa6")[i%2],st="#170f45",scale=.6+.4*z)
    puppet(c,540,1840,1.62,t,BITI,hands=[(-190,-300),(105,-435)],strings=0,head=.08*sin(t*2.2),wide=.6,brow=-.5,mood=-.2,look=(.7*sin(t*1.7),-.6) if t<g["t"]+g["d"] else (0,0),talk=lip(t,"G"),shut=blink(t,.9));c.restore()
    z=ease((t-g["t"]-g["d"]-.1)/.25)
    if z>0:
        text(c,["अगला","भाग"],540,330,130,1000,a=z,scale=.8+.2*z,fg="#ffe14a",st="#c2183c",stroke=16)
        c.save();c.translate(540,495);c.scale(z,z);c.translate(-540,-495);pill(c,"कल सुबह 9 बजे",540,495,620,sz=76);c.restore()
SC={i:globals()[f"s{i}"] for i in ST}
def frame(sc,t,surf=None):
    s=surf or C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);c.save();SC[sc](c,t);c.restore();stage(c,t)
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
