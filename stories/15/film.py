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
# ---- story 15: मुर्गा चुप क्यों? (white rooster who will not crow, turquoise alarm clock; tired father asleep, his daughter feeds the cow)
INK="#22161c"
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
def lines(c,x,y,r0,t,k="#ffffff",a=.35,n=18):
    col(c,k,a);r=random.Random(int(t*12))
    for i in range(n):
        q=2*pi*i/n+r.uniform(-.06,.06);d=.035;R0=r0+r.uniform(0,90);poly(c,[(x+R0*cos(q),y+R0*sin(q)),(x+1500*cos(q-d),y+1500*sin(q-d)),(x+1500*cos(q+d),y+1500*sin(q+d))]);c.fill()
def feather(c,x,y,a,l,w,k):
    c.save();c.translate(x,y);c.rotate(a);c.new_path();c.move_to(0,0);c.curve_to(-w,-l*.4,-w,-l*.9,0,-l);c.curve_to(w,-l*.9,w,-l*.4,0,0);c.close_path();col(c,INK);c.set_line_width(18);c.set_line_join(1);c.stroke_preserve();col(c,k);c.fill();c.restore()
def wing(c,sx,sy,hx,hy,k="#fff6e6",w=54):
    """white wing from shoulder to hand, three feather fingers at the tip"""
    a=math.atan2(hy-sy,hx-sx);c.set_line_cap(1);bx,by=(sx+hx)/2-40*sin(a),(sy+hy)/2+abs(40*cos(a))+20
    b=math.atan2(hy-by,hx-bx)
    for o,q in((20,INK),(0,k)):
        c.set_line_width(w+o);col(c,q);c.move_to(sx,sy);c.curve_to(bx,by,bx,by,hx,hy);c.stroke()
        for d in(-.6,0,.6):c.set_line_width(26+o);c.move_to(hx,hy);c.line_to(hx+62*cos(b+d),hy+62*sin(b+d));c.stroke()
def beak(c,x,y,s,talk):
    o=78*talk;c.save();c.translate(x,y);c.scale(s,s);c.set_line_join(1)
    if talk>.06:
        poly(c,[(-40,4),(40,4),(0,36+o)]);col(c,INK);c.set_line_width(14);c.stroke_preserve();col(c,"#d9731a");c.fill();poly(c,[(-22,8),(22,8),(0,18+o*.7)]);col(c,"#7a1d2a");c.fill()
    c.new_path();c.move_to(-50,2);c.curve_to(-30,-40,30,-40,50,2);c.curve_to(20,14,10,24,0,38);c.curve_to(-10,24,-20,14,-50,2);c.close_path();col(c,INK);c.set_line_width(14);c.stroke_preserve();col(c,"#ffab2e");c.fill();c.restore()
def rooster(c,x,y,s,t,hands=None,rot=0,flip=1,talk=0,step=0,fluff=0,**f):
    """white rooster with an indigo scarf, origin = feet, about 720 high"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);f.setdefault("mood",0)
    c.save();c.scale(flip,1)
    for i,(a,l,k) in enumerate(((-1.75,250,"#e2572b"),(-1.35,300,"#1f8a7a"),(-.98,320,"#27408f"),(-.62,290,"#1f8a7a"),(-.3,230,"#f0a326"))):feather(c,-120,-210,a+.05*sin(t*5+i),l,52,k)
    c.restore()
    c.set_line_cap(1)
    for m in(-1,1):
        up=abs(sin(t*10+m))*26*step
        for o,k in((16,INK),(0,"#ffab2e")):
            c.set_line_width(20+o);col(c,k);c.move_to(m*62,-80);c.line_to(m*62,-12-up)
            for d in(-44,0,44):c.move_to(m*62,-14-up);c.line_to(m*62+d,-2-up)
            c.stroke()
    w=196+fluff*40;col(c,INK);ell(c,0,-222,w,182);c.fill();col(c,"#fff6e6");ell(c,0,-224,w-12,170);c.fill();col(c,"#ecd9bd")
    for i,(a,b) in enumerate(((-90,-150),(0,-130),(90,-150),(-45,-195),(45,-195))):c.new_sub_path();c.arc(a,b,30,.15*pi,.85*pi);c.set_line_width(8);c.stroke()
    # head
    for i,(a,r) in enumerate(((-66,46),(0,62),(66,46))):col(c,INK);circ(c,a,-610-(18 if i==1 else 0),r+11);c.fill()
    for i,(a,r) in enumerate(((-66,46),(0,62),(66,46))):col(c,"#e8303a");circ(c,a,-610-(18 if i==1 else 0),r);c.fill()
    col(c,INK);ell(c,0,-470,162,160);c.fill();col(c,"#fff6e6");ell(c,0,-470,150,148);c.fill()
    col(c,INK);rr(c,-150,-366,300,72,34);c.fill();col(c,"#3b3fa8");rr(c,-140,-357,280,54,26);c.fill();col(c,"#ffffff")
    for i in range(8):circ(c,-112+i*32,-330,6);c.fill()
    for m in(-1,1):col(c,INK);ell(c,m*24,-372,26,40);c.fill();col(c,"#e8303a");ell(c,m*24,-374,16,30);c.fill()
    for m in(-1,1):ell(c,m*112,-430,22,14);col(c,"#ff9a8a",.7);c.fill()
    face(c,0,-490,1.15,gap=54,**dict(f,mood=0));
    beak(c,0,-418,1.12,talk)
    if hands:
        for (sx,sy),h in zip(((-165,-280),(165,-280)),hands):
            if h:wing(c,sx,sy,*h)
            else:col(c,INK);ell(c,sx,-215,52,108);c.fill();col(c,"#fff6e6");ell(c,sx,-217,41,97);c.fill()
    c.restore()
TEAL="#17b3a6"
def clock(c,x,y,s,t,ring=0,hands=None,rot=0,talk=0,hour=5,**f):
    """turquoise twin-bell alarm clock, the dial is her face; origin = feet, about 600 high"""
    c.save();c.translate(x+ring*9*sin(t*70),y);c.rotate(rot+ring*.05*sin(t*55));c.scale(s,s);c.set_line_cap(1)
    for m in(-1,1):
        c.set_line_width(44);col(c,INK);c.move_to(m*120,-90);c.line_to(m*165,-18);c.stroke();c.set_line_width(26);col(c,"#f4b32c");c.move_to(m*120,-90);c.line_to(m*165,-18);c.stroke()
    if hands:
        for (sx,sy),h in zip(((-205,-230),(205,-230)),hands):noodle(c,sx,sy,(sx+h[0])/2+(30 if sx>0 else -30),(sy+h[1])/2+40,h[0],h[1],TEAL,22)
    c.set_line_width(22);col(c,INK);c.move_to(0,-440);c.line_to(0,-545);c.stroke()
    hx=ring*46*sin(t*60);c.set_line_width(20);c.move_to(0,-530);c.line_to(hx,-560);c.stroke();col(c,INK);circ(c,hx,-566,28);c.fill();col(c,"#f4b32c");circ(c,hx,-566,18);c.fill()
    for m in(-1,1):
        c.save();c.translate(m*128,-462);c.rotate(m*.5);col(c,INK);c.new_sub_path();c.arc(0,0,94,pi,2*pi);c.close_path();c.set_line_width(22);c.set_line_join(1);c.stroke_preserve();col(c,"#f4b32c");c.fill();col(c,"#ffe39a");c.save();c.rotate(-.5);ell(c,-28,-50,22,12);c.fill();c.restore();c.restore()
    col(c,INK);circ(c,0,-245,236);c.fill();col(c,TEAL);circ(c,0,-245,224);c.fill();col(c,"#0e857c");circ(c,0,-245,190);c.fill();col(c,"#fffdf2");circ(c,0,-245,180);c.fill()
    for i in range(12):
        a=i*pi/6;h=i==hour;c.set_line_width(20 if h else 10);col(c,"#e8303a" if h else "#8aa3a0");c.move_to(150*sin(a),-245-150*cos(a));c.line_to(168*sin(a),-245-168*cos(a));c.stroke()
    for m in(-1,1):ell(c,m*106,-208,20,13);col(c,"#ff9aa8",.75);c.fill()
    face(c,0,-270,1.2,gap=50,talk=talk,**f);c.restore()
def cow(c,x,y,s,t,chew=0,**f):
    """front view of a cow's head and chest, origin = ground"""
    c.save();c.translate(x,y);c.scale(s,s)
    col(c,INK);ell(c,60,-250,262,230);c.fill();col(c,"#f6e7cf");ell(c,60,-250,250,218);c.fill();col(c,"#a9623a");ell(c,175,-320,98,90);c.fill()
    c.translate(0,-430+6*sin(t*3))
    for m in(-1,1):
        c.set_line_cap(1)
        for w,k in((46,INK),(28,"#d8cbb5")):c.set_line_width(w);col(c,k);c.move_to(m*90,-150);c.curve_to(m*170,-190,m*175,-250,m*130,-300);c.stroke()
        c.save();c.translate(m*195,-90);c.rotate(m*(.25+.12*sin(t*6)));col(c,INK);ell(c,0,0,92,46);c.fill();col(c,"#a9623a");ell(c,0,0,80,35);c.fill();c.restore()
    col(c,INK);ell(c,0,-40,162,190);c.fill();col(c,"#f6e7cf");ell(c,0,-40,150,178);c.fill();col(c,"#a9623a");ell(c,-78,-80,66,84);c.fill()
    face(c,0,-60,1.1,gap=66,**dict(f,talk=0))
    d=10*sin(t*12)*chew;col(c,INK);ell(c,d,84,136,92);c.fill();col(c,"#f2a9a0");ell(c,d,82,124,80);c.fill();col(c,"#7a3540")
    for m in(-1,1):ell(c,m*48+d,62,15,20);c.fill()
    c.set_line_width(9);c.move_to(-48+d,112);c.curve_to(-20+d,130,20+d,130,48+d,112);c.stroke();c.restore()
BABA=dict(shirt="#efe6d2",sh2="#d6c8a8",pants="#8c8f9c",skin="#a9693f",sk2="#955a34",hair="#2a2022",shoe="#4a3a2e",stripe="#d6c8a8",mus=True,scarf="#c83a2e",scarf2="#972a22")
CHH=dict(BOY,shirt="#3f9fe0",sh2="#2b7ab5",pants="#e8a021",stripe="#ffffff",hair="#241619",braid=True,skin="#b97a4c",sk2="#a5683e",shoe="#7a4426")
def village(day=0,wall=1):
    """village before dawn (0) or at sunrise (1): thatched huts, tree, fields, low clay wall with white folk pattern"""
    k="v%d%d"%(day,wall)
    if k in BG:return BG[k]
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s)
    grad(c,0,0,0,1150,[(0,"#4aa9d6"),(.45,"#ffd9a0"),(.8,"#ff9a5c")] if day else [(0,"#17265c"),(.5,"#5a4a94"),(.85,"#e88a8a")]);c.paint();r=random.Random(12)
    if not day:
        for i in range(55):col(c,"#ffffff",r.uniform(.3,.9));circ(c,r.random()*W,r.random()*560,r.uniform(1.5,4));c.fill()
    else:glow(c,560,900,640,"#fff3b0",.95);col(c,"#fff6c8");circ(c,560,900,120);c.fill()
    F=("#8fae4e","#6f9440","#527a35") if day else ("#4a4f86","#3b3f74","#2c3062")
    hill(c,1010,26,210,1,F[0]);hill(c,1080,14,260,3,F[1])
    def hut(x,y,w,h,kk,rf):
        col(c,INK);c.rectangle(x-9,y-h-9,w+18,h+9);c.fill();col(c,kk);c.rectangle(x,y-h,w,h);c.fill()
        poly(c,[(x-50,y-h+14),(x+w*.22,y-h-130),(x+w*.78,y-h-130),(x+w+50,y-h+14)]);col(c,INK);c.set_line_width(18);c.set_line_join(1);c.stroke_preserve();col(c,rf);c.fill()
        c.set_line_width(5);col(c,INK,.3)
        for i in range(9):q=i/8;c.move_to(x+w*(.24+.52*q),y-h-125);c.line_to(x-38+(w+76)*q,y-h+8)
        c.stroke();col(c,INK);c.rectangle(x+w*.38,y-h*.62,w*.26,h*.62);c.fill()
        col(c,"#ffffff",.6 if day else .3)
        for i in range(int(w//30)):circ(c,x+18+i*30,y-h+34,5);c.fill()
    hut(-20,1120,290,190,"#d98a5a" if day else "#6b4a80","#d9b15a" if day else "#54508c");hut(800,1130,330,220,"#e2a06a" if day else "#77508a","#c99a48" if day else "#4a4884")
    c.set_line_cap(1);c.set_line_width(38);col(c,"#5a3a2a" if day else "#241d48");c.move_to(700,1120);c.curve_to(690,1000,715,950,700,860);c.stroke()
    for dx,dy,q in((-90,-20,92),(0,-90,110),(95,-20,96),(0,20,90)):col(c,"#4f8a3c" if day else "#2a2c64");circ(c,700+dx,830+dy,q);c.fill()
    if wall:
        col(c,INK);c.rectangle(0,1238,W,H);c.fill();grad(c,0,1250,0,H,[(0,"#d9744a"),(1,"#7a2f24")] if day else [(0,"#9a4a5a"),(1,"#3a1c40")]);c.rectangle(0,1250,W,H);c.fill()
        col(c,"#fff3df",.5 if day else .34)
        for i in range(19):circ(c,i*60,1292,7);c.fill()
        for i in range(10):poly(c,[(i*120-30,1700),(i*120+30,1620),(i*120+90,1700)]);c.fill();circ(c,i*120+30,1590,15);c.fill()
    else:
        hill(c,1180,10,300,2,F[2]);c.new_path()
    BG[k]=s;return s
def sleeptop(c,t,z):
    """from above: father asleep on a string cot, muddy feet, spade and lantern beside it"""
    grad(c,0,0,0,H,[(0,"#8a5a48"),(1,"#5c3540")]);c.paint();r=random.Random(3)
    for i in range(40):col(c,"#ffffff",.05);ell(c,r.random()*W,r.random()*H,r.uniform(30,90),r.uniform(10,26));c.fill()
    glow(c,930,560,620,"#ffcf6a",.55)
    c.save();c.translate(480,930);c.rotate(-.06)
    col(c,"#000000",.25);rr(c,-300,-640,690,1380,40);c.fill();col(c,INK);rr(c,-340,-660,680,1360,44);c.fill();col(c,"#a8652f");rr(c,-328,-648,656,1336,36);c.fill();col(c,"#6a4030");c.rectangle(-278,-598,556,1236);c.fill()
    c.save();c.rectangle(-278,-598,556,1236);c.clip();c.set_line_width(13);col(c,"#f0dfba")
    for i in range(-30,44):c.move_to(-278,i*44-598);c.line_to(278,i*44-42);c.move_to(278,i*44-598);c.line_to(-278,i*44-42)
    c.stroke();c.restore();c.new_path()
    col(c,INK);rr(c,-222,-590,444,270,70);c.fill();col(c,"#e9eef8");rr(c,-210,-578,420,246,62);c.fill()
    # feet with mud
    for m in(-1,1):
        for w,k in((92,INK),(70,"#a9693f")):c.set_line_cap(1);c.set_line_width(w);col(c,k);c.move_to(m*75,380);c.line_to(m*88,560);c.stroke()
        col(c,"#54382a");ell(c,m*90,575,34,32);c.fill();circ(c,m*80,505,13);c.fill()
    br=1+.018*sin(t*3)
    col(c,INK);circ(c,-3,-420,158);c.fill();col(c,"#2a2022");circ(c,-3,-424,147);c.fill();col(c,"#a9693f");ell(c,0,-394,130,128);c.fill()
    for m in(-1,1):
        col(c,"#a9693f");circ(c,m*134,-390,24);c.fill();c.set_line_width(10);col(c,INK);c.new_sub_path();c.arc(m*54,-412,28,.1*pi,.9*pi);c.stroke();c.set_line_width(12);c.move_to(m*30,-462);c.line_to(m*80,-456);c.stroke()
    col(c,"#955a34");ell(c,0,-378,17,22);c.fill();col(c,"#2a2022");c.move_to(0,-358);c.curve_to(40,-372,84,-344,98,-318);c.curve_to(56,-322,26,-326,0,-338);c.curve_to(-26,-326,-56,-322,-98,-318);c.curve_to(-84,-344,-40,-372,0,-358);c.fill()
    c.set_line_width(8);col(c,"#6b3527");c.new_sub_path();c.arc(0,-314,20,.1*pi,.9*pi);c.stroke()
    c.scale(br,1);col(c,INK);rr(c,-272,-262,544,700,60);c.fill();c.save();rr(c,-260,-250,520,676,50);c.clip();col(c,"#2f7d5b");c.paint()
    for i in range(5):
        for j in range(7):
            X,Y=-208+i*104,-190+j*104;col(c,("#f2b632","#e5573f","#f7ead0")[(i+j)%3]);poly(c,[(X,Y-34),(X+34,Y),(X,Y+34),(X-34,Y)]);c.fill()
    col(c,"#f7ead0");c.rectangle(-270,-260,540,40);c.fill();c.restore();c.new_path();c.restore()
    # spade
    c.save();c.translate(945,1000);c.rotate(.1);c.set_line_cap(1)
    for w,k in((40,INK),(24,"#c98d4c")):c.set_line_width(w);col(c,k);c.move_to(0,-180);c.line_to(0,330);c.stroke()
    col(c,INK);rr(c,-84,320,168,180,22);c.fill();col(c,"#9fb0bd");rr(c,-72,332,144,156,16);c.fill();col(c,"#54382a");c.rectangle(-72,430,144,58);c.fill();c.restore()
    # lantern from above
    glow(c,930,560,210,"#fff0a8",.8);col(c,INK);circ(c,930,560,84);c.fill();col(c,"#e5573f");circ(c,930,560,72);c.fill();col(c,"#fff2b0");circ(c,930,560,44);c.fill();c.set_line_width(12);col(c,INK);c.new_sub_path();c.arc(930,560,106,-.5,2.4);c.stroke()
    for i in range(3):
        q=(t*.45+i/3)%1;text(c,"ख़र्र",600+150*q+20*sin(t*3+i),500-260*q,int(52+i*8),400,a=1-q,fg="#ffffff",stroke=8)
def nightfield(c,t):
    """flashback: father guides water into the field under the moon"""
    grad(c,0,0,0,1150,[(0,"#07143c"),(1,"#2b4c93")]);c.paint();r=random.Random(6)
    for i in range(70):col(c,"#ffffff",r.uniform(.3,1)*(.7+.3*sin(t*4+i)));circ(c,r.random()*W,r.random()*800,r.uniform(1.5,4));c.fill()
    glow(c,820,470,330,"#dfeaff",.7);col(c,"#f6f8ff");circ(c,820,470,92);c.fill()
    hill(c,1020,20,260,1,"#1b3a5e");col(c,"#173a3c");c.rectangle(0,1070,W,H);c.fill()
    for j in range(9):
        y=1085+j*j*9+j*22
        for i in range(-1,15):
            X=i*82+(j%2)*40;c.set_line_width(7+j);c.set_line_cap(1);col(c,"#3f8a4a" if j%2 else "#2f6f44")
            for d in(-1,0,1):c.move_to(X,y);c.line_to(X+d*(14+j*2)+5*sin(t*3+i),y-36-j*6)
            c.stroke()
    grad(c,0,1180,0,H,[(0,"#9fc7ff"),(1,"#2f6fd0")]);c.move_to(600,1120);c.curve_to(640,1250,420,1400,300,H);c.line_to(800,H);c.curve_to(800,1450,760,1250,680,1120);c.close_path();c.fill()
    for i in range(12):q=(t*.7+i/12)%1;col(c,"#ffffff",.75*sin(pi*q));y=1130+q*q*780;ell(c,640-90*q+(i%3-1)*(20+90*q),y,18+40*q,5+6*q);c.fill()
    k=sin(t*6);shadow(c,330,1330,190)
    hn,hf=person(c,330,1330,2.55,1,BABA,legs=(18,10,-16,-20),arms=(50+10*k,70+8*k,58+10*k,80+8*k),lean=14+5*k,look=(.5,.6),smile=.1,brow=-.2)
    mx,my=(hn[0]+hf[0])/2,(hn[1]+hf[1])/2;c.save();c.translate(mx,my);c.rotate(-.5+.1*k);c.set_line_cap(1)
    for w,q in((34,INK),(20,"#c98d4c")):c.set_line_width(w);col(c,q);c.move_to(0,-190);c.line_to(0,250);c.stroke()
    col(c,INK);rr(c,-66,240,132,150,20);c.fill();col(c,"#9fb0bd");rr(c,-56,250,112,130,14);c.fill();c.restore()
def strawpile(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);r=random.Random(5);c.set_line_cap(1)
    for w,ks in((26,(INK,)),(13,("#9ccf4a","#7ab536","#c6df6a"))):
        r=random.Random(5)
        for i in range(34):a=r.uniform(-1.2,1.2);l=r.uniform(60,130);X=r.uniform(-110,110);c.set_line_width(w);col(c,ks[i%len(ks)]);c.move_to(X,0);c.line_to(X+l*sin(a),-l*cos(a));c.stroke()
    c.restore()
def feed(c,t,e,zx=0):
    """girl feeds the cow at sunrise"""
    cow(c,790,1330,1.05,t,chew=1,mood=.8,look=(-.7,.5),brow=-.3,blink=blink(t,.7))
    k=ease(e/.4)*(.9+.1*sin(t*5));shadow(c,250,1345,170)
    hn,hf=person(c,250,1345,2.5,1,CHH,legs=(14,4,-10,-12),arms=(75*k,95*k,70*k,92*k),lean=7,look=(.8,0),smile=1,brow=-.2,bob=-4*abs(sin(t*5)))
    strawpile(c,hn[0]+70,hn[1]+40,.85)
    col(c,INK);poly(c,[(500,1270),(1060,1270),(1010,1420),(550,1420)]);c.fill();col(c,"#b5683c");poly(c,[(514,1282),(1046,1282),(1000,1408),(560,1408)]);c.fill();strawpile(c,780,1290,1.1)
def s1(c,t):
    p=u(t,1);c.save();zoom(c,1+.06*ease(p),540,1000);paint(c,village(0));glow(c,540,1000,560,"#ffb08a",.35)
    shadow(c,310,1310,200);shadow(c,775,1310,200)
    rooster(c,310,1310,1.1,t,hands=[None,(60,-395)],mood=0,brow=-.35,look=(.9*sin(t*5),.1),blink=False)
    clock(c,785,1310,1.08,t,hands=[(-310,-330+24*sin(t*14)),(275,-470+30*sin(t*12))],rot=-.06,mood=-.3,brow=.3,look=(-.9,-.1),talk=max(lip(t,"G"),.6 if t<.2 else 0))
    c.restore();text(c,"मुर्गा चुप क्यों?",540,345,158,1040,fg="#ffffff",st="#c22b3a",stroke=22)
def s2(c,t):
    p=u(t,2);e=t-ST[2];c.save();grad(c,0,0,0,H,[(0,"#1f2f78"),(1,"#e0707f")]);c.paint();zoom(c,1+.09*ease(p),540,900);lines(c,540,900,640,t,a=.16)
    rooster(c,560,1830,2.05,t,hands=[None,(75+6*sin(t*20),-392)] if e<.55 else [(-245,-440+20*sin(t*16)),(245,-440-20*sin(t*16))],mood=0,brow=.1,look=(.8*sin(e*5),.2),talk=lip(t,"R"))
    c.restore()
def s3(c,t):
    p=u(t,3);e=t-ST[3];r=ease((e-.75)/.3);c.save();grad(c,0,0,0,H,[(0,"#ffb03a"),(1,"#e8403f")]);c.paint();rays(c,540,850,t*8,.3);zoom(c,1+.1*ease(p),540,850)
    clock(c,540,1330,1.5,t,ring=.25+.75*r,hands=[(-290,-430-40*r*abs(sin(t*20))),(290,-430-40*r*abs(sin(t*20)))],mood=.8,brow=.5,look=(0,-.1),talk=lip(t,"G"))
    c.set_line_cap(1)
    for m in(-1,1):
        for i in range(3):q=(t*3+i/3)%1;c.set_line_width(16);col(c,"#ffffff",r*(1-q));c.new_sub_path();c.arc(540+m*230,640,120+190*q,(-.9 if m>0 else pi-.1),(.1 if m>0 else pi+.9));c.stroke()
    c.restore();badge(c,"सुबह 5 बजे",e+.1,y=300)
def s4(c,t):
    p=u(t,4);e=t-ST[4];k=ease(e/.28);c.save();zoom(c,1+.08*ease(p),600,950);paint(c,village(0));lines(c,640,950,470,t,a=.3*k)
    clock(c,715,1315,1.3,t,ring=.6*(1-k),rot=.06*k,hands=[(-250,-90),(262,-400+20*sin(t*18))],mood=-.5,brow=-.7,look=(-.8,-.5),talk=0)
    x=lerp(-250,255,k);y=1315-190*sin(pi*k);rooster(c,x,y,1.2,t,rot=.1*k,hands=[(-215,-470+24*sin(t*20)),(200*k+60,-560+10*sin(t*26))],fluff=.3,mood=0,brow=-.8,look=(.8,0),talk=lip(t,"R"))
    r=random.Random(7)
    for i in range(9):
        q=clamp((e-.2)*.8);X=480+r.choice((-1,1))*r.uniform(260,520)*ease(q*1.5);Y=760+r.uniform(-260,120)+430*q
        if q>0:feather(c,X,Y,r.uniform(-2,2)+t*1.5,90,20,"#fff6e6")
    c.restore()
def s5(c,t):
    p=u(t,5);c.save();zoom(c,1.02+.1*ease(p),540,900);paint(c,village(0),z=1.5)
    clock(c,520,1500,2.0,t,rot=.05*sin(t*9),mood=-.6,brow=-.7,look=(.7,-.6),talk=lip(t,"G"))
    wing(c,1150,420,690,560,w=110);wing(c,-60,430,350,560,w=110);c.restore()
def s6(c,t):
    e=t-ST[6];c.save()
    if e<1.45:zoom(c,1.02+.05*e,450,1000);nightfield(c,t)
    else:z=1.0+.05*(e-1.45);zoom(c,z,480,700);sleeptop(c,t,1)
    c.restore();badge(c,"रात भर",e+.1 if e<1.45 else 0,x=820,y=255)
def s7(c,t):
    p=u(t,7);e=t-ST[7];k=ease((e-.15)/.25);c.save();zoom(c,1+.05*ease(p),540,1000);paint(c,village(0),x=-60,z=1.12)
    cow(c,560,1330+620*(1-k),1.1,t,mood=-.8,brow=-.9,look=(0,.5))
    col(c,INK);c.rectangle(0,1228,W,700);c.fill();grad(c,0,1240,0,H,[(0,"#9a4a5a"),(1,"#3a1c40")]);c.rectangle(0,1240,W,700);c.fill()
    for i in range(19):col(c,"#fff3df",.34);circ(c,i*60,1290,7);c.fill()
    clock(c,215,1345,.9,t,hands=[(-250,-480),(290,-330+26*sin(t*14))],mood=-.6,brow=-.6,look=(.8,-.4),talk=lip(t,"G"))
    rooster(c,895,1345,.86,t,flip=-1,hands=[None,None],mood=0,brow=.2,look=(-.8,-.1),blink=blink(t,.5));c.restore()
def s8(c,t):
    e=t-ST[8];k=ease((e-.3)/.3);c.save()
    c.save();c.translate(1080*(1-k),0);paint(c,village(1,0));rays(c,560,900,t*2,.2);feed(c,t,e-.3);c.restore()
    if k<1:
        c.save();c.translate(-1080*k,0);c.rectangle(0,0,1080,H);c.clip();c.new_path();paint(c,village(0),z=1.2);rooster(c,430,1340,1.35,t,hands=[None,(390,-470)],rot=.06,mood=0,brow=.2,look=(1,0),talk=lip(t,"R"));c.restore()
    c.restore()
def s9(c,t):
    p=u(t,9);e=t-ST[9];c.save();zoom(c,1+.06*ease(p),540,1000);paint(c,village(1,0))
    c.save();c.translate(375,350);c.scale(.68,.68);feed(c,t,2);c.restore()
    glow(c,300,1500,700,"#ff8a4a",.3);k=ease(e/.2)
    clock(c,lerp(-250,225,k),1470,1.15,t,rot=.06,hands=[(-180,-60),(290,-470+20*sin(t*12))],mood=.5,brow=-.5,look=(.9,-.2),talk=lip(t,"G"));c.restore()
def s10(c,t):
    p=u(t,10);c.save();grad(c,0,0,0,H,[(0,"#2f9fd8"),(.45,"#ffe0a0"),(.8,"#ff8f4a")]);c.paint();zoom(c,1.1-.08*ease(p),540,900)
    rays(c,560,820,t*3,.32);glow(c,560,820,760,"#fff3b0",.9);col(c,"#fff8d2");circ(c,560,lerp(960,800,ease(p)),330);c.fill()
    poly(c,[(-80,1900),(-80,1420),(170,1230),(910,1230),(1160,1420),(1160,1900)]);col(c,INK);c.set_line_width(22);c.stroke_preserve();col(c,"#c9923e");c.fill();c.set_line_width(7);col(c,"#7a4f1c",.5)
    for i in range(22):q=i/21;c.move_to(180+720*q,1236);c.line_to(-260+1600*q,1900)
    c.stroke()
    rooster(c,470,1240,1.16,t,hands=[(-330,-420+14*sin(t*8)),(330,-420-14*sin(t*8))],rot=-.02,mood=0,brow=.15,look=(0,-.1),talk=lip(t,"R"),fluff=.25)
    clock(c,870,1262,.62,t,mood=1,brow=-.5,look=(-.8,-.6),hands=[(-225,-420),(225,-420)]);c.restore()
def s11(c,t):
    p=u(t,11);e=t-ST[11];c.save();zoom(c,1.0+.05*ease(p),540,1000)
    grad(c,0,0,0,1200,[(0,"#f0b27a"),(1,"#d98258")]);c.paint();col(c,"#fff3df",.55)
    for i in range(19):circ(c,i*60,236,9);c.fill();poly(c,[(i*120-30,330),(i*120+30,262),(i*120+90,330)]);c.fill()
    # window with the morning
    col(c,INK);rr(c,90,420,330,400,20);c.fill();c.save();c.rectangle(108,438,294,364);c.clip();paint(c,village(1,0),x=-300,y=-330);c.restore();c.new_path();col(c,INK);c.rectangle(248,430,14,380);c.fill()
    poly(c,[(110,810),(400,810),(900,1250),(420,1250)]);col(c,"#fff3b0",.28);c.fill()
    col(c,INK);c.rectangle(0,1150,W,H);c.fill();grad(c,0,1160,0,H,[(0,"#a8573e"),(1,"#5a2a35")]);c.rectangle(0,1160,W,H);c.fill()
    # girl tucks her father in
    k=ease(e/.5);person(c,620,1150,2.45,1,CHH,arms=(40+14*k,62+14*k,46,66),lean=10+6*k,look=(.7,.7),smile=1,brow=-.3)
    for X in(470,1010):col(c,INK);c.rectangle(X,1060,44,220);c.fill();col(c,"#a8652f");c.rectangle(X+9,1060,26,210);c.fill()
    col(c,INK);rr(c,430,1030,720,62,20);c.fill();col(c,"#a8652f");rr(c,440,1040,700,42,14);c.fill()
    col(c,INK);rr(c,850,945,240,92,36);c.fill();col(c,"#e9eef8");rr(c,860,955,220,72,28);c.fill()
    hy=905+3*sin(t*3);col(c,INK);circ(c,945,hy,92);c.fill();col(c,"#2a2022");circ(c,950,hy-6,82);c.fill();col(c,"#a9693f");circ(c,932,hy+8,70);c.fill()
    c.set_line_cap(1);c.set_line_width(8);col(c,INK)
    for X in(900,950):c.new_sub_path();c.arc(X,hy-4,15,.1*pi,.9*pi);c.stroke()
    col(c,"#2a2022");ell(c,922,hy+38,44,12);c.fill()
    c.new_path();c.move_to(440,1040);c.curve_to(430,900,560,880+4*sin(t*3),700,895);c.curve_to(820,900,880,950,880,1040);c.close_path();col(c,INK);c.set_line_width(22);c.stroke_preserve();c.save();c.clip();col(c,"#2f7d5b");c.paint()
    for i in range(8):
        for j in range(3):X,Y=450+i*62,915+j*62;col(c,("#f2b632","#e5573f","#f7ead0")[(i+j)%3]);poly(c,[(X,Y-20),(X+20,Y),(X,Y+20),(X-20,Y)]);c.fill()
    c.restore();c.new_path()
    st=.5;shadow(c,255,1335,150);shadow(c,600,1335,150)
    rooster(c,255,1335,.84,t,step=st,hands=[None,(70,-392)] if e>1.0 else [(-240,-440),(240,-440)],mood=0,brow=-.3,look=(.8,0),blink=blink(t,1))
    clock(c,600,1335,.74,t,hands=[(-150,-130),(250,-400)],mood=1,brow=-.4,look=(.2,-.3),talk=lip(t,"G")*.6,blink=blink(t));c.restore()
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
