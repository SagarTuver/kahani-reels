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
MEE=dict(BOY,shirt="#8e2f4a",sh2="#73243b",pants="#3b4a63",stripe="#f3e3c0",skin="#c98a5e",sk2="#b5774d",hair="#241519",braid=True,shoe="#2b1d22")
MAD=dict(BOY,shirt="#1f8f8a",sh2="#17736f",pants="#17736f",skin="#b97c54",sk2="#a56b46",hair="#2a1d20",shoe="#6b4230",lady=True,pallu="#f0b23a",border="#c9402f")
KID=dict(BOY,shirt="#8e2f4a",sh2="#73243b",pants="#3b4a63",stripe="#f3e3c0",hair="#1c1512",skin="#b97c54",sk2="#a56b46")
_G={}
def room4(kind="day",board=True):
    q=(kind,board)
    if q in _G:return _G[q]
    P={"day":("#cfe3c4","#eef3da","#8a9f7a","#b98a5c","#9a6d44"),"eve":("#5b5a86","#c98f86","#463f66","#6f4a56","#573845"),"night":("#1d2450","#34406f","#161b3d","#3b2f4d","#2c2340")}[kind]
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);grad(c,0,0,0,1200,[(0,P[0]),(1,P[1])]);c.paint()
    col(c,P[2]);c.rectangle(0,1000,W,205);c.fill();col(c,P[3]);c.rectangle(0,1200,W,H);c.fill();col(c,P[4]);c.rectangle(0,1200,W,14);c.fill()
    for y in(1300,1450,1640):c.rectangle(0,y,W,5)
    c.fill()
    if board:
        col(c,"#7a4b32");rr(c,70,300,940,480,14);c.fill();col(c,"#1f4a3c" if kind=="day" else "#1b3a3a");c.rectangle(92,322,896,436);c.fill();col(c,"#e9dcc3");c.rectangle(120,772,130,10);c.fill()
        c.set_line_width(5);col(c,"#ffffff",.35);poly(c,[(150,730),(300,730),(150,630)]);c.stroke();circ(c,890,680,48);c.stroke();c.move_to(890,680);c.line_to(938,680);c.stroke()
    s.flush();_G[q]=s;return s
def sheet(c,x,y,s,rot,num,old=False,ink=1,cross=1,name="",ok=False,a=1):
    """answer copy, 440x600, centred; ink 0..1 = how far the red number is stamped"""
    c.save();c.translate(x,y);c.rotate(R(rot));c.scale(s,s)
    col(c,"#000000",.2);rr(c,-210,-286,440,600,8);c.fill();col(c,"#ecd9a6" if old else "#fffdf4");rr(c,-220,-300,440,600,8);c.fill()
    if old:
        col(c,"#cfae6c",.45)
        for dx,dy,r in((-160,220,46),(150,-40,34),(-120,-120,24)):circ(c,dx,dy,r);c.fill()
        c.set_line_width(3);col(c,"#c2a262");c.move_to(-220,0);c.line_to(220,0);c.move_to(0,-300);c.line_to(0,300);c.stroke()
    c.set_line_width(2.5);col(c,"#b08a4c" if old else "#9cc3dd",.7)
    for i in range(11):c.move_to(-205,-110+i*36);c.line_to(205,-110+i*36)
    c.stroke();col(c,"#e07a7a",.7);c.move_to(-160,-296);c.line_to(-160,296);c.stroke()
    rn=random.Random(3 if old else 8);c.set_line_width(5);c.set_line_cap(1);col(c,"#6b4f3a" if old else "#2b3f78",.85)
    for i in range(11):
        X=-140;e=rn.randint(20,170)
        c.move_to(X,-118+i*36)
        while X<e:X+=16;c.line_to(X,-118+i*36+rn.uniform(-9,5))
    c.stroke()
    if name:text(c,[name],-95,-245,52,240,stroke=0,fg="#6b4f3a" if old else "#2b3f78")
    c.set_line_width(10);R1="#1f9a55" if ok else "#d8302f";col(c,R1)
    for i in range(3):
        if cross<=i/3:continue
        X,Y=150,-40+i*110
        if ok:c.move_to(X-20,Y);c.line_to(X-6,Y+18);c.line_to(X+26,Y-26)
        else:c.move_to(X-20,Y-20);c.line_to(X+20,Y+20);c.move_to(X+20,Y-20);c.line_to(X-20,Y+20)
    c.stroke()
    if ink>0:
        z=lerp(1.9,1,ease(ink));c.save();c.translate(105,-205);c.rotate(-.12);c.scale(z,z);c.push_group()
        c.set_line_width(9);col(c,R1);circ(c,0,0,80);c.stroke();d=font(92,True);w=d.getlength(num)
        lat(c,num,0,4,96,R1);c.pop_group_to_source();c.paint_with_alpha(clamp(ink*2));c.restore()
    c.restore()
_L={}
def lat(c,s,x,y,sz,k):
    q=(s,sz,k)
    if q not in _L:
        f=font(sz,True);w=int(f.getlength(s))+20;im=Image.new("RGBA",(w,sz*2),(0,0,0,0));ImageDraw.Draw(im).text((w/2,sz),s,font=f,anchor="mm",fill=k)
        a=np.asarray(im).astype(np.uint16);al=a[...,3:4];o=np.dstack([(a[...,2::-1]*al//255),al]).astype(np.uint8);b=bytearray(o.tobytes());_L[q]=(C.ImageSurface(C.FORMAT_ARGB32,w,sz*2,b,w*4),w,b)
    m,w,_=_L[q];c.save();c.set_source_surface(m,x-w/2,y-sz);c.paint();c.restore()
def env(c,x,y,s,rot,ribbon=True,open_=0,back=True,front=True):
    c.save();c.translate(x,y);c.rotate(R(rot));c.scale(s,s)
    if back:
        col(c,"#000000",.2);rr(c,-242,-138,500,310,10);c.fill();col(c,"#a9793f");rr(c,-250,-150,500,300,10);c.fill()
        if open_:col(c,"#b98a4e");poly(c,[(-250,-146),(250,-146),(0,-146-190*open_)]);c.fill()
    if front:
        col(c,"#d3a663");c.move_to(-250,-146);c.line_to(0,20);c.line_to(250,-146);c.line_to(250,150);c.line_to(-250,150);c.close_path();c.fill()
        c.set_line_width(4);col(c,"#a9793f");c.move_to(-250,150);c.line_to(-20,8);c.move_to(250,150);c.line_to(20,8);c.stroke()
        if not open_:col(c,"#c4934f");poly(c,[(-250,-148),(250,-148),(0,50)]);c.fill();c.set_line_width(4);col(c,"#a9793f");c.move_to(-250,-148);c.line_to(0,50);c.line_to(250,-148);c.stroke()
        if ribbon:
            col(c,"#d8302f");c.rectangle(-22,-150,44,300);c.fill();c.rectangle(-250,-20,500,40);c.fill()
            for m in(1,-1):poly(c,[(0,0),(m*86,-52),(m*86,48)]);c.fill()
            col(c,"#a31f22");circ(c,0,0,24);c.fill()
    c.restore()
def wood(c,k=("#a9744a","#7f5232"),l="#6d452a"):
    grad(c,0,0,0,H,[(0,k[0]),(1,k[1])]);c.paint();col(c,l,.5)
    for y in range(60,H,260):c.rectangle(0,y,W,7)
    c.fill();glow(c,540,760,860,"#ffe3a8",.35)
def desk(c,y=1190,x=90,w=900,k=("#c28a55","#8f5f38")):
    col(c,k[1]);c.rectangle(x+30,y+30,w-60,190);c.fill();col(c,"#6d452a");c.rectangle(x+40,y+40,26,330);c.rectangle(x+w-66,y+40,26,330);c.fill();col(c,k[0]);rr(c,x,y,w,40,10);c.fill()
def talk(g,t,f=0,e=1):return (.15+.5*abs(sin(t*10)))*(g["t"]+g["d"]*f<t<g["t"]+g["d"]*e)
def s1(c,t):
    g=gs(1)[0];cut=g["t"]+g["d"]*.46
    paint(c,room4("day"));q=ease((t-cut)/.45)
    c.save();zoom(c,1+.03*t+.10*q,lerp(400,660,q),1000)
    n,f=person(c,770,1350,1.5,-1,MAD,arms=(lerp(40,62,q),lerp(70,84,q),-6,6),smile=.8,brow=-.05,look=(.7,.3))
    env(c,n[0]-70,n[1]-14,.42+.05*q,-6+4*sin(t*4))
    n,f=person(c,270,1355,1.4,1,MEE,arms=(26,46,-6,6),smile=lerp(-.6,-.1,q),brow=-.6,look=(lerp(.1,.8,q),lerp(.7,0,q)),head=lerp(9,-3,q),tear=(t*.7)%1 if t<cut+.3 else 0,open_=.5*q)
    sheet(c,n[0]-20,n[1]+70,.42,-8,"18")
    if t>cut:
        for i in range(8):
            a=i*pi/4+t;p=(t*1.3+i*.13)%1;col(c,"#ffd23f",1-p);circ(c,n[0]+265+(90+90*p)*cos(a),n[1]-20+(80+80*p)*sin(a),8);c.fill()
    c.restore();text(c,"फेल का इनाम?".split(),540,500,172,1000,fg="#ffd23f",stroke=14,scale=1+.02*sin(t*3))
def pen(c,x,y,rot):
    c.save();c.translate(x,y);c.rotate(R(rot));col(c,"#d8302f");rr(c,-15,-330,30,290,12);c.fill();col(c,"#8c1b1e");c.rectangle(-15,-90,30,16);c.fill();col(c,"#f2d9b0");poly(c,[(-15,-46),(15,-46),(0,0)]);c.fill();c.restore()
def s2(c,t):
    g=gs(2)[0];u=t-ST[2];wood(c);zoom(c,1.0+.035*u,560,640);k=g["t"]+g["d"]*.62
    ink=clamp((t-k)/.22);cr=clamp((u-.2)/1.5);sheet(c,540,800,1.45,-3+(1-ink)*0,"18",ink=ink,cross=cr,name="मीरा")
    i=min(2,int(cr*3));px,py=(770,720+i*160) if cr<1 else (lerp(780,730,ease((t-k+.4)/.4)),lerp(1050,520,ease((t-k+.4)/.4)))
    if ink<1:pen(c,px+10*sin(t*22),py+12*cos(t*19),28)
    else:e=ease((t-k-.22)/.4);pen(c,lerp(730,1180,e),lerp(520,900,e),28+40*e)
def s3(c,t):
    g=gs(3)[0];u=t-ST[3];paint(c,room4("eve"));zoom(c,1.08+.05*u,540,1050)
    for x,k in((190,KID),(890,KID)):
        e=ease(u/1.7);person(c,x+(-1 if x<540 else 1)*460*e,1215,.8,-1 if x<540 else 1,k,**{q:v for q,v in run(t,1.1).items() if q!="lean"},arms=(20*sin(t*7),20*sin(t*7)+10,-20*sin(t*7),0),smile=.1)
    person(c,540,1430,1.75,1,MEE,arms=(38,128,34,132),smile=-.7,brow=-.8,look=(-.1,.8),head=10+2*sin(t*2.2),tear=(t*.8)%1,open_=talk(g,t,.48)*.7,eye=1 if (u%1.7)<1.5 else 0,bob=3*sin(t*7))
    desk(c,1240);sheet(c,330,1238,.34,-80,"18")
def s4(c,t):
    g=gs(4)[0];u=t-ST[4];paint(c,room4("day",False));cut=g["t"]+g["d"]*.46;q=ease((t-cut)/.6);zoom(c,1.02+.05*q,620,950)
    X,Y,Wd,Hh=470,480,500,790
    col(c,"#54708a");rr(c,X-14,Y-14,Wd+28,Hh+28,12);c.fill();col(c,"#2c3f52");c.rectangle(X,Y,Wd,Hh);c.fill()
    for i in range(1,4):col(c,"#6f8ca6");c.rectangle(X,Y+i*195,Wd,14);c.fill()
    for i,(sx,sy) in enumerate(((X+20,Y+195),(X+250,Y+195),(X+30,Y+585),(X+20,Y+780))):
        for j in range(5):col(c,("#b8453a","#e0a93e","#4b6fb5","#efe3c8","#2fa36b")[(i+j)%5]);c.rectangle(sx+j*38,sy-90-(j*37%40),32,90+(j*37%40));c.fill()
    glow(c,X+300,Y+300,300,"#ffd98a",.8*ease((u-.4)/.6)*(1-.4*q));
    op=ease((u-.1)/.8);w=Wd/2*(1-.72*op)
    for m in(0,1):
        x0=X if m==0 else X+Wd-w
        col(c,"#7f9db8");c.rectangle(x0,Y,w,Hh);c.fill();c.set_line_width(5);col(c,"#54708a");c.rectangle(x0+w*.1,Y+40,w*.8,Hh-80);c.stroke();col(c,"#e9eef2");rr(c,x0+(w*.8 if m==0 else w*.1),Y+370,max(6,w*.08),70,4);c.fill()
    ex,ey=X+290,Y+330
    if t<cut:env(c,ex,ey,.38,-4)
    r=ease((u-.7)/.8);n,f=person(c,lerp(230,300,r),1350,1.65,1,MAD,arms=(lerp(20,118,r)-50*q,lerp(30,112,r)-30*q,-6,6),smile=.4+.4*q,brow=-.1,look=(.7,lerp(-.5,.4,q)),head=lerp(-6,3,q))
    if t>=cut:env(c,lerp(ex,n[0]+80,q),lerp(ey,n[1]-10,q),lerp(.38,.56,q),-4+4*sin(t*3))
def s5(c,t):
    a,b=gs(5);cut=b["t"]-.15
    if t<cut:
        u=t-ST[5];wood(c,("#5f7f8c","#3d5661"),"#33495a");e=ease((u-.35)/1.0);k=a["t"]+a["d"]*.58;zoom(c,1+.03*u+.12*ease((t-k)/.3),560,650)
        op=ease(u/.3);env(c,540,1150,1.35,0,False,max(.01,op),front=False)
        c.save();c.rectangle(-100,-100,1400,1240);c.clip();sheet(c,540,lerp(1290,700,e),1.2,2*sin(u),"12",old=True,ink=clamp((t-k)/.2));c.restore()
        env(c,540,1150,1.35,0,False,1,back=False)
    else:
        u=t-cut;paint(c,room4("day"),z=1.15);zoom(c,1+.05*u,540,1000)
        n,f=person(c,470,1500,2.2,1,MEE,arms=(48,96,40,92),smile=.0,brow=-.7,look=(lerp(.3,.7,ease((u-.7)/.3)),lerp(.8,-.4,ease((u-.7)/.3))),head=lerp(8,-6,ease((u-.7)/.3)),open_=talk(b,t,.45)*.9+.1)
        sheet(c,n[0]+60,n[1]+10,.55,6,"12",old=True)
        text(c,["?"],850,620+14*sin(t*4),240,300,a=ease((u-.9)/.25),fg="#ffd23f",stroke=14)
def s6(c,t):
    g=gs(6)[0];u=t-ST[6];paint(c,room4("day",False),z=1.1);k=g["t"]+g["d"]*.70;q=ease((t-k)/.4);zoom(c,1+.03*u,540,900)
    rays(c,330,1000,t,.25*q)
    person(c,lerp(540,330,q),1500,lerp(2.2,1.75,q),1,MAD,arms=(30,118,-6,8),smile=1,brow=-.15,look=(lerp(0,.6,q),0),head=4*sin(t*2),open_=talk(g,t,.45),eye=1 if u%1.9<1.75 else 0)
    if q>0:
        c.save();c.translate(790,900);c.scale(.5+.5*q,.5+.5*q);c.translate(-790,-900);col(c,"#fff6dd");c.save();c.translate(790,900);c.rotate(.05);c.rectangle(-215,-270,430,570);c.fill();c.rectangle(-190,-245,380,460);c.clip();c.translate(-790,-900);grad(c,0,650,0,1150,[(0,"#d8b981"),(1,"#a88452")]);c.paint()
        O=dict(MEE,shirt="#8b6a48",sh2="#755637",pants="#5c452f",stripe="#e6cf9e",skin="#c99a6a",sk2="#b28455",hair="#3b2819")
        n,f=person(c,765,1150,1.12,1,O,arms=(30,60,-6,6),smile=-.5,brow=-.6,look=(.2,.7),head=6);sheet(c,n[0]+30,n[1]+30,.3,5,"12",old=True);c.restore();c.restore()
        text(c,["मेरी!"],560,500,190,900,a=q,fg="#ffd23f",stroke=14,scale=.8+.2*q)
def s7(c,t):
    a,b,d=gs(7);c1=b["t"]-.15;c2=d["t"]-.15
    if t<c1:
        u=t-ST[7];paint(c,room4("night",False));zoom(c,1.03+.02*u,540,1000)
        col(c,"#6b4a3a");rr(c,90,420,400,430,12);c.fill();c.save();c.rectangle(112,442,356,386);c.clip();grad(c,0,442,0,828,[(0,"#0f1740"),(1,"#4b5a92")]);c.paint();col(c,"#fff3c4");p=(u/3.4)%1;circ(c,140+300*p,620-120*sin(pi*p),32);c.fill()
        for i in range(3):cloud(c,(i*190+u*50)%520+60,790,1.0,"#c9d3ee",.28)
        c.restore();col(c,"#6b4a3a");c.rectangle(283,442,14,386);c.rectangle(112,628,356,14);c.fill()
        n_=min(6,int(u/.52));z=(u/.52)%1
        c.save();c.translate(770,620);col(c,"#fffdf4");rr(c,-130,-150,260,300,12);c.fill();col(c,"#d8302f");rr(c,-130,-150,260,64,12);c.fill();lat(c,str(3+n_*4),0,34,150,"#27365e");c.restore()
        if z<.5 and u>.5:c.save();c.translate(770+z*260,620+z*420);c.rotate(z*1.6);col(c,"#fffdf4",1-z*2);c.rectangle(-130,-86,260,236);c.fill();c.restore()
        glow(c,800,1080,620,"#ffc76a",.65)
        n,f=person(c,460,1430,1.65,1,dict(MEE,shirt="#4d6fb8",sh2="#3b5796",stripe="#ffd166"),arms=(44+4*sin(t*9),84+7*sin(t*13),30,70),smile=.25,brow=.15,look=(.4,.8),head=9)
        desk(c,1235);col(c,"#2f8f6b");c.rectangle(140,1200,190,36);c.fill();col(c,"#d8483b");c.rectangle(155,1166,170,34);c.fill();col(c,"#fffdf4");poly(c,[(500,1236),(720,1236),(700,1212),(520,1212)]);c.fill()
        c.set_line_width(14);c.set_line_cap(1);col(c,"#e8a33d");c.move_to(890,1230);c.line_to(860,1090);c.line_to(800,1020);c.stroke();col(c,"#e8483f");poly(c,[(830,980),(860,1040),(740,1090),(720,1030)]);c.fill();rr(c,840,1220,100,18,8);c.fill()
    elif t<c2:
        u=t-c1;paint(c,room4("day"));rays(c,540,950,t,.3);j=abs(sin(u*5))*60;zoom(c,1.04,540,1000)
        for x,f_ in((110,1),(990,-1)):person(c,x,1290-abs(sin(u*6+x))*22,1.1,f_,KID,arms=(70+15*sin(t*14),120,50,110),smile=1,open_=.6)
        n,f=person(c,470,1370-j,1.65,1,MEE,arms=(100,125,-150,-170),smile=1,open_=.8,brow=-.1,eye=0 if u%1<.6 else 1)
        sheet(c,n[0]+130,n[1]-50,.56,6+4*sin(t*5),"64",ok=True)
        rn=random.Random(5)
        for i in range(70):
            x0,v,ph,cc=rn.random()*1080,rn.uniform(300,650),rn.random()*6,rn.choice(("#e8483f","#ffd23f","#35a7a0","#ffffff","#b765c0"));yy=-60-rn.random()*500+v*u*1.8
            if -40<yy<1500:c.save();c.translate(x0+24*sin(u*3+ph),yy);c.rotate(u*4+ph);col(c,cc);c.rectangle(-11,-6,22,12);c.fill();c.restore()
    else:
        u=t-c2;wood(c,("#8a5a78","#5a3a55"),"#4a2f48");e=ease((u-.5)/1.3);zoom(c,1+.025*u,540,900)
        q=ease((u-1.9)/.4)
        if q<=0:env(c,540,1010,1.35,0,False,1,front=False)
        c.save();c.rectangle(-100,-100,1400,1100);c.clip();(sheet(c,540,lerp(560,1130,e),1.15,-3*(1-e),"18",name="मीरा") if q<=0 else None);c.restore()
        env(c,540,1010,1.35,0,False,1,back=False) if q<=0 else None
        if q>0:env(c,540,1010,1.35,0,False,0);c.save();c.translate(540,1010);c.scale(q,q);col(c,"#d8302f");circ(c,0,30,62);c.fill();c.scale(1.5,1.5);c.restore();heart(c,540,1042,.85*q,1)
        if q>0:text(c,["किसी","और","के","लिए"],540,620,120,1000,a=q,fg="#ffd23f",stroke=12)
def heart(c,x,y,s,a):
    c.save();c.translate(x,y);c.scale(s,s);c.move_to(0,30);c.curve_to(-50,-5,-30,-42,0,-16);c.curve_to(30,-42,50,-5,0,30);col(c,"#ffffff",a);c.fill();c.restore()
def s8(c,t):
    g=gs(8)[0];u=t-ST[8];paint(c,bg("gold",townon=False),z=1.02+.02*u);hill(c,1330,60,260,.9,"#5b3a22")
    c.save();c.rectangle(0,0,W,H);col(c,"#2a1636",.45);c.fill();c.restore()
    person(c,650,1312,1.35,-1,MAD,smile=.9,look=(.6,.2),arms=(30,60,-6,6));n,f=person(c,430,1312,1.1,1,MEE,smile=.9,look=(.6,-.4),head=-5,arms=(10,18,-8,6))
    w=g["text"].replace("।","").replace(",","").split();L=[len(x)+1.5 for x in w];q=(t-g["t"]+.1)/g["d"]*sum(L);rows=[(w[:3],128),(w[3:6],128),(w[6:],128)];i=0;ac=0
    for r_,(ws,sz) in enumerate(rows):
        a=clamp((q-ac)/4);ac+=sum(L[i:i+len(ws)]);i+=len(ws);text(c,ws,540,(340,495,665)[r_]+26*(1-ease(a)),sz,1040,a=ease(a),fg="#ffd23f" if r_==2 else "#ffffff",stroke=11)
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
