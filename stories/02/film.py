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
BL=[dict(BOY,shirt="#3f8fd2",sh2="#2f74b0",pants="#5a4632"),dict(BOY,shirt="#7bb84a",sh2="#5e9636",pants="#3a3350",hair="#1c1512"),dict(BOY,shirt="#b765c0",sh2="#934c9c",pants="#3b4a63")]
def house(c,x,y,h=400,w=420,k="#e2b48c",d="#c18f68"):
    col(c,k);c.rectangle(x,y,w,h);c.fill();col(c,d);c.rectangle(x-18,y,w+36,26);c.fill();c.rectangle(x,y+26,w,14);c.fill()
    for i in range(2):
        col(c,"#7a4b3a");rr(c,x+60+i*180,y+100,100,130,10);c.fill();col(c,"#ffe3a0");rr(c,x+72+i*180,y+112,76,106,6);c.fill();col(c,"#7a4b3a");c.rectangle(x+106+i*180,y+112,8,106);c.fill()
def parapet(c,x,y,w=420):
    col(c,"#d3a27a");c.rectangle(x-6,y-48,w+12,50);c.fill();col(c,"#a97853")
    for i in range(9):c.rectangle(x+14+i*46,y-36,20,28)
    c.fill()

ROH=dict(BOY,shirt="#2f8fc9",sh2="#2473a6",pants="#5b4636",stripe="#ffffff")
PAPA=dict(BOY,shirt="#e9e2d2",sh2="#cfc6b2",pants="#4d5566",stripe="#e9e2d2",skin="#b97c54",sk2="#a56b46",mus=True,hair="#231a1c")
def tiffin(c,x,y,s=1,lid=0,rot=0):
    c.save();c.translate(x,y);c.rotate(R(rot));c.scale(s,s)
    c.set_line_width(9);col(c,"#8b98a6");c.move_to(-72,40);c.line_to(-72,-92-lid*.2);c.curve_to(-60,-122-lid*.2,60,-122-lid*.2,72,-92-lid*.2);c.line_to(72,40);c.stroke()
    for i,(h,d) in enumerate((("#dfe7ee","#aab7c4"),("#cdd8e2","#9aa9b8"))):
        yy=-22+i*58;rr(c,-64,yy,128,56,12);g=C.LinearGradient(-64,0,64,0);[g.add_color_stop_rgba(o,*rgb(k)) for o,k in((0,d),(.3,"#ffffff"),(.6,h),(1,d))];c.set_source(g);c.fill();col(c,"#7d8b99");c.rectangle(-64,yy+48,128,5);c.fill()
    c.save();c.translate(0,-lid);c.rotate(R(-lid*.12));rr(c,-68,-52,136,32,14);col(c,"#eef3f7");c.fill();rr(c,-68,-30,136,9,4);col(c,"#9aa9b8");c.fill();circ(c,0,-58,10);col(c,"#9aa9b8");c.fill();c.restore();c.restore()
def shoe(c,x,y,s=1,k="#8a5a3c",hole=False,patch=False,new=False):
    c.save();c.translate(x,y);c.scale(s,s);c.move_to(-60,-50);c.line_to(-14,-50);c.curve_to(0,-18,60,-26,70,4);c.line_to(70,16);c.line_to(-62,16);c.close_path();col(c,k);c.fill();rr(c,-66,12,142,15,7);col(c,"#ffffff" if new else "#4b3527");c.fill()
    c.set_line_width(5);c.set_line_cap(1);col(c,"#ffffff" if new else "#d9c3a5")
    for i in range(3):c.move_to(-14+i*15,-34+i*9);c.line_to(-28+i*15,-24+i*9);c.stroke()
    if hole:col(c,"#2a1812");c.save();c.translate(50,-4);c.scale(1,.7);circ(c,0,0,13);c.restore();c.fill()
    if patch:
        rr(c,34,-19,32,28,5);col(c,"#e0a93e");c.fill();c.set_line_width(3);col(c,"#ffffff");c.set_dash([5,5]);rr(c,37,-16,26,22,4);c.stroke();c.set_dash([])
    c.restore()
_R={}
def room(night=False):
    if night in _R:return _R[night]
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s)
    grad(c,0,0,0,1200,[(0,"#2b2552"),(1,"#5a3f6b")] if night else [(0,"#e9b98a"),(1,"#f6d8ae")]);c.paint()
    col(c,"#3a2748" if night else "#a56a45");c.rectangle(0,1200,W,H);c.fill();col(c,"#2d1d3a" if night else "#8a5437");c.rectangle(0,1200,W,16);c.fill()
    for y in(1330,1480,1660):c.rectangle(0,y,W,5)
    c.fill()
    rr(c,620,430,330,390,14);col(c,"#6b4230");c.fill();c.save();c.rectangle(642,452,286,346);c.clip();grad(c,0,452,0,798,[(0,"#131a45"),(1,"#3b3a7a")] if night else [(0,"#7cc7e8"),(1,"#fdf0c4")]);c.paint()
    col(c,"#fff3c4");circ(c,850,540,38);c.fill();c.restore();col(c,"#6b4230");c.rectangle(778,452,14,346);c.rectangle(642,618,286,14);c.fill()
    col(c,"#6b4230");c.rectangle(110,640,330,18);c.fill()
    for x,h,k in((140,90,"#b8453a"),(180,110,"#35a7a0"),(222,80,"#e0a93e"),(264,100,"#4b6fb5")):col(c,k,.8);c.rectangle(x,640-h,34,h);c.fill()
    col(c,"#cdd8e2",.9);circ(c,380,600,38);c.fill()
    if night:glow(c,420,1040,560,"#ffc76a",.5)
    s.flush();_R[night]=s;return s
def topdown(c):
    grad(c,0,0,0,H,[(0,"#8d5b3e"),(1,"#6d412d")]);c.paint();col(c,"#5c3423",.55)
    for y in range(0,H,240):c.rectangle(0,y,W,7)
    c.fill();glow(c,540,760,820,"#ffd98a",.4)
def bowl(c,x=540,y=760,r=390):
    col(c,"#000000",.25);circ(c,x+14,y+26,r+8);c.fill();col(c,"#9fadba");circ(c,x,y,r);c.fill();col(c,"#eaf0f5");circ(c,x,y,r-14);c.fill();col(c,"#c3cfda");circ(c,x,y,r-42);c.fill()
def lidtop(c,x,y,r=396):
    col(c,"#9fadba");circ(c,x,y,r);c.fill();col(c,"#dfe7ee");circ(c,x,y,r-12);c.fill();c.set_line_width(8);col(c,"#b8c5d1")
    for q in(.78,.5):circ(c,x,y,r*q);c.stroke()
    col(c,"#9fadba");circ(c,x,y,44);c.fill();col(c,"#f4f8fb");circ(c,x-6,y-8,28);c.fill()
def slip(c,x,y,rot,lines,s=1):
    c.save();c.translate(x,y);c.rotate(R(rot));c.scale(s,s);col(c,"#000000",.18);c.rectangle(-212,-112,436,250);c.fill();col(c,"#fff8df");c.rectangle(-220,-122,436,246);c.fill();c.set_line_width(3);col(c,"#9cc3dd",.7)
    for i in range(4):c.move_to(-205,-66+i*56);c.line_to(200,-66+i*56)
    c.stroke()
    for i,l in enumerate(lines):text(c,l,0,(-42+i*94) if len(lines)>1 else 8,88,430,stroke=0,fg="#23386b")
    c.restore()
def note(c,x,y,rot,k="#8fb4a2",n="५०"):
    c.save();c.translate(x,y);c.rotate(R(rot));rr(c,-120,-58,240,116,6);col(c,k);c.fill();c.set_line_width(4);col(c,"#ffffff",.7);rr(c,-108,-46,216,92,4);c.stroke();circ(c,48,0,30);c.stroke();text(c,n,-50,6,62,200,stroke=0,fg="#2c4a40");c.restore()
def coin(c,x,y,r=30):
    col(c,"#a8792a");circ(c,x,y+4,r);c.fill();col(c,"#e8c052");circ(c,x,y,r);c.fill();c.set_line_width(4);col(c,"#c4962f");circ(c,x,y,r*.7);c.stroke()
def dim(c,a):col(c,"#0e0a22",a);c.paint()
def s1(c,t):
    a,b=gs(1);cut=b["t"]-.15
    if t<cut:
        u=t;paint(c,room());dim(c,.35);glow(c,540,900,600,"#ffe2a0",.55);col(c,"#7a4a30");rr(c,120,1130,840,60,16);c.fill();zoom(c,1+.06*u/3,540,900)
        tiffin(c,540,940+3*sin(u*18)*(u<.5),3,75*ease((u-.7)/.5));q=ease((u-1.1)/.4)
        if q>0:
            text(c,"?",540,900-0,10,200,a=0);text(c,"खाली ?".split(),540,560,170,1000,a=q,scale=.7+.3*q,fg="#ffd23f",stroke=14)
    else:
        u=t-cut;paint(c,bg("day"),z=1.35);zoom(c,1+.05*u,540,900)
        n,f=person(c,520,1680,2.35,1,k=ROH,arms=(36,92,44,98),smile=-.7,brow=-.8,eye=1.12,look=(.3,.7),head=6,open_=.25)
        tiffin(c,720,1230,1.25);
        for p,s_ in((n,"skin"),(f,"sk2")):col(c,ROH[s_]);circ(c,p[0]+8,p[1],36);c.fill()
def s2(c,t):
    a,b=gs(2);u=t-ST[2];paint(c,room());q=ease((t-b["t"])/.4)
    shoe(c,560,1275,1.25,hole=True);shoe(c,700,1290,1.25,hole=True)
    e=ease((u-.2)/.35)*(1-q)
    if e>0:
        c.save();c.translate(330,620);c.scale(e,e);col(c,"#ffffff",.96);circ(c,0,0,170);c.fill();circ(c,30,205,24);c.fill();circ(c,24,255,13);c.fill();shoe(c,-10,16,1.65,"#e8483f",new=True);c.restore()
    x=lerp(1250,800,ease((t-b["t"]+.3)/.9))
    if q>0 or x<1240:person(c,x,1290,1.6,-1,PAPA,arms=(16,30,6,14),smile=-.3,brow=-.7,look=(.6,.4),head=8,legs=(8+16*sin(u*8)*(x>805),0,-8-16*sin(u*8)*(x>805),0))
    person(c,330,1290,1.45,-1 if q>.5 else 1,ROH,arms=(38,128,30,120),smile=-.9,brow=.9 if q>.5 else -.5,look=(.4,.5),head=8,eye=.85)
def s3(c,t):
    a,b=gs(3);t2=b["t"]-.1;light=b["t"]+b["d"]*.45
    if t<t2:
        u=t-ST[3];paint(c,bg("day"));r=run(u,1.3);person(c,560+u*130,1280,1.5,1,PAPA,legs=tuple(l*.55 for l in r["legs"]),arms=(20*sin(u*8),24,-20*sin(u*8),14),smile=.1,look=(.5,.2))
        col(c,"#8b5a3a");rr(c,60,1120,300,26,8);c.fill();c.rectangle(84,1146,20,130);c.rectangle(316,1146,20,130);c.fill();tiffin(c,210,1052,1.0);q=.5+.5*sin(u*9);c.set_line_width(8);col(c,"#ffd23f",.4+.6*q);circ(c,210,1030,125+12*q);c.stroke()
    elif t<light:
        u=t-t2;paint(c,bg("day",w=2700),x=-u*430);n,f=person(c,470,1300,1.5,1,ROH,**run(u),arms=(60*sin(u*14),60*sin(u*14)+50,62,98),smile=-.2,open_=.35,brow=-.4,look=(.7,0));tiffin(c,f[0]+20,f[1]+40,.85,rot=10*sin(u*14))
        for i in range(6):q=(u*2.2+i/6)%1;col(c,"#ffffff",.45*(1-q));circ(c,350-q*280,1290-q*40,12+q*24);c.fill()
    else:
        u=t-light;paint(c,bg("day"),z=1.3);zoom(c,1+.04*u,540,900);y=14*sin(u*7);n,f=person(c,500,1640,2.2,1,ROH,arms=(38,92+y*.5,46,98+y*.5),smile=-.3,brow=-.6,look=(.4,.7),head=8)
        tiffin(c,705,1210+y*1.6,1.25)
        for p,s_ in((n,"skin"),(f,"sk2")):col(c,ROH[s_]);circ(c,p[0]+8,p[1],34);c.fill()
        text(c,"?".split(),830,760,190,300,a=ease(u/.3),fg="#ffd23f",stroke=13)
def s4(c,t):
    a,b=gs(4);u=t-ST[4];topdown(c);zoom(c,1+.05*u/6,540,760);bowl(c);q=ease((t-a["t"]-.55)/.5);m=ease((t-b["t"]+.1)/.3);sl=ease((t-b["t"]-1.0)/.4)
    if q<1 or t<b["t"]:dim(c,.25*(1-m))
    if t>=a["t"]+.3:
        for x,y,r,k in((430,640,-24,"#8fb4a2"),(650,650,18,"#b9a3d1"),(480,880,12,"#e0b27e"),(640,870,-14,"#8fb4a2")):note(c,x,y,r,k)
        for x,y in((380,770),(715,770),(560,1000),(440,1000)):coin(c,x,y)
        if m<1:c.save();col(c,"#6f7c89",1-m);circ(c,540,760,349);c.fill();c.restore()
    if sl>0:slip(c,540,lerp(1500,765,sl),lerp(30,-5,sl),["रोहन के","जूते"],1.05)
    if q<1:lidtop(c,540+q*1150,760-q*160)
def tree(c,x,y):
    col(c,"#7a4b32");c.move_to(x-34,y);c.curve_to(x-16,y-200,x-22,y-330,x-40,y-430);c.line_to(x+44,y-430);c.curve_to(x+22,y-330,x+18,y-200,x+40,y);c.close_path();c.fill()
    for dx,dy,r,k in((-120,-500,150,"#2f7d4f"),(120,-520,160,"#2f7d4f"),(0,-640,180,"#3f9a63"),(-60,-520,140,"#4bab70"),(90,-600,120,"#4bab70")):col(c,k);circ(c,x+dx,y+dy,r);c.fill()
def s5(c,t):
    g=gs(5)[0];u=t-ST[5];paint(c,bg("day"));zoom(c,1+.06*u/5,480,1050);tree(c,300,1270);col(c,"#1d4a33",.35);c.save();c.translate(430,1300);c.scale(1,.16);circ(c,0,0,330);c.restore();c.fill()
    d=ease(sin(u*1.5)*1.4)
    n,f=person(c,440,1290,1.6,1,PAPA,**SIT,arms=(lerp(52,64,d),lerp(104,152,d),34,70),smile=.2,brow=-.5,look=(.3,.2),head=-6*d,eye=lerp(1,.3,d))
    col(c,"#d9f1fb",.95);c.save();c.translate(n[0]+8,n[1]-22);c.rotate(-.3*d);poly(c,[(-22,-34),(22,-34),(17,34),(-17,34)]);c.fill();col(c,"#5fb8e0",.8);poly(c,[(-19,-8),(19,-8),(16,31),(-16,31)]);c.fill();c.restore()
    tiffin(c,840,1190,1.3,60)
    for i in range(5):
        q=(u*.6+i*.2)%1;coin(c,840,lerp(640,1080,q*q),26) if q<.96 else None
def s6(c,t):
    a,b=gs(6);cut=b["t"]-.15
    if t<cut:
        u=t-ST[6];paint(c,room(True));zoom(c,1+.05*u/4,420,1050);w=sin(u*6)
        n,f=person(c,380,1300,1.75,1,ROH,**SIT,arms=(48+10*w,100+22*w,52,98),smile=.3,brow=.2,look=(.4,.9),head=12)
        shoe(c,640,1180,1.35,patch=u>1.6,hole=u<=1.6);c.set_line_width(4);col(c,"#ffffff");c.move_to(*n);c.line_to(690,1165);c.stroke();shoe(c,820,1290,1.2,patch=True)
        col(c,"#c0392b");rr(c,900,1090,60,70,10);c.fill();col(c,"#ffdf8a");c.save();c.translate(930,1065);c.scale(.6,1+.12*sin(u*13));circ(c,0,0,26);c.restore();c.fill();glow(c,930,1060,240,"#ffcf6a",.6)
    else:
        u=t-cut;topdown(c);zoom(c,1+.04*u/5,540,760);bowl(c)
        for i,(x,y) in enumerate(((490,700),(590,800))):
            q=ease((u-.2-i*.4)/.35)
            if q>0:
                r=230*(1.5-.5*q);col(c,"#d9a866",q);circ(c,x,y,r);c.fill();col(c,"#efca8c",q);circ(c,x,y,r-10);c.fill();rn=random.Random(i)
                for _ in range(16):
                    an,ra=rn.random()*6.28,rn.random()*r*.8;col(c,"#a86b34",.55*q);circ(c,x+ra*cos(an),y+ra*sin(an),rn.randint(7,20));c.fill()
        q=ease((t-b["t"]-b["d"]*.5)/.4)
        if q>0:slip(c,540,lerp(1500,770,q),lerp(-28,4,q),["पापा","पहले आप"],1.1)
def heart(c,x,y,s,a):
    c.save();c.translate(x,y);c.scale(s,s);c.move_to(0,30);c.curve_to(-50,-5,-30,-42,0,-16);c.curve_to(30,-42,50,-5,0,30);col(c,"#e8483f",a);c.fill();c.restore()
def s7(c,t):
    u=t-ST[7];paint(c,bg("gold"),z=1.35);zoom(c,1+.05*u/5,540,900)
    n,f=person(c,500,1660,2.3,1,PAPA,arms=(38,96,46,100),smile=1,brow=-.5,eye=.0 if 1.4<u<2.6 else .85,look=(.3,.7),head=7,tear=(u*.45)%1 if u>.8 else 0)
    for p,s_ in((n,"skin"),(f,"sk2")):col(c,PAPA[s_]);circ(c,p[0]+4,p[1]+10,36);c.fill()
    slip(c,775,1160,-6,["पापा","पहले आप"],.72)
    for i in range(5):
        q=(u*.35+i*.2)%1;heart(c,760+60*sin(i*2+q*5),900-q*520,.8+.3*(i%3),sin(pi*q))
def s8(c,t):
    g=gs(8)[0];u=t-ST[8];paint(c,bg("dusk",townon=False),z=1.02+.02*u);hill(c,1330,60,260,.9,"#1b1438");r=run(u,.9);l=tuple(q*.4 for q in r["legs"])
    n,_=person(c,430,1295,1.45,1,PAPA,legs=l,arms=(8,10,28,34),smile=.9,look=(.5,.5),head=5);person(c,640,1305,1.02,1,ROH,legs=tuple(-q for q in l),arms=(-34,-30,10,16),smile=1,look=(-.5,-.7),head=-10)
    w=g["text"].replace("।","").replace(",","").split();L=[len(x)+1.5 for x in w];q=(t-g["t"]+.1)/g["d"]*sum(L);rows=[(w[:3],118),(w[3:6],118),(w[6:],118)];i=0;ac=0
    for r_,(ws,sz) in enumerate(rows):
        a=clamp((q-ac)/4);ac+=sum(L[i:i+len(ws)]);i+=len(ws);text(c,ws,540,(330,475,630)[r_]+26*(1-ease(a)),sz,1040,a=ease(a),fg="#ffd23f" if r_==2 else "#ffffff",stroke=11)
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
