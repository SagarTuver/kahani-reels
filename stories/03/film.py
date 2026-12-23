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

def rays(c,x,y,t,a):
    c.save();c.translate(x,y);c.rotate(t*.12)
    for i in range(14):
        c.rotate(2*pi/14);c.move_to(0,0);c.line_to(-130,-1500);c.line_to(130,-1500);c.close_path()
    col(c,"#fff6cf",a);c.fill();c.restore()
ARJ=dict(BOY,shirt="#e8483f",sh2="#c4362f",pants="#27365e",stripe="#ffffff")
MOH=dict(BOY,shirt="#2fa36b",sh2="#238254",pants="#27365e",stripe="#ffd166",skin="#b97c54",sk2="#a56b46",hair="#1c1512")
K1=dict(BOY,shirt="#3f8fd2",sh2="#2f74b0",pants="#27365e",stripe="#ffffff")
K2=dict(BOY,shirt="#f2b632",sh2="#cf9620",pants="#27365e",stripe="#ffffff",braid=True,skin="#d49a6c",sk2="#bf8558")
K3=dict(BOY,shirt="#b765c0",sh2="#934c9c",pants="#27365e",stripe="#ffffff",hair="#1c1512")
K4=dict(BOY,shirt="#38b2ac",sh2="#2a8f8a",pants="#27365e",stripe="#ffffff",braid=True)
SIR=dict(BOY,shirt="#dfe8f2",sh2="#bccadb",pants="#4a4038",stripe="#dfe8f2",mus=True,hair="#3a3234")
_G={}
def ground(name="day",w=W,school=True):
    q=(name,w,school)
    if q in _G:return _G[q]
    s=C.ImageSurface(C.FORMAT_RGB24,w,H);c=C.Context(s);c.set_source_surface(backdrop(name,w=w,townon=False));c.paint()
    if school:
        for x0 in range(60,w,1500):
            col(c,"#f3dfb8" if name!="dusk" else "#5a3f74");c.rectangle(x0,820,900,370);c.fill();col(c,"#b8553f" if name!="dusk" else "#432e5e");c.rectangle(x0-20,790,940,40);c.fill();poly(c,[(x0+330,792),(x0+450,690),(x0+570,792)]);c.fill()
            col(c,"#fff6dd");circ(c,x0+450,756,22);c.fill()
            for i in range(6):
                for y in(870,1010):
                    if y==1010 and i in(2,3):continue
                    col(c,"#5b8fb0" if name!="dusk" else "#ffcf70");rr(c,x0+50+i*142,y,86,90,8);c.fill();col(c,"#ffffff",.7);c.rectangle(x0+91+i*142,y,5,90);c.fill()
            col(c,"#7a4b3a");rr(c,x0+345,1010,210,180,8);c.fill()
    g=C.LinearGradient(0,1180,0,1500);k=("#c9704a","#a9563a") if name!="dusk" else ("#6b3b52","#4a2a44")
    g.add_color_stop_rgba(0,*rgb(k[0]));g.add_color_stop_rgba(1,*rgb(k[1]));c.set_source(g);c.rectangle(0,1185,w,H);c.fill()
    col(c,"#ffffff",.75)
    for y,h in((1190,6),(1245,7),(1335,9),(1480,11),(1690,14)):c.rectangle(0,y,w,h)
    c.fill();s.flush();_G[q]=s;return s
def bunting(c,y=560,x=0):
    c.set_line_width(4);col(c,"#ffffff",.8);c.move_to(-20,y);c.curve_to(300,y+90,780,y+90,1100,y);c.stroke()
    for i in range(12):
        q=(i+.5)/12;px=-20+1120*q;py=y+90*4*q*(1-q)*.75;col(c,("#e8483f","#ffd23f","#35a7a0","#ffffff")[i%4]);poly(c,[(px-26,py),(px+26,py),(px,py+50)]);c.fill()
def dust(c,x,y,t,s=1):
    for i in range(6):q=(t*2.2+i/6)%1;col(c,"#f5d9bd",.5*(1-q));circ(c,x-q*230*s,y-q*40*s,(10+q*22)*s);c.fill()
def runner(c,x,y,s,k,t,f=2.3,amp=1,face=1,**kw):
    r=run(t,f);w=sin(t*2*pi*f);d=dict(legs=tuple(v*amp for v in r["legs"]),bob=r["bob"]*amp,lean=11*amp,arms=(-55*w*amp,-55*w*amp+70,55*w*amp,55*w*amp+70));d.update(kw);return person(c,x,y,s,face,k,**d)
def mohan(c,x,y,s,t,face=1,hold=False,**kw):
    f=1.25;w=sin(t*2*pi*f);l=(26*w,26*w-10-12*max(0,cos(t*2*pi*f)),-20*w,-20*w-6);d=dict(legs=l,bob=-7*abs(w),lean=7,arms=(22+16*w,34+16*w,-18*w,20),smile=.4,brow=-.05,look=(.5,0));d.update(kw)
    # crutch behind the near arm
    a1,a2=d["arms"][0],d["arms"][1];hx=x+face*s*(-22+54*sin(R(a1))+52*sin(R(a2))+16);hy=y+s*(-130-116+54*cos(R(a1))+52*cos(R(a2)))
    fx=hx+face*s*14
    c.set_line_cap(1);c.set_line_width(11*s);col(c,"#c08a4e");c.move_to(hx-face*26*s,hy-74*s);c.line_to(fx,y+2*s);c.stroke();c.set_line_width(20*s);col(c,"#5b3b2a");c.move_to(hx-face*46*s,hy-78*s);c.line_to(hx-face*4*s,hy-72*s);c.stroke();c.set_line_width(16*s);c.move_to(fx,y-8*s);c.line_to(fx,y+6*s);c.stroke()
    return person(c,x,y,s,face,MOH,**d)
def s1(c,t):
    u=t;paint(c,ground("day",2700),x=-u*170);bunting(c,250)
    for i,(k,x) in enumerate(((K1,760),(K2,900),(K3,1040))):runner(c,x+u*55,1250+i*10,.92,k,t+i*.13,2.3,smile=.9,look=(.6,0))
    look=ease((u-1.4)/.3);runner(c,330,1345,1.5,ARJ,t,1.5,.6,smile=.35,brow=.1,look=(lerp(.5,-.9,look),.1),head=lerp(0,-6,look));dust(c,240,1330,t,.8)
    text(c,"जानबूझकर हारा?".split(),540,500,158,1000,fg="#ffd23f",stroke=14,scale=1+.02*sin(t*3))
def s2(c,t):
    u=t-ST[2];paint(c,ground("gold",2700),x=-(u*620)%1500*-1 if 0 else -((u*620)%1500))
    c.set_line_width(7);c.set_line_cap(1)
    for i in range(12):q=(u*2.3+i*.37)%1;y=330+i*78;col(c,"#ffffff",.5);c.move_to(1200-q*1700,y);c.line_to(1420-q*1700,y);c.stroke()
    dust(c,360,1345,t*1.4,1.5)
    for i in range(1,4):runner(c,500-i*70,1350,1.75,dict(ARJ),t-.03*i,3,1.05,smile=.8) if 0 else None
    runner(c,520+30*sin(u*2),1350,1.8,ARJ,t,3,1.08,smile=.7,brow=.45,look=(.7,0))
    badge(c,"सबसे तेज़",u,y=400)
def s3(c,t):
    u=t-ST[3];q=ease((u-1.5)/.5);paint(c,ground("day"),z=1.1);zoom(c,1+.10*q,540,1000)
    for i,(k,x,s,f) in enumerate(((K1,150,1.05,1),(K3,930,1.05,-1),(K2,310,.9,1),(K4,790,.9,-1))):
        j=abs(sin(t*9+i*1.4))*16;person(c,x,1270-j+(i<2)*20,s,f,k,arms=(96,120,70,96) if i%2==0 else (44,128,60,130),smile=1,open_=.4+.6*abs(sin(t*9+i)),eye=0 if i%2 else 1,head=-7)
    for i in range(4):
        p=(u*.6+i*.25)%1;text(c,"हा हा",190+i*235,800-p*220,72,500,a=(1-p)*ease(p/.15)*(1-.6*q),stroke=7)
    person(c,540,1345,1.5,1,ARJ,arms=(6,10,-4,4),smile=lerp(-.3,.35,q),brow=-.4,eye=1 if u<1.7 else 0 if (u%2.2)<1.95 else 1,look=(0,.8),head=9)
def s4(c,t):
    g=gs(4)[0];u=t-ST[4];paint(c,ground("dusk"),z=1.08+.02*u);tk=t>g["t"]+g["d"]*.42 and t<g["t"]+g["d"]
    person(c,330,1345,1.4,1,ARJ,arms=(8,14,-6,4),smile=-.1,brow=-.3,look=(.6,-.7),head=-8)
    e=ease(u/.5);x=lerp(1200,760,e);w=sin(u*9)*(1-e);person(c,x,1350,1.85,-1,SIR,legs=(20*w,8*w,-20*w,-8*w),arms=(lerp(14,66,e)+8*sin(t*5)*tk,lerp(20,104,e)+14*sin(t*5)*tk,-6,10),smile=.1,open_=(.15+.5*abs(sin(t*10)))*tk,brow=-.35,look=(.5,.6),head=6)
    if t>g["t"]+g["d"]*.55:text(c,["?"],545,700,200,300,a=ease((t-g["t"]-g["d"]*.55)/.25),fg="#ffd23f",stroke=14)
def s5(c,t):
    a,b=gs(5);cut=b["t"]-.12
    if t<cut:
        u=t-ST[5];q=u/.55;paint(c,ground("dusk"),z=1.35);zoom(c,1+.05*u,540,900)
        sc=max(.12,abs(cos(pi*clamp(q))));f=1 if q<.5 else -1;c.translate(540,0);c.scale(sc,1);c.translate(-540,0)
        person(c,540,1680,2.4,f,ARJ,arms=(8,14,-6,6),smile=.35,brow=-.4,look=(.7,.2),head=-3)
    else:
        u=t-cut;paint(c,ground("gold",2700,False),x=-u*90,z=1.12+.05*u);mohan(c,470+u*10,1345,1.75,t,smile=.45,brow=.1);dust(c,400,1340,t*.6,.6)
        for i in range(2):
            q=(u*.9+i*.5)%1;col(c,"#8fdcff",.8*(1-q));circ(c,425-q*30,830+q*90,8);c.fill()
def s6(c,t):
    g=gs(6)[0];u=t-ST[6];d=EN[6]-ST[6];paint(c,ground("dusk",2700,False),x=-u*110)
    for i,k in enumerate((K1,K2,K3)):
        x=800+i*110+u*150;runner(c,x,1236,.62,k,t+i*.2,2.2) if x<1250 else None
    q=ease((u-1.7)/1.7);near=q>.96
    mohan(c,340,1350,1.5,t,smile=lerp(.0,.9,ease((q-.6)/.4)),brow=lerp(-.35,-.05,q),look=(.7,-.1))
    x=lerp(1010,680,q);amp=lerp(1,.5,q);runner(c,x,1350,1.5,ARJ,t,lerp(2.3,1.25,q) if 0 else 1.5,amp,face=1 if q<.02 or near else 1,look=(-.9 if .02<q<.98 or near else .6,.05),smile=lerp(.1,.95,q),head=-4,brow=.0)
    if near:heart(c,520,880-30*sin(u*3),1.1,ease((q-.96)/.04)*.95)
def heart(c,x,y,s,a):
    c.save();c.translate(x,y);c.scale(s,s);c.move_to(0,30);c.curve_to(-50,-5,-30,-42,0,-16);c.curve_to(30,-42,50,-5,0,30);col(c,"#e8483f",a);c.fill();c.restore()
def s7(c,t):
    a,b=gs(7);cut=b["t"]-.15
    if t<cut:
        u=t-ST[7];st=ease((u-.9)/.5);paint(c,ground("day",2700),x=-lerp(u*260,300,st));bunting(c,420)
        for i,(k,x) in enumerate(((K1,960),(K2,800),(K3,630),(K4,470))):
            amp=1-st;f=1 if st<.5 else -1;runner(c,x,1262+i*18,1.15,k,t+i*.17,2.1,max(.02,amp),face=f,smile=.8,look=(.6,0)) if st<.97 else person(c,x,1262+i*18,1.15,-1,k,arms=(10,16,-8,6) if i%2 else (112,142,-8,6),smile=1,look=(.6,.1))
        if st>.5:mohan(c,lerp(-160,150,ease((u-1.2)/1.1)),1360,1.35,t,smile=.8);person(c,lerp(-330,-20,ease((u-1.2)/1.1)),1365,1.35,1,ARJ,arms=(10,20,-8,8),smile=.9)
    else:
        u=t-cut;paint(c,ground("gold"),z=1.05);rays(c,540,900,t,.14);bunting(c,470);p=ease(u/1.7)
        col(c,"#7a4b32");c.rectangle(40,760,18,590);c.rectangle(1022,760,18,590);c.fill()
        L=((K1,140),(K2,335),(ARJ,745),(K3,925));y=lerp(1310,1375,p);s=lerp(1.02,1.3,p)
        for i,(k,x) in enumerate(L):
            xx=540+(x-540)*lerp(.92,1.02,p);runner(c,xx,y-10-(i%2)*14,s,k,t+i*.21,1.5,.4,arms=(-60,-58,60,58) if u<1.7 else (-104,-140,104,140),smile=1,open_=.6,look=(0,0),lean=0)
        mohan(c,540,y+6,s*1.08,t,smile=1,open_=.5,look=(0,-.1),lean=0,brow=-.1)
        rb=clamp((u-1.2)/.35)
        if rb<1:col(c,"#ffffff",1-rb);c.rectangle(58,1120+rb*120,964,26);c.fill();col(c,"#e8483f",1-rb);[c.rectangle(58+i*80,1120+rb*120,40,26) for i in range(12)];c.fill()
        if u>1.2:
            rn=random.Random(5)
            for i in range(90):
                x0,v,ph,cc=rn.random()*1080,rn.uniform(260,620),rn.random()*6,rn.choice(("#e8483f","#ffd23f","#35a7a0","#ffffff","#b765c0"));yy=-60-rn.random()*500+v*(u-1.2)*1.7
                if -40<yy<1500:c.save();c.translate(x0+24*sin(u*3+ph),yy);c.rotate(u*4+ph);col(c,cc);c.rectangle(-11,-6,22,12);c.fill();c.restore()
def s8(c,t):
    g=gs(8)[0];u=t-ST[8];paint(c,bg("dusk",townon=False),z=1.02+.02*u);hill(c,1330,60,260,.9,"#1b1438")
    mohan(c,420,1300,1.2,t,smile=.9,look=(.6,-.1));runner(c,640,1306,1.25,ARJ,t,1.25,.4,smile=.9,look=(-.7,0),arms=(10,18,-30,-20))
    w=g["text"].replace("।","").replace(",","").split();L=[len(x)+1.5 for x in w];q=(t-g["t"]+.1)/g["d"]*sum(L);rows=[(w[:4],122),(w[4:6],112),(w[6:],140)];i=0;ac=0
    for r_,(ws,sz) in enumerate(rows):
        a=clamp((q-ac)/4);ac+=sum(L[i:i+len(ws)]);i+=len(ws);text(c,ws,540,(350,500,665)[r_]+26*(1-ease(a)),sz,1040,a=ease(a),fg="#ffd23f" if r_==2 else "#ffffff",stroke=11)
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
