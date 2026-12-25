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

DIN=dict(BOY,shirt="#a8423c",sh2="#8a322f",pants="#5a4a42",stripe="#c96a4e",skin="#b97c54",sk2="#a56b46",hair="#77747c",shoe="#3f2c28",mus=True,scarf="#f0b23a",scarf2="#c98a22")
BIR=dict(BOY,shirt="#2f6f78",sh2="#24575f",pants="#3a4358",stripe="#7fb8b0",skin="#a86d48",sk2="#935c3b",hair="#3c3438",shoe="#2b2226",mus=True,cap="#d9764a",cap2="#b3552f")
P5={"dawn":dict(sky=[(0,"#6f8fb0"),(.45,"#b9c6cf"),(.68,"#f2d9bd")],far="#93a5b4",far2="#7c90a1",road=("#a49a94","#6f6a70"),wall=("#8fa79a","#b7a58f"),fog="#e6ecee",sh="#4b5a66",lit=0),
"night":dict(sky=[(0,"#0d1433"),(.5,"#1f2c58"),(.7,"#41507c")],far="#1f2a4d",far2="#18213f",road=("#39405c","#1a1f38"),wall=("#33465a","#40405a"),fog="#8c9cc4",sh="#141a33",lit=0),
"gold":dict(sky=[(0,"#5fa9cf"),(.42,"#ffdf9e"),(.68,"#ffb765")],far="#d79a6c",far2="#bd7d57",road=("#c99b74","#84604f"),wall=("#9db391","#d0ae86"),fog="#fff0cf",sh="#6a4a3e",lit=1)}
def tyre(c,x,y,r,rot=0,spk=True,k="#23232b"):
    c.set_line_width(r*.2);col(c,k);circ(c,x,y,r);c.stroke();c.set_line_width(3);col(c,"#b9bec6");circ(c,x,y,r*.86);c.stroke()
    if spk:
        c.set_line_width(2)
        for i in range(8):a=rot+i*pi/8;c.move_to(x-r*.85*cos(a),y-r*.85*sin(a));c.line_to(x+r*.85*cos(a),y+r*.85*sin(a))
        c.stroke()
def cycle(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.scale(s,s);tyre(c,-105,-70,70,rot);tyre(c,105,-70,70,rot);c.set_line_width(11);c.set_line_cap(1);c.set_line_join(1);col(c,"#c23b36")
    c.move_to(-105,-70);c.line_to(-45,-160);c.line_to(70,-165);c.line_to(-5,-70);c.line_to(-105,-70);c.move_to(-5,-70);c.line_to(-52,-180);c.move_to(105,-70);c.line_to(64,-196);c.stroke()
    col(c,"#2a2228");rr(c,-88,-196,74,18,9);c.fill();c.set_line_width(9);c.move_to(64,-196);c.line_to(30,-206);c.move_to(64,-196);c.line_to(96,-214);c.stroke();circ(c,-5,-70,15);c.fill();c.restore()
def awning(c,x,y,w,k1,k2,h=78):
    n=int(w/62);q=w/n
    for i in range(n):
        col(c,k1 if i%2 else k2);c.move_to(x+i*q+8*(1-2*i/n)*0,y);c.line_to(x+(i+1)*q,y);c.line_to(x+(i+1)*q,y+h);c.arc(x+(i+.5)*q,y+h,q/2,0,pi);c.close_path();c.fill()
    col(c,"#000000",.16);c.rectangle(x,y,w,16);c.fill()
def sign(c,x,y,w,s,k,fg,sz=58):
    col(c,"#3b2a26");rr(c,x-w/2-8,y-54,w+16,108,12);c.fill();col(c,k);rr(c,x-w/2,y-46,w,92,8);c.fill();text(c,s,x,y+13,sz,w+60,stroke=0,fg=fg)
def kettle(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s);c.set_line_width(11);c.set_line_cap(1);col(c,"#5e666f");c.new_sub_path();c.arc(0,-72,46,pi,0);c.stroke();c.set_line_width(17);col(c,"#9aa4ad");c.move_to(48,-32);c.line_to(88,-72);c.stroke()
    col(c,"#aeb8c0");c.move_to(-58,0);c.curve_to(-72,-52,-44,-80,0,-80);c.curve_to(44,-80,72,-52,58,0);c.close_path();c.fill();col(c,"#dfe6ea",.7);rr(c,-42,-58,16,44,8);c.fill();col(c,"#5e666f");circ(c,0,-86,11);c.fill();c.restore()
def cup(c,x,y,s=1,t=0,steam_=True):
    c.save();c.translate(x,y);c.scale(s,s);col(c,"#c77a45");poly(c,[(-27,-58),(27,-58),(19,0),(-19,0)]);c.fill();col(c,"#a35c30");c.rectangle(-25,-42,50,7);c.fill();c.save();c.scale(1,.3);circ(c,0,-193,26);c.restore();col(c,"#7a4322");c.fill();c.restore()
    if steam_:steam(c,x,y-66*s,s,t)
def steam(c,x,y,s,t,a=.6):
    c.set_line_cap(1)
    for i in(-1,0,1):
        p=(t*.6+i*.33)%1;c.set_line_width(8*s);col(c,"#ffffff",a*sin(pi*p));X=x+i*15*s;Y=y-p*70*s;c.move_to(X,Y);c.curve_to(X+13*s,Y-16*s,X-13*s,Y-32*s,X,Y-50*s);c.stroke()
def flame(c,x,y,s,t,a=1):
    glow(c,x,y-30*s,330*s,"#ff9a3c",.6*a*(1+.12*sin(t*13)))
    for k,w,h,o in(("#f2542d",62,150,0),("#ff9a2e",44,112,1.3),("#ffe27a",24,68,2.1)):
        for m in(-.5,.5,0):
            hh=h*s*a*(.72+.22*sin(t*11+o+m*7))*(1 if m==0 else .7);X=x+m*66*s;W_=w*s*.62;sw=16*s*sin(t*8+o+m*4)
            c.move_to(X-W_,y);c.curve_to(X-W_*1.1,y-hh*.45,X-W_*.2+sw*.4,y-hh*.55,X+sw,y-hh);c.curve_to(X+W_*.3+sw*.4,y-hh*.55,X+W_*1.1,y-hh*.45,X+W_,y);c.close_path();col(c,k,.95*clamp(a*2));c.fill()
    for i in range(7):
        p=(t*.8+i*.143)%1;col(c,"#ffd27a",(1-p)*a);circ(c,x+(i-3)*20*s+22*s*sin(t*3+i),y-(60+230*p)*s,4*s);c.fill()
def angithi(c,x,y,s,t,fire=1):
    """clay-lined bucket stove, base at y"""
    c.save();c.translate(x,y);c.scale(s,s);c.save();c.scale(1,.25);circ(c,0,0,100);c.restore();col(c,"#000000",.28);c.fill()
    c.save();c.scale(1,.24);circ(c,0,-616,88);c.restore();col(c,"#3a2420");c.fill()
    for i in range(6):col(c,("#ff7a35" if fire>.3 else "#2a2024"),.9);circ(c,-55+i*22,-152+6*(i%2),14);c.fill()
    c.restore()
    if fire>0:flame(c,x,y-150*s,s,t,fire)
    c.save();c.translate(x,y);c.scale(s,s);c.move_to(-90,-150);c.curve_to(-60,-126,60,-126,90,-150);c.line_to(64,-6);c.curve_to(40,8,-40,8,-64,-6);c.close_path();col(c,"#8b8f98");c.fill_preserve();c.save();c.clip();col(c,"#6b707b");c.rectangle(-95,-160,48,180);c.fill();col(c,"#b8744a");c.rectangle(-95,-160,190,34);c.fill();c.restore()
    col(c,"#2a1b1c");rr(c,-27,-72,54,42,10);c.fill()
    if fire>0:col(c,"#ff8a3a",.9*fire);rr(c,-20,-62,40,30,8);c.fill()
    c.restore()
def tree(c,x,y,k1,k2):
    c.set_line_cap(1)
    def br(x0,y0,a,l,w,d):
        x1,y1=x0+l*sin(a),y0-l*cos(a);c.set_line_width(w);col(c,k1);c.move_to(x0,y0);c.line_to(x1,y1);c.stroke()
        if d:br(x1,y1,a-.5,l*.72,w*.62,d-1);br(x1,y1,a+.42,l*.7,w*.6,d-1)
    br(x,y,0,230,44,4)
_S={}
def street(kind,shut=False):
    """wide lane with the tea stall (left) and the cycle repair shop (right)"""
    if (kind,shut) in _S:return _S[(kind,shut)]
    P=P5[kind];s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);grad(c,0,0,0,H,P["sky"]);c.paint()
    if kind=="night":
        r=random.Random(4)
        for _ in range(60):col(c,"#ffffff",r.uniform(.2,.7));circ(c,r.random()*W,r.random()*600,r.uniform(1,3));c.fill()
        col(c,"#f6efcf");circ(c,860,330,52);c.fill();col(c,"#14204a");circ(c,884,316,46);c.fill()
    else:glow(c,540,900,560,"#fff0c0",.6)
    town(c,1010,P["far"],P["fog"],3);tree(c,540,1210,P["far2"],0)
    g=C.LinearGradient(0,820,0,1210);g.add_color_stop_rgba(0,*rgb(P["fog"],0));g.add_color_stop_rgba(1,*rgb(P["fog"],.75));c.set_source(g);c.rectangle(0,820,W,400);c.fill()
    grad(c,0,1200,0,H,[(0,P["road"][0]),(.5,P["road"][1])]);c.rectangle(0,1200,W,H);c.fill()
    r=random.Random(2)
    for _ in range(45):col(c,P["sh"],.16);c.save();c.translate(r.random()*W,1225+r.random()*650);c.scale(1,.3);circ(c,0,0,r.uniform(14,46));c.restore();c.fill()
    for x,w,wl,a1,a2,sg,sk,fg in((-40,510,P["wall"][0],"#c9402f","#f6e6c8","दीनू चाय","#f0b23a","#5b1f1a"),(610,510,P["wall"][1],"#1f7f8a","#e9efe6","बिरजू साइकिल","#205a66","#ffe9b0")):
        col(c,wl);c.rectangle(x,640,w,570);c.fill();col(c,P["sh"],.75);c.rectangle(x+40,790,w-80,420);c.fill()
        if shut:
            col(c,"#7d8794" if kind!="night" else "#414b68");c.rectangle(x+40,790,w-80,420);c.fill();col(c,"#000000",.16)
            for i in range(14):c.rectangle(x+40,800+i*30,w-80,6)
            c.fill()
        else:
            glow(c,x+w/2,850,230,"#ffd98a",.5);col(c,"#6b4632")
            for y in(910,):c.rectangle(x+60,y,w-120,12);c.fill()
            if x<0:
                for i in range(5):col(c,("#d8483b","#e8b23f","#4f8f6a","#efe3c8","#8a5aa0")[i]);rr(c,x+90+i*66,852,42,58,8);c.fill();col(c,"#5a4038");c.rectangle(x+94+i*66,844,34,12);c.fill()
            else:
                for i in range(4):tyre(c,x+110+i*95,862,42,i,False)
        awning(c,x-20,704,w+40,a1,a2);sign(c,x+w/2+(20 if x<0 else -20),640,400,sg,sk,fg,60 if x<0 else 52)
        if kind=="night":col(c,"#0d1433",.45);c.rectangle(x-20,560,w+40,650);c.fill()
    s.flush();_S[(kind,shut)]=s;return s
def fog(c,t,k,a,y0=980):
    for i in range(6):
        x=(i*330+t*(22+7*i))%1700-300;c.save();c.translate(x,y0+(i*83)%330);c.scale(1,.28);glow(c,0,0,420,k,a);c.restore()
def breath(c,x,y,t,d=1):
    p=(t*.55)%1;col(c,"#ffffff",.34*sin(pi*p))
    for i in range(3):circ(c,x+d*(20+70*p+i*20),y-12*p-i*7,(9+18*p)*(1-.15*i));c.fill()
def talk(g,t,f=0,e=1):return (.15+.5*abs(sin(t*10)))*(g["t"]+g["d"]*f<t<g["t"]+g["d"]*e)
def bench(c,x,y,w):
    col(c,"#5b3b2a");c.rectangle(x+30,y+20,24,100);c.rectangle(x+w-54,y+20,24,100);c.fill();col(c,"#9a6a42");rr(c,x,y,w,30,8);c.fill()
def crack(c,q,t):
    c.set_line_width(12);c.set_line_join(1);c.set_line_cap(1);col(c,"#fff4d6",.9);pts=[(540,1420),(520,1320),(562,1240),(518,1150),(560,1060),(522,960),(552,860),(540,760)];n=max(2,int(q*8));c.move_to(*pts[0]);[c.line_to(*p) for p in pts[1:n]];c.stroke()
def s1(c,t):
    g=gs(1)[0];paint(c,street("dawn"));fog(c,t,"#eef2f4",.4)
    c.save();q=ease((t-1.75)/.4);zoom(c,1+.02*t+.10*q,540,1080)
    person(c,285,1375,1.42,-1,DIN,arms=(48,132,44,128),smile=-.7,brow=.35,look=(.4,.1),head=-6-3*q,eye=1 if t%1.6<1.45 else 0)
    person(c,795,1375,1.42,1,BIR,arms=(48,132,44,128),smile=-.7,brow=.35,look=(.4,.1),head=-6-3*q,eye=1 if (t+.7)%1.8<1.65 else 0)
    crack(c,.65+.35*ease(t/.9),t);breath(c,170,1010,t,-1);breath(c,910,1010,t+.8,1);c.restore()
    text(c,["दस","साल","की","कट्टी!"],540,395,162,1000,fg="#ffd23f",stroke=15,scale=1+.02*sin(t*3))
def s2(c,t):
    g=gs(2)[0];u=t-ST[2];k=g["t"]+g["d"]*.42;paint(c,street("dawn"),z=1.12,cy=1100);fog(c,t,"#eef2f4",.3);zoom(c,1+.025*u,540,1050)
    m=ease((t-k+.35)/.3);aw=ease((t-k-.25)/.18);f=-1 if aw<.5 else 1
    cycle(c,900,1420,1.0,u*3*(1-m))
    # they turn, eyes meet for a moment, both snap away
    lk=(lerp(.5,1,m),lerp(.8,0,m))
    person(c,250,1385,1.45,1 if aw<.5 else -1,DIN,arms=(34+16*sin(t*9)*(1-m),72+14*sin(t*9)*(1-m),24,60),smile=-.3-.4*aw,brow=-.1+.45*aw,look=lk if aw<.5 else (.6,-.2),head=lerp(10,0,m)-9*aw,eye=1 if aw<.5 or u%1.5<1.3 else 0)
    person(c,715,1385,1.45,-1 if aw<.5 else 1,BIR,arms=(40+12*sin(t*8+1)*(1-m),66,20,58),smile=-.3-.4*aw,brow=-.1+.45*aw,look=lk if aw<.5 else (.6,-.2),head=lerp(12,0,m)-9*aw)
    if aw<.5:cup(c,342,1240,.8,t);col(c,"#d9c08a")
    if 0<m and aw<.5:
        c.set_line_width(7);c.set_dash([20,16],-t*60);col(c,"#ffd23f",.9*m);c.move_to(370,980);c.line_to(600,980);c.stroke();c.set_dash([])
    if aw>.5:
        for x in(230,850):text(c,["हुँह!"],x,440+8*sin(t*6),104,360,a=ease((t-k-.4)/.2),fg="#ffffff",stroke=11)
def s3(c,t):
    g=gs(3)[0];u=t-ST[3];k=g["t"]+g["d"]*.47;d=min(2,max(0,int((t-k)/.62))) if t>k else -1
    if t<k:
        paint(c,street("dawn"),z=1.2,cx=200,cy=1150);fog(c,t,"#ffffff",.5);zoom(c,1+.03*u,400,1050);e=ease(u/1.5)
        angithi(c,700,1400,1.25,t,1);n,f=person(c,lerp(40,330,e),1400,1.55,1,DIN,legs=(22*sin(t*8)*(1-e)+4,10*sin(t*8)*(1-e),-22*sin(t*8)*(1-e)-4,-12*(1-e)),arms=(lerp(20,60,e),lerp(80,120,e),10,60),smile=-.1,brow=-.6*e,look=(.9,.5),open_=.45*ease((u-1.3)/.2),head=4*e);breath(c,n[0]+20,n[1]-190,t)
    else:
        P=("dawn","night","gold")[d];z=(t-k)-d*.62
        s_=street(("dawn","gold","dawn")[d]);paint(c,s_,z=1.55,cx=100,cy=1150);fog(c,t+d*9,"#ffffff",.35);c.save();zoom(c,1.06-.06*ease(z/.2),540,1100)
        angithi(c,540,1390,2.0,t,1);kettle(c,540,1108,1.55);steam(c,690,960,1.5,t);c.restore()
        text(c,[("पहली","दूसरी","तीसरी")[d],"सुबह"],540,235,140,900,fg="#ffd23f",stroke=14,scale=lerp(1.15,1,ease(z/.15)))
def s4(c,t):
    g=gs(4)[0];u=t-ST[4];paint(c,street("gold"),z=1.5,cx=300,cy=950);fog(c,t,"#fff6e0",.25);zoom(c,1+.04*u,540,950);sd=1 if u<.95 else -1
    n,f=person(c,540,1520,2.25,sd,DIN,arms=(28,150,20,58),smile=-.15,brow=-.5,look=(.9,-.3+.2*sin(t*3)),head=-5+3*sin(t*3),open_=talk(g,t,.3)*.8)
    for x,y,sz,dl in((190,350,200,.35),(890,330,250,.8),(540,270,150,1.2)):text(c,["?"],x,y+12*sin(t*4+x),sz,260,a=ease((u-dl)/.2),fg="#ffd23f",stroke=14)
def drum(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);col(c,"#3a5f86");rr(c,-95,-250,190,250,14);c.fill();col(c,"#2c4a6b");c.rectangle(-95,-250,50,250);c.fill();col(c,"#4f79a4");[c.rectangle(-99,q,198,14) for q in(-252,-170,-88,-12)];c.fill();c.restore()
def s5(c,t):
    a,b=gs(5);cut=b["t"]-.15
    if t<cut:
        u=t-ST[5];paint(c,street("night",True),z=1.15,cx=200,cy=1150);zoom(c,1.02+.04*u,540,1100);e=ease(u/.9)
        n,f=person(c,lerp(560,640,e),1400+0*e,1.5,-1,DIN,**dict(SIT,hip=lerp(130,62,e)),arms=(40,120,36,110),smile=-.1,brow=-.45,look=(.9,-.2),eye=1 if u%1.3<1.15 else 0,head=-3)
        drum(c,430,1440,1.05);fog(c,t,"#8c9cc4",.35);glow(c,640,1000,300,"#cfd8ff",.14);breath(c,540,1130,t,-1)
    else:
        u=t-cut;paint(c,street("night",True),z=1.12,cx=100,cy=1150);k=b["t"]+b["d"]*.66;fi=ease((t-k)/.6);zoom(c,1+.05*u,500,1150)
        fog(c,t,"#8c9cc4",.4);e=ease(u/1.5);b_=ease((u-1.35)/.4)
        SH=dict(BIR);D="#121833"
        for q in SH:
            if isinstance(SH[q],str):SH[q]=D
        SH["shoe"]=D
        x=lerp(1130,720,e);w=dict(legs=(24*sin(t*8),10*sin(t*8)-8,-24*sin(t*8),-14)) if e<.98 else dict(legs=(0,0,0,0))
        if b_>0:w=dict(legs=(lerp(0,95,b_),lerp(0,-20,b_),lerp(0,50,b_),lerp(0,-70,b_)),hip=lerp(130,84,b_),lean=16*b_)
        c.push_group();silhouette(c,x,1400,1.6,SH,(20+34*b_,40+40*b_,24+30*b_,40+30*b_),w,D);c.pop_group_to_source();c.paint()
        angithi(c,420,1400,1.3,t,fi)
        if b_>.8 and fi<.2:glow(c,520,1200,90,"#ffcf6a",.9);col(c,"#fff0b0");circ(c,520,1200,7+2*sin(t*20));c.fill()
        fog(c,t+30,"#8c9cc4",.28,1120)
def silhouette(c,x,y,s,k,arms,w,D):
    c.push_group();person(c,x,y,s,-1,k,arms=arms,eye=0,**w);m=c.pop_group();col(c,D);c.mask(m)
def s6(c,t):
    g=gs(6)[0];u=t-ST[6];k=g["t"]+g["d"]*.42;paint(c,street("night",True),z=1.5,cx=300,cy=1050);q=ease(u/.35);c.save();zoom(c,1.12-.1*q+.03*u,540,950)
    rays(c,540,1000,t,.10*q);glow(c,470,1250,800,"#ff9a3c",.5*q)
    n,f=person(c,610,1500,2.15,-1,BIR,arms=(56,86,50,80),smile=.25,brow=-.3,look=(.4,lerp(.9,.3,ease((t-k)/.3))),head=8-6*ease((t-k)/.3),eye=1 if u%1.7<1.55 else 0)
    angithi(c,270,1470,1.35,t,1)
    if t>k:
        e=ease((t-k)/.3);c.save();c.translate(900,1000-0*e);c.restore();person(c,lerp(1250,985,e),1560,1.7,-1,DIN,arms=(20,30,10,20),smile=-.1,brow=-.8,look=(.8,0),open_=.6,head=-3)
    c.restore()
    if t>g["t"]+.2:text(c,["बिरजू!"],540,290,200,900,a=ease((u-.38)/.15),fg="#ffd23f",stroke=15,scale=lerp(1.4,1,ease((u-.38)/.2)))
def s7(c,t):
    a,b,d=gs(7);c1=b["t"]-.15;c2=d["t"]-.2;c15=b["t"]+b["d"]*.62
    if t<c1:
        u=t-ST[7];paint(c,street("night",True),z=1.1,cy=1100);zoom(c,1+.03*u,540,1050);glow(c,540,1250,700,"#ff9a3c",.4)
        person(c,240,1400,1.55,1,DIN,arms=(lerp(20,70,ease((u-.8)/.3)),lerp(30,84,ease((u-.8)/.3)),-6,10),smile=-.2,brow=-.7,look=(.8,0),open_=talk(a,t,.32))
        person(c,850,1400,1.55,-1,BIR,arms=(12,24,-8,4),smile=-.4,brow=-.3,look=(lerp(.7,-.3,ease((u-1.4)/.3)),.6),head=8);angithi(c,545,1420,1.0,t,1);fog(c,t,"#8c9cc4",.2)
    elif t<c2:
        u=t-c1;q=ease((t-c15)/.35);paint(c,street("night",True),z=1.45,cx=700,cy=1000);zoom(c,1+.03*u+.06*q,560,950);glow(c,300,1300,800,"#ff9a3c",.55)
        n,f=person(c,650,1510,2.15,-1,BIR,arms=(lerp(38,20,q),lerp(130,30,q),lerp(34,10,q),lerp(126,20,q)),smile=lerp(-.5,.8,q),brow=lerp(.35,-.35,q),look=(lerp(-.5,.8,q),.1),head=lerp(-7,3,q),open_=talk(b,t,.22),tear=0)
        if q>0:
            # his own muffler, held out to the friend
            person(c,lerp(-120,165,q),1540,1.75,1,DIN,arms=(20,34,10,20),smile=lerp(0,.5,q),brow=-.7,look=(.9,-.1),tear=(t*.6)%1);heart(c,400,760-30*(t-c15),1.7*q,1)
    else:
        u=t-c2;paint(c,street("gold"),z=1.08,cy=1100);rays(c,540,900,t,.16);zoom(c,1.02+.03*u,540,1050);fog(c,t,"#fff3d2",.25)
        bench(c,150,1335,780);q=ease((u-.5)/.4);z=8*sin(t*3)
        n,f=person(c,320,1392,1.55,1,DIN,**SIT,arms=(lerp(40,52,q),lerp(100,118,q),10,40),smile=1,brow=-.2,look=(.8,0),head=3*sin(t*3),eye=1 if u%1.4<1.2 else 0);n2,_=person(c,760,1392,1.55,-1,BIR,**SIT,arms=(lerp(40,52,q),lerp(100,118,q),10,40),smile=1,brow=-.2,look=(.8,0),head=-3*sin(t*3+1),open_=.4*(u>1)*abs(sin(t*7)))
        cup(c,n[0]+18,n[1]+26,.95,t);cup(c,n2[0]-18,n2[1]+26,.95,t+.4);angithi(c,540,1545,.8,t,1);heart(c,540,790-26*u,1.9*ease((u-.7)/.3),1)
def heart(c,x,y,s,a,k="#e8483f"):
    if s<=0:return
    c.save();c.translate(x,y);c.scale(s,s);c.move_to(0,30);c.curve_to(-50,-5,-30,-42,0,-16);c.curve_to(30,-42,50,-5,0,30);col(c,k,a);c.fill_preserve();c.set_line_width(4);col(c,"#ffffff");c.stroke();c.restore()
def s8(c,t):
    g=gs(8)[0];u=t-ST[8];paint(c,bg("gold",townon=False),z=1.02+.02*u);hill(c,1330,60,260,.9,"#5b3a22")
    c.save();c.rectangle(0,0,W,H);col(c,"#2a1636",.45);c.fill();c.restore()
    person(c,405,1335,1.3,1,DIN,smile=.9,look=(.7,0),arms=(10,18,60,95));person(c,675,1335,1.3,-1,BIR,smile=.9,look=(.7,0),arms=(10,18,60,95))
    w=g["text"].replace("।","").replace(",","").split();L=[len(x)+1.5 for x in w];q=(t-g["t"]+.1)/g["d"]*sum(L);rows=[(w[:2],128),(w[2:5],142),(w[5:],162)];i=0;ac=0
    for r_,(ws,sz) in enumerate(rows):
        a=clamp((q-ac)/4);ac+=sum(L[i:i+len(ws)]);i+=len(ws);text(c,ws,540,(340,500,685)[r_]+26*(1-ease(a)),sz,1040,a=ease(a),fg="#ffd23f" if r_==2 else "#ffffff",stroke=11)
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
