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
def s1(c,t):
    a,b=gs(1);cut=b["t"]-.2
    if t<cut:
        q=t/cut;paint(c,bg("dusk"),z=1.06+.05*q)
        y=lerp(120,1235,ease(q*1.12)**1.25);x=600+190*sin(q*8);r=q*560 if q<.89 else 498
        for i in range(1,6):kite(c,600+190*sin((q-.02*i)*8),lerp(120,1235,ease((q-.02*i)*1.12)**1.25),1.5,r-11*i,t,tail=False,a=.09)
        kite(c,x,y,1.55,r,t*2)
        text(c,"९ बार गिरी",540,300,150,1000,scale=lerp(.6,1,ease(t/.3)),a=ease(t/.2),fg="#ffd23f",stroke=13)
    else:
        u=t-cut;paint(c,bg("dusk"),z=1.35+u*.03);zoom(c,1+u*.03,540,900)
        sh=3*sin(u*40)*ease(u)
        n,f=person(c,540,1660,2.35,1,arms=(38,96,46,100),smile=-1,brow=-1,eye=.75,look=(-.1,.9),head=9,tear=(u*.6)%1)
        kite(c,690+sh,1235,1.35,-8+sh*.6,t,torn=1)
        for p,m in((n,-1),(f,1)):
            col(c,BOY["skin"] if m<0 else BOY["sk2"]);circ(c,p[0]+m*2+sh,p[1],36);c.fill()
def s2(c,t):
    a,b=gs(2);cut=b["t"]-.2
    if t<cut:
        u=t-ST[2];paint(c,bg("day"),z=1.02+u*.012)
        col(c,"#8b5a3a");c.rectangle(520,640,26,620);c.rectangle(1010,640,26,620);c.fill();col(c,"#fbe3bd");c.rectangle(546,690,464,430);c.fill();col(c,"#a56a43");c.rectangle(500,1080,560,190);c.fill();col(c,"#8b5a3a");c.rectangle(500,1080,560,24);c.fill()
        cs=[("#e8483f","#ffd23f"),("#35a7a0","#ffffff"),("#7b4fc9","#ff9f43"),("#2f86d6","#ffe08a"),("#ef5f9a","#fff1c9"),("#58b368","#ffd23f")]
        for i,k in enumerate(cs):kite(c,630+(i%3)*150,815+(i//3)*185,.62,5*sin(t*2+i),t,False,k,tail=False)
        for i in range(8):
            col(c,"#e8483f" if i%2 else "#fff6e2");x=490+i*73;c.move_to(x+12,600);c.line_to(x+73+12*(i<7)-6,600);c.line_to(x+73,700);c.new_sub_path() if 0 else None;c.arc(x+36,700,36,0,pi);c.close_path();c.fill()
        e=ease((u-.9)/.5)
        n,f=person(c,270,1270,1.3,1,arms=(lerp(10,-24,e),lerp(14,36,e),10,22),smile=lerp(.5,-.7,e),brow=lerp(.2,-.8,e),look=(.6,lerp(-.5,.7,e)),head=lerp(-6,8,e))
        if e>.4:col(c,"#f3ead6");poly(c,[(n[0]-20,n[1]-8),(n[0]+20,n[1]-8),(n[0]+14,n[1]+52),(n[0]-16,n[1]+46)]);c.fill()
    else:
        u=t-cut;d=EN[2]-cut;q=u/d
        grad(c,0,0,0,H,[(0,"#8d5b3e"),(1,"#6d412d")]);c.paint();col(c,"#5c3423",.55)
        for y in range(0,H,240):c.rectangle(0,y,W,7)
        c.fill();glow(c,560,760,820,"#ffd98a",.38);zoom(c,1+.05*q,540,780)
        r=random.Random(2)
        for i in range(9):
            c.save();c.translate(r.randint(90,990),r.randint(260,1240));c.rotate(r.random()*6);col(c,"#efe2c0");poly(c,[(-26,-14),(24,-20),(16,22)]);c.fill();c.restore()
        # scissors-free: sheet, sticks, patch, tail
        e1=ease(q/.2);k1=ease((q-.25)/.16);k2=ease((q-.42)/.16);tl=ease((q-.62)/.2)
        kite(c,540,lerp(-300,740,e1),3.05,lerp(-40,0,e1),t*.5,sticks=False,tail=tl>.02,a=1)
        if tl<=.98 and tl>.02:pass
        c.set_line_cap(1);c.set_line_width(20);col(c,"#8a5a34")
        if k1>0:o=lerp(-900,0,k1);c.move_to(540+o,344);c.line_to(540+o,1106);c.stroke()
        if k2>0:
            o=lerp(900,0,k2);c.move_to(235+o,710);c.curve_to(388+o,588,692+o,588,845+o,710);c.stroke()
        for m,kk in((-1,k1),(1,k2)):
            lift=60*(1-kk);hx=540+m*(300+lift*3+10*sin(t*6+m));hy=930+20*sin(t*7+m*2)-lift
            c.set_line_width(120);c.set_line_cap(1);col(c,BOY["shirt"]);c.move_to(540+m*560,1500);c.line_to(hx+m*70,hy+130);c.stroke();c.set_line_width(82);col(c,BOY["skin"]);c.move_to(hx+m*70,hy+130);c.line_to(hx,hy);c.stroke();circ(c,hx,hy,50);c.fill()
            c.set_line_width(27)
            for w in(-1,0,1):c.move_to(hx,hy);c.line_to(hx-m*52+w*8,hy-34+w*30);c.stroke()
def field(c,name="day",z=1,x=0):
    paint(c,bg(name),x=x,z=z)
def s3(c,t):
    g=gs(3);t2,t3=g[1]["t"]-.15,g[2]["t"]-.15;field(c)
    house(c,640,900);laugh=t>=t3
    for i,x in enumerate((710,850,985)):
        j=abs(sin(t*9+i*1.3))*(18 if laugh else 0)
        person(c,x,935-j,.62,-1,BL[i],arms=(100,130,90,60) if laugh and i!=1 else ((40,120,60,130) if laugh else (10,20,-8,5)),smile=1,open_=(.4+.6*abs(sin(t*9+i))) if laugh else 0,eye=0 if laugh and i!=2 else 1,head=-8 if laugh else 0,look=(.5,.2))
    parapet(c,640,902)
    if not laugh:
        k=0 if t<t2 else 1;s=(ST[3] if k==0 else t2);d=(t2 if k==0 else t3)-s;q=(t-s)/d;pk=(700,600)[k]
        up=ease(q/.5);dn=clamp((q-.52)/.33)**2;y=lerp(lerp(1150,pk,up),1235,dn);x=lerp(400,520+40*k,up)+30*sin(q*9)*(1-up*.3)
        r=8*sin(t*5)+(dn*(200 if k==0 else -210))
        n,f=person(c,220,1275,1.12,1,arms=(100,140,80,120) if dn==0 else (30,50,20,40),smile=.9 if dn==0 else -.6,brow=0 if dn==0 else -.7,head=-14*up*(1-dn)+6*dn,look=(.5,-.8 if dn==0 else .4),bob=-6*abs(sin(t*8))*(dn==0))
        string(c,n,(x,y),50*(dn+.4));kite(c,x,y,.95,r,t*2)
        badge(c,"कोशिश १" if k==0 else "कोशिश २",t-s)
    else:
        u=t-t3;person(c,220,1275,1.12,1,arms=(6,10,-4,4),smile=-.8,brow=-.8,look=(0,.9),head=12);kite(c,470,1240,.95,-205,.3)
        for i in range(3):
            q=(u*.55+i*.33)%1;text(c,"हा हा",760+i*110,760-q*230,66+i*8,500,a=(1-q)*ease(q/.15),fg="#ffffff",stroke=7)
def s4(c,t):
    a,b=gs(4);u=t-ST[4];z=1+.09*ease(u/(EN[4]-ST[4]));paint(c,bg("dusk"),z=1+.03*u/5);zoom(c,z*1.0,430,1000)
    kite(c,790,1215,1.15,68,.4,torn=1);string(c,(480,1230),(760,1220),25,.6)
    say=t>b["t"]
    person(c,400,1290,1.75,1,**SIT,arms=(34,72,42,70),smile=-1,brow=-1,eye=.7 if u<2.2 else (.0 if say and sin(u*2)>.3 else .6),look=(.2,1),head=14+2*sin(t*3)*say,tear=(u*.55)%1 if u>1 else 0,open_=(.35*abs(sin(t*11))) if b["t"]<t<b["t"]+b["d"] else 0,lean=6)
    badge(c,"कोशिश ९",u,y=330)
    if u<.5:col(c,"#0e0a22",1-u/.5);c.paint()
def s5(c,t):
    a,b,d=gs(5);u=t-ST[5];paint(c,bg("dusk"));e=clamp(u/1.5);sit=ease((u-1.4)/.5)
    third=t>=d["t"]-.1;v=t-d["t"]
    if third:
        for i in range(9):
            q=clamp((v-.1-i*.24)/.45)
            if q<=0:continue
            x=130+i*102;y=850-i*60;c.save();c.set_line_width(6);c.set_line_cap(1);c.set_dash([4,15]);col(c,"#ffe08a",.85);c.move_to(x,1130);c.line_to(x,lerp(1130,y+50,ease(q)));c.stroke();c.restore()
            kite(c,x,lerp(1130,y,ease(q)),.4+.035*i,6*sin(t*2+i),t+i,tail=False,a=.55+.45*(i==8))
            if q>.6:text(c,"०१२३४५६७८९"[i+1],x,y-84-i*4,58,200,a=(q-.6)/.4,fg="#ffd23f" if i==8 else "#ffffff",stroke=7)
    hope=ease((v-1.2)/1) if third else 0
    sc=1.18;yb=1300
    person(c,310,yb,sc,1,**SIT,arms=(34,72,42,70),smile=lerp(-.8,.4,hope),brow=lerp(-.9,.2,hope),look=(.6,lerp(.7,-.9,hope)) if u>1.2 else (.2,1),head=lerp(12,-14,hope),tear=((u*.5)%1) if u<3 else 0)
    x=lerp(1220,700,ease(e));tk=(b["t"]+.7<t<b["t"]+b["d"]) or (third and v<d["d"])
    if sit<=0:
        r=run(u,1.1);person(c,x,yb,1.35,-1,DADA,legs=tuple(l*.45 for l in r["legs"]),arms=(14*sin(u*7),20,-14*sin(u*7),10),smile=.4,look=(.2,.3))
    else:
        L=SIT["legs"];lg=tuple(lerp(o,n,sit) for o,n in zip((8,0,-8,0),L))
        ar=(lerp(12,132,ease(v/.5)),lerp(20,140,ease(v/.5)),40,100) if third else (62+8*sin(t*4)*tk,100+16*sin(t*4)*tk,46,104)
        person(c,x,yb,1.35,-1,DADA,hip=lerp(130,36,sit),legs=lg,arms=ar,smile=.7,open_=(.15+.45*abs(sin(t*10)))*tk,look=(.5,-.8 if third else .2),head=-10*ease(v) if third else 3*sin(t*2.4),eye=0 if (t%3.1)<.12 else 1)
def s6(c,t):
    a,b=gs(6);cut=b["t"]-.15;u=t-ST[6]
    if t<cut:
        paint(c,bg("gold"),z=1.4+u*.03);zoom(c,1+.04*u,540,900);w=ease(u/.35)*(1-ease((u-1.15)/.35));k=ease((u-1.3)/.4)
        n,f=person(c,520,1680,2.4,1,arms=(lerp(lerp(20,62,w),62,k),lerp(lerp(30,172,w),112,k),lerp(20,50,k),lerp(30,104,k)),smile=lerp(-.4,.8,k),brow=lerp(-.6,.45,k),eye=lerp(1,.0,w) if w<.95 else 0,look=(.5,-.3*k),tear=.3 if u<.5 else 0,head=-4*k)
        if k>.1:
            string(c,(f[0],f[1]),(1100,700),40,k,"#fff6d8");col(c,"#e8483f");c.save();c.translate(*f);rr(c,-30,-46,60,92,16);c.fill();c.restore();col(c,"#ffe9a8");c.rectangle(f[0]-30,f[1]-26,60,52);c.fill();col(c,BOY["skin"]);circ(c,n[0],n[1],36);c.fill()
    else:
        v=t-cut;d=EN[6]-cut;s=bg("gold",w=2700,sunfix=1) if 0 else bg("gold",w=2700);paint(c,s,x=-v*430)
        # dust + speed lines
        for i in range(7):
            q=(v*2.2+i/7)%1;col(c,"#fff3cf",.5*(1-q));circ(c,360-q*300,1290-q*46-(i%3)*10,12+q*26);c.fill()
        c.set_line_width(6);c.set_line_cap(1)
        for i in range(9):
            q=(v*1.7+i*.37)%1;y=430+i*88;col(c,"#ffffff",.35);c.move_to(1200-q*1500,y);c.line_to(1360-q*1500,y);c.stroke()
        bx=470+40*sin(v);n,f=person(c,bx,1300,1.45,1,**run(v),arms=(-150,-165,60*sin(v*14),60*sin(v*14)+60),smile=.9,open_=.3,brow=.5,look=(.6,-.1))
        kx,ky=190-20*sin(v*3),lerp(930,560,ease(v/d));string(c,n,(kx,ky),30);kite(c,kx,ky,1.05,-22+10*sin(v*9),t*3)
        if v<.15:col(c,"#ffffff",.6*(1-v/.15));c.paint()
def rays(c,x,y,t,a):
    c.save();c.translate(x,y);c.rotate(t*.12)
    for i in range(14):
        c.rotate(2*pi/14);c.move_to(0,0);c.line_to(-130,-1500);c.line_to(130,-1500);c.close_path()
    col(c,"#fff6cf",a);c.fill();c.restore()
def s7(c,t):
    a,b=gs(7);u=t-ST[7];p=ease((u-.5)/2.4);cam=p*620
    grad(c,0,-900+cam,0,1920+cam*.9,[(0,"#1766ad"),(.45,"#5db9e4"),(.72,"#ffe09a"),(1,"#ffb45e")]);c.paint()
    rays(c,540,lerp(1500,720,p),t,.16*p)
    paint(c,s7bg(),y=cam)
    for i,(x,y,s) in enumerate(((180,300,1),(860,120,1.3),(560,-120,.9),(120,-380,1.2))):cloud(c,(x+u*22)%1300-80,y+cam*.8,s,"#ffffff",.75)
    ck=[(190,1000,.6,("#e8483f","#ffd23f")),(880,1090,.68,("#35a7a0","#ffffff")),(330,1180,.5,("#7b4fc9","#ff9f43")),(960,890,.52,("#2f86d6","#ffe08a")),(700,1230,.55,("#ef5f9a","#fff1c9"))]
    for i,(x,y,s,k) in enumerate(ck):
        yy=lerp(y-560,y,p)+14*sin(t*2+i);xx=x+16*sin(t*1.3+i*2);string(c,(xx,yy),(xx+(540-x)*.4,2000),0,.35);kite(c,xx,yy,s,10*sin(t*2.2+i),t+i,False,k)
    ky=lerp(1080,640,ease((u-.3)/2.2))+12*sin(t*2.4);kx=540+18*sin(t*1.7);s=lerp(1,1.85,p)
    glow(c,kx,ky,420,"#fff3bf",.75*p);string(c,(kx,ky),(430,2000),0,.85);kite(c,kx,ky,s,9*sin(t*2),t*2)
    c.set_line_width(7);c.set_line_cap(1)
    for i in range(7):
        q=(u*.75+i*.29)%1;y=380+i*140;col(c,"#ffffff",.6*sin(pi*q));x=-300+q*1500;c.move_to(x,y);c.curve_to(x+110,y-34,x+190,y+34,x+300,y);c.stroke()
_s7=[]
def s7bg():
    if not _s7:
        s=C.ImageSurface(C.FORMAT_ARGB32,W,H);c=C.Context(s);p=PAL["gold"];hill(c,1100,45,190,.6,p["h"][0]);town(c,1180,*p["town"]);hill(c,1195,18,230,2,p["h"][1]);hill(c,1238,10,310,4,p["h"][2]);n,f=person(c,400,1275,.95,1,arms=(110,140,95,130),smile=1,head=-14,look=(.3,-.9));_s7.append(s)
    return _s7[0]
def s8(c,t):
    g=gs(8)[0];u=t-ST[8];paint(c,bg("dusk",townon=False),z=1.02+.02*u)
    hill(c,1330,60,260,.9,"#1b1438")
    D=lambda k:{**k,**{q:"#1b1438" for q in("shirt","sh2","pants","skin","sk2","hair","shoe")}}
    n,f=person(c,560,1290,.95,1,arms=(110,140,95,130),head=-14,smile=1,look=(.3,-.8))
    person(c,410,1290,1.1,1,DADA,arms=(10,16,70,60),smile=1,look=(.4,-.7),head=-10)
    kx,ky=870+14*sin(t),215+10*sin(t*2);string(c,n,(kx,ky),60);kite(c,kx,ky,.8,12+6*sin(t*2),t*2)
    w=g["text"].replace("।","").replace(",","").split();L=[len(x)+1.5 for x in w];q=(t-g["t"]+.1)/g["d"]*sum(L)
    rows=[(w[:5],112),(w[5:9],96),(w[9:],124)];i=0;ac=0
    for r,(ws,sz) in enumerate(rows):
        a=clamp((q-ac)/4);ac+=sum(L[i:i+len(ws)]);i+=len(ws)
        text(c,ws,540,(455,597,740)[r]+26*(1-ease(a)),sz,1040,a=ease(a),fg="#ffd23f" if r==2 else "#ffffff",stroke=11)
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
