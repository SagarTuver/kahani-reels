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
# ---- story 25: बकरी के गले में चाबी क्यों? (bright noon in a coral courtyard; the grandson tied the door key to the goat that never leaves his forgetful grandmother)
SUBY={k:1500 for k in range(1,9)}
INK="#3b1428"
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

GOLD="#ffc531";GOLD2="#d98f12";STEEL="#b9c6d6";STEEL2="#8796ab";WOOD="#c98443";WOOD2="#9a5d2b";CORAL="#ff8f78";TQ="#12a5a8";TQ2="#0b7d86";GRN="#5dbb3f";ORG="#ff7a1f"
def surf(k,fn):
    if k not in BG:s=C.ImageSurface(C.FORMAT_RGB24,W,H);fn(C.Context(s));BG[k]=s
    return BG[k]
def key(c,x,y,s,rot=0,talk=0,mood=.6,brow=0,up=False,sx=1,arms=None,**f):
    """चाबी: origin = centre of the round head, shaft hangs down (up=True: shaft points up, the face stays upright); sx squeezes it while it turns in the lock"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.save();c.scale(sx,-1 if up else 1)
    rr(c,-22,90,44,250,10);both(c,GOLD,20)
    for yy,w in((236,74),(292,56)):rr(c,10,yy,w,36,6);both(c,GOLD,16)
    col(c,GOLD);c.rectangle(-13,100,40,230);c.fill();col(c,GOLD2);c.rectangle(-14,110,11,216);c.fill();rr(c,-40,98,80,34,12);both(c,GOLD2,16);c.restore()
    c.save();c.scale(max(.25,abs(sx)),1);circ(c,0,0,118);both(c,GOLD,22);c.set_line_width(10);col(c,GOLD2);circ(c,0,0,98);c.stroke();ell(c,-52,-62,24,12,-.7);col(c,"#fff3c0");c.fill()
    for m in(-1,1):eye(c,m*42,-14,31,ring=8,**f);ell(c,m*70,32,16,11);col(c,"#ff8a5c",.8);c.fill()
    brows(c,-64,42,19,brow,11);mouth(c,0,44,.92,talk,mood);c.restore()
    if arms:
        for m,h in zip((-1,1),arms):
            if h:line_(c,[(m*112,30),(m*165,60),(h[0]+m*10,h[1]+60),h],GOLD2,14,8);circ(c,*h,22);both(c,"#ffffff",13)
    c.restore();c.new_path()
def hammer(c,x,y,s,rot=0,talk=0,mood=.5,brow=.3,arms=None,bite=0,dizzy=0,t=0,**f):
    """हथौड़ा: origin = bottom of the steel head, the handle hangs below (540 long)"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    c.new_path();c.move_to(-40,-20);c.curve_to(-30,200,-48,360,-54,540);c.line_to(54,540);c.curve_to(48,360,30,200,40,-20);c.close_path();both(c,WOOD,22)
    c.set_line_width(8);col(c,WOOD2);c.move_to(-16,30);c.curve_to(-10,200,-26,330,-22,500);c.move_to(14,60);c.curve_to(10,220,24,330,20,420);c.stroke()
    for i in range(bite):
        ell(c,58+6*i,470-i*62,34,30);col(c,"#8fd6c8");c.set_operator(C.OPERATOR_OVER);both(c,BITEBG,16)
    c.new_path();c.move_to(-210,-210);c.line_to(120,-210);c.curve_to(200,-214,250,-170,300,-96);c.curve_to(230,-90,200,-40,120,-20);c.line_to(-210,-20);c.close_path();both(c,STEEL,24)
    rr(c,-262,-232,74,234,20);both(c,STEEL2,22);col(c,"#e9f1fa");rr(c,-170,-194,250,20,10);c.fill();ell(c,-230,-170,12,34);c.fill()
    X=-36
    c.save();c.translate(X,0)
    if dizzy:
        for m in(-1,1):
            circ(c,m*62,-122,40);both(c,"#ffffff",18);c.new_path();c.set_line_width(8);col(c,INK)
            for q in range(30):a=q*.5+t*14;r=q*1.1;c.line_to(m*62+r*cos(a),-122+r*sin(a))
            c.stroke()
    else:
        for m in(-1,1):eye(c,m*62,-122,38,**f)
    brows(c,-184,62,30,brow,18)
    mouth(c,0,-44,1,talk,mood)
    c.new_path();c.move_to(0,-82);c.curve_to(30,-104,90,-96,124,-66);c.curve_to(130,-60,140,-70,138,-84);c.curve_to(150,-50,110,-36,76,-44);c.curve_to(40,-50,20,-54,0,-62);c.curve_to(-20,-54,-40,-50,-76,-44);c.curve_to(-110,-36,-150,-50,-138,-84);c.curve_to(-140,-70,-130,-60,-124,-66);c.curve_to(-90,-96,-30,-104,0,-82);c.close_path();col(c,INK);c.fill();c.restore()
    if arms:
        for m,h in zip((-1,1),arms):
            if h:line_(c,[(m*36,120),(m*110,150),(h[0]+m*10,h[1]+90),h],WOOD2,22,9);circ(c,*h,36);both(c,"#ffffff",16)
    c.restore();c.new_path()
BITEBG=CORAL
def lock(c,x,y,s,t,rot=0,opened=0,lids=.5,mood=.1,look=(0,0)):
    """heavy brass padlock with a sleepy face; origin = centre of the body, keyhole at the bottom"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    c.save();c.translate(0,-opened*70);c.rotate(0)
    for w,k in((74,INK),(44,STEEL)):c.new_path();c.move_to(-110,-60+(0 if not opened else -20));c.line_to(-110,-230);c.curve_to(-110,-390,110,-390,110,-230);c.line_to(110,-120);c.set_line_width(w);c.set_line_cap(0);col(c,k);c.stroke()
    c.restore()
    rr(c,-200,-150,400,330,70);both(c,GOLD,26);rr(c,-172,-124,344,278,52);c.set_line_width(12);col(c,GOLD2);c.stroke()
    for X in(-1,1):
        for Y in(-1,1):circ(c,X*146,14+Y*112,13);both(c,GOLD2,8)
    for m in(-1,1):
        eye(c,m*70,-30,46,look=look)
        if lids>0:
            c.save();ell(c,m*70,-30,49,58);c.clip();col(c,GOLD2);c.rectangle(m*70-60,-100,120,118*lids+10);c.fill();c.set_line_width(12);col(c,INK);c.move_to(m*70-60,-90+118*lids);c.line_to(m*70+60,-90+118*lids);c.stroke();c.restore();c.new_path()
    mouth(c,0,62,1.3,0,mood);rr(c,-34,142,68,46,12);both(c,GOLD2,16);rr(c,-9,160,18,30,5);col(c,INK);c.fill();c.restore();c.new_path()
def goat(c,x,y,s,t,tilt=0,chew=0,body=1,look=(0,0),shut=False,happy=False,ribbon=True,bite=None):
    """चंपा: white goat from the front, one brown ear and eye patch, little beard, flat pupils; origin = chin. returns nothing; the collar knot is at (0,150)"""
    WH="#fffaf0";BR="#a8592f";c.save();c.translate(x,y);c.scale(s,s)
    if body:
        for m in(-1,1):rr(c,m*92-38,470,76,300,20);both(c,WH,20);rr(c,m*92-42,726,84,54,14);both(c,"#5b3a3a",18)
        c.new_path();c.move_to(-96,-60);c.curve_to(-110,120,-230,180,-210,400);c.curve_to(-190,590,190,590,210,400);c.curve_to(230,180,110,120,96,-60);c.close_path();both(c,WH,24)
        c.new_path();c.move_to(150,250);c.curve_to(230,300,210,470,120,500);c.curve_to(70,440,90,290,150,250);col(c,BR);c.fill()
        if ribbon:c.new_path();c.move_to(-122,96);c.curve_to(-60,150,60,150,122,96);c.set_line_width(58);c.set_line_cap(1);col(c,INK);c.stroke_preserve();c.set_line_width(36);col(c,"#e3264f");c.stroke()
    c.save();c.rotate(tilt);ch=sin(chew)*16;cy=abs(sin(chew))*12
    for m in(-1,1):   # horns, ears
        c.new_path();c.move_to(m*30,-330);c.curve_to(m*40,-430,m*90,-470,m*140,-480);c.curve_to(m*120,-420,m*110,-370,m*92,-316);c.close_path();both(c,"#d9c29a",20)
        c.save();c.translate(m*130,-286);c.rotate(m*(.42+.10*sin(t*5+m)));c.new_path();c.move_to(0,-34);c.curve_to(m*110,-66,m*214,-20,m*232,46);c.curve_to(m*140,66,m*50,58,0,34);c.close_path();both(c,BR if m>0 else WH,20);c.new_path();c.move_to(m*30,0);c.curve_to(m*100,-20,m*160,0,m*196,32);c.curve_to(m*120,40,m*70,30,m*30,0);col(c,"#ffb3a0");c.fill();c.restore()
    poly(c,[(-46+ch,-10),(46+ch,-10),(18+ch*1.6,96+cy)]);both(c,WH,18)  # beard
    c.save();c.translate(ch,cy);c.new_path();c.move_to(-84,-90);c.curve_to(-90,10,-50,26,0,26);c.curve_to(50,26,90,10,84,-90);c.close_path();both(c,"#f0dcc8",20);c.restore()
    def hd():c.new_path();c.move_to(-146,-260);c.curve_to(-150,-370,150,-370,146,-260);c.curve_to(150,-180,116,-110,108,-60);c.curve_to(96,-8,-96,-8,-108,-60);c.curve_to(-116,-110,-150,-180,-146,-260);c.close_path()
    hd();both(c,WH,24);c.save();hd();c.clip();ell(c,104,-250,100,104,.3);col(c,BR);c.fill();ell(c,0,-36,104,60);col(c,"#ffd3c4");c.fill();c.restore();c.new_path()
    ell(c,0,-346,62,44);both(c,WH,16);ell(c,0,-326,58,40);col(c,WH);c.fill()
    for m in(-1,1):
        ex,ey=m*86,-226
        if shut or happy:eye(c,ex,ey,44,shut=shut,happy=happy)
        else:
            ell(c,ex,ey,45,48);both(c,"#ffe58a",20);rr(c,ex-28+look[0]*12,ey-16+look[1]*14,56,32,15);col(c,INK);c.fill();circ(c,ex+12+look[0]*14,ey-8+look[1]*18,7);col(c,"#ffffff");c.fill()
        ell(c,m*28,-66,11,16,m*.5);col(c,"#8b3a3f");c.fill()
    c.set_line_width(11);c.set_line_cap(1);col(c,INK);c.new_path();c.move_to(0,-46);c.line_to(0,-24);c.move_to(-46+ch*.6,-22);c.curve_to(-24,2+cy*.3,24,2+cy*.3,46+ch*.6,-22);c.stroke()
    if bite:bite(c,ch)
    c.restore();c.restore();c.new_path()
def nani(c,x,y,s,t,tilt=0,talk=0,mood=.3,brow=0,hands=None,hug=None,tear=0,**f):
    """नानी: round face, white hair parted in the middle with a top bun, gold half-moon glasses, parrot-green sari with orange border; origin = chin"""
    S1="#d09a6a";S2="#b07a4c";HR="#f4f1ee";c.save();c.translate(x,y);c.scale(s,s)
    c.new_path();c.move_to(-70,10);c.curve_to(-190,30,-226,120,-240,300);c.line_to(-290,1500);c.line_to(290,1500);c.line_to(240,300);c.curve_to(226,120,190,30,70,10);c.close_path();both(c,"#7a2fb0",22)
    c.new_path();c.move_to(186,64);c.curve_to(100,30,20,70,-40,150);c.curve_to(-130,270,-210,420,-252,560);c.line_to(-290,1500);c.line_to(290,1500);c.line_to(240,300);c.curve_to(232,170,216,104,186,64);c.close_path();both(c,GRN,20)
    c.new_path();c.move_to(60,52);c.curve_to(-20,110,-130,300,-246,530);c.set_line_width(30);col(c,ORG);c.stroke()
    for i in range(7):q=i/6;circ(c,lerp(150,-120,q)+90,lerp(180,700,q),11);col(c,"#fff2a8");c.fill()
    rr(c,-44,-36,88,92,26);both(c,S2,16)
    c.save();c.rotate(tilt);circ(c,0,-338,66);both(c,HR,20);c.set_line_width(7);col(c,"#c9c2cf");c.new_path();c.arc(0,-338,36,.3,4.6);c.stroke()
    for m in(-1,1):circ(c,m*60,-330+6,13);both(c,ORG,9)
    ell(c,0,-152,178,174);both(c,HR,22)
    for m in(-1,1):ell(c,m*158,-104,25,33);both(c,S2,16);circ(c,m*164,-66,13);both(c,GOLD,9)
    ell(c,0,-118,154,140);col(c,S1);c.fill()
    c.save();ell(c,0,-152,168,164);c.clip()
    for m in(-1,1):c.new_path();c.move_to(0,-266);c.curve_to(m*30,-206,m*110,-186,m*160,-100);c.line_to(m*200,-340);c.line_to(0,-340);c.close_path();col(c,HR);c.fill()
    c.restore();c.new_path();c.set_line_width(6);col(c,"#c9c2cf");c.move_to(0,-318);c.line_to(0,-264);c.stroke()
    for m in(-1,1):ell(c,m*102,-50,28,18);col(c,"#ff6f61",.5);c.fill();eye(c,m*60,-116,33,**f)
    for m in(-1,1):c.set_line_width(18);col(c,INK);c.new_path();c.arc(m*60,-110,54,0,pi);c.close_path();c.stroke_preserve();c.set_line_width(8);col(c,GOLD);c.stroke()
    brows(c,-184,60,26,brow,13,"#b9b0c0");ell(c,0,-70,18,13);col(c,S2);c.fill();mouth(c,0,-26,1.05,talk,mood)
    c.set_line_width(5);col(c,S2);c.set_line_cap(1)
    for m in(-1,1):c.move_to(m*132,-96);c.line_to(m*146,-104);c.move_to(m*50,-44);c.curve_to(m*62,-30,m*62,-16,m*54,-4);c.stroke()
    if tear:
        for m in(-1,1):q=(t*.6+(m>0)*.45)%1;ell(c,m*(78+10*q),-60+70*q,10,14);col(c,"#a8ebff",1-q*.6);c.fill()
    c.restore()
    for m,h in zip((-1,1),hands or()):
        if h:
            line_(c,[(m*180,120),(m*260,260),(h[0]+m*90,h[1]+120),h],S1,46,10);line_(c,[(m*180,120),(m*236,210),(m*236,240),(m*226,280)],"#7a2fb0",84,10);circ(c,*h,40);both(c,S1,18)
            for i,k in enumerate(("#e3264f",GOLD)):pass
    c.restore();c.new_path()
def golu(c,x,y,s,t,tilt=0,talk=0,mood=.8,brow=-.2,hands=None,**f):
    """गोलू: big round head, bowl cut with a cowlick, dimples and a missing tooth, blue-white striped T-shirt; origin = chin"""
    S1="#a96b42";S2="#8a5230";HR="#2b1a2e";c.save();c.translate(x,y);c.scale(s,s)
    def sh():c.new_path();c.move_to(-64,10);c.curve_to(-150,20,-186,80,-196,220);c.line_to(-186,1500);c.line_to(186,1500);c.line_to(196,220);c.curve_to(186,80,150,20,64,10);c.close_path()
    sh();both(c,"#ffffff",22);c.save();sh();c.clip();col(c,"#2f6bea")
    for i in range(15):c.rectangle(-220,60+i*96,440,46);c.fill()
    c.restore();c.new_path();rr(c,-42,-34,84,66,24);both(c,S2,16)
    c.save();c.rotate(tilt)
    for m in(-1,1):ell(c,m*168,-110,34,38);both(c,S1,18)
    ell(c,0,-140,172,166);both(c,HR,22);line_(c,[(20,-300),(40,-350),(80,-360),(92,-330)],HR,16,0)
    c.new_path();c.move_to(-164,-170);c.curve_to(-176,-40,-110,16,0,16);c.curve_to(110,16,176,-40,164,-170);c.close_path();col(c,S1);c.fill()
    c.new_path();c.move_to(-166,-150);c.curve_to(-100,-190,100,-190,166,-150);c.line_to(160,-240);c.line_to(-160,-240);c.close_path();col(c,HR);c.fill()
    for m in(-1,1):eye(c,m*64,-104,38,**f);ell(c,m*112,-44,28,18);col(c,"#ff6f61",.55);c.fill()
    brows(c,-164+10,64,24,brow,12,"#57374e") if False else None
    ell(c,0,-66,17,13);col(c,S2);c.fill()
    o=.35+.65*talk if talk>.06 else .42
    c.new_path();c.move_to(-46,-36);c.line_to(46,-36);c.curve_to(44,-36+58*o,-44,-36+58*o,-46,-36);c.close_path();both(c,"#6b1a2c",13);c.save();c.move_to(-46,-36);c.line_to(46,-36);c.curve_to(44,-36+58*o,-44,-36+58*o,-46,-36);c.clip();col(c,"#ffffff");c.rectangle(-44,-40,34,17);c.rectangle(8,-40,36,17);c.fill();c.restore();c.new_path()
    c.restore()
    for m,h in zip((-1,1),hands or()):
        if h:line_(c,[(m*150,110),(m*230,200),(h[0]+m*60,h[1]+110),h],S1,44,10);line_(c,[(m*150,110),(m*190,160),(m*200,180),(m*200,205)],"#2f6bea",80,10);circ(c,*h,36);both(c,S1,18)
    c.restore();c.new_path()
# ---- places
def motif(q,x,y,s,k="#fff3e0"):
    q.save();q.translate(x,y);q.scale(s,s);col(q,k)
    for a in range(8):q.rotate(pi/4);ell(q,0,-42,13,26);q.fill()
    circ(q,0,0,13);q.fill();q.restore()
def door(q,x,y,w,h,opened=0):
    """turquoise double door with brass studs; x,y = top left"""
    rr(q,x-46,y-50,w+92,h+60,14);both(q,"#ffe0a3",26);q.save();q.rectangle(x,y,w,h);q.clip();grad(q,0,y,0,y+h,[(0,"#ffd98a"),(1,"#ff9f4f")]);q.paint();q.restore();q.new_path()
    for m in(0,1):
        ww=w/2*(1-.8*opened);X=x if m==0 else x+w-ww;q.rectangle(X,y,ww,h);both(q,TQ,22)
        if opened<.5:
            n=int(h//300)+1
            for i in range(n):
                rr(q,X+34,y+40+i*300,ww-68,240,14);both(q,TQ2,14)
                for a in range(2):
                    for b_ in range(2):circ(q,X+64+a*(ww-128),y+72+i*300+b_*176,13);both(q,GOLD,8)
def yard(c,t,dx=300,z=1,opened=0,fy=1290):
    def f(q):
        grad(q,0,0,0,fy,[(0,"#ffa488"),(1,"#ff7f6c")]);q.paint();col(q,"#fff3e0");q.rectangle(0,96,W,12);q.rectangle(0,214,W,12);q.fill()
        for i in range(10):motif(q,40+i*125,161,.62)
        for X in(90,1000):
            for i in range(4):motif(q,X,420+i*210,1.0 if i%2 else .7)
        door(q,dx,400,480,fy-400,opened)
        col(q,INK);q.rectangle(0,fy-8,W,12);q.fill();grad(q,0,fy,0,H,[(0,"#ffd08a"),(1,"#e2935a")]);q.rectangle(0,fy+4,W,H);q.fill();rr(q,dx-110,fy-16,700,64,12);both(q,"#ffe9c4",22)
        r=random.Random(4);col(q,"#c9743f",.35)
        for i in range(46):ell(q,r.random()*W,fy+90+r.random()*560,r.uniform(8,22),5);q.fill()
    paint(c,surf(f"yd{dx}{opened}{fy}",f))
def sunleaf(c,t,a=.16):
    r=random.Random(11);col(c,"#7a2140",a)
    for i in range(20):ell(c,r.random()*1100+18*sin(t*1.3+i),r.random()*560-60,r.uniform(36,74),r.uniform(18,30),r.random()*3+.1*sin(t*1.7+i));c.fill()
    for i in range(2):
        g=C.LinearGradient(0,0,500,900);g.add_color_stop_rgba(0,1,1,.8,.20);g.add_color_stop_rgba(1,1,1,.8,0);c.set_source(g);poly(c,[(100+i*330,-20),(250+i*330,-20),(760+i*330,1290),(520+i*330,1290)]);c.fill()
def star5(c,x,y,r,k,rot=0):
    poly(c,[(x+(r if i%2==0 else r*.45)*sin(i*pi/5+rot),y-(r if i%2==0 else r*.45)*cos(i*pi/5+rot)) for i in range(10)]);both(c,k,12)
def u(t,sc):return (t-ST[sc])/(EN[sc]-ST[sc])
def blink(t,o=0):return (t+o)%2.3<.11
def s1(c,t):
    """goat face to face with us, chewing a flower, the brass key swings on her red ribbon; the hammer leans in from the side"""
    p=u(t,1);yard(c,t,620,fy=1330);sunleaf(c,t);c.save();zoom(c,1+.06*ease(p),420,1000)
    def fl(q,ch):line_(q,[(10+ch,-14),(60+ch*2,6),(120+ch*3,-6),(160+ch*4,-40)],"#3f9a3a",10,7);[(ell(q,168+ch*4+26*cos(a),-52+26*sin(a),19,19),both(q,"#ff5fa2",9)) for a in(0,1.26,2.5,3.77,5.0)];circ(q,168+ch*4,-52,13);col(q,GOLD);q.fill()
    goat(c,400,960,1.02,t,tilt=.04*sin(t*3),chew=t*9,look=(.5,.0) if t>1.1 else (0,0),shut=blink(t,.9),bite=fl)
    key(c,400,1170,.92,rot=.20*sin(t*4.4),talk=0,mood=1,look=(.5,-.5) if t>.5 else (0,0),shut=blink(t,.4))
    c.restore();hammer(c,905-20*ease(t/.4),985,.98,rot=-.16+.03*sin(t*9),talk=max(lip(t,"H"),.7 if t<.12 else 0),brow=-.8,look=(-1,.35),arms=((-215,120+10*sin(t*9)),None))
    c.save();c.translate(540,300);c.rotate(-.025);text(c,"बकरी के गले में",0,-62,122,1060,fg="#ffffff",st="#8c0f3c",stroke=22);text(c,"चाबी क्यों?",0,112,176,1060,fg="#ffe14d",st="#8c0f3c",stroke=24);c.restore()
def s2(c,t):
    """नानी empties her bag at the locked door; the goat with the key stands right behind her"""
    p=u(t,2);e=t-ST[2];yard(c,t,300);sunleaf(c,t);zoom(c,1.02+.05*ease(p),600,900)
    lock(c,560,610,.40,t,lids=.45)
    goat(c,815,850,.80,t,tilt=-.10+.04*sin(t*4),chew=t*10,look=(-.7,.5));key(c,815,1018,.74,rot=.28*sin(t*9),talk=lip(t,"K"),mood=.6,look=(-.8,-.2),brow=-.5,arms=((-150,-90+26*sin(t*18)),(150,-90-26*sin(t*18))))
    nani(c,330,830,1.02,t,tilt=.05*sin(t*6),mood=-.7,brow=-.9,look=(.1,1))
    sh=10*sin(t*26);c.save();c.translate(330+sh,1210);rr(c,-190,-90,380,290,60);both(c,"#e3264f",24);line_(c,[(-130,-80),(-130,-230),(130,-230),(130,-80)],"#a3123a",18,9);motif(c,0,70,1.5,"#ffd9a0");ell(c,0,-88,170,34);both(c,"#6b0f2c",18);c.restore()
    for m in(-1,1):line_(c,[(330+m*190,960),(330+m*300,1060),(330+m*190,1090),(330+m*80+sh,1118)],"#d09a6a",50,10);line_(c,[(330+m*190,960),(330+m*236,1010),(330+m*240,1020),(330+m*236,1046)],"#7a2fb0",84,10)
    for i in range(6):   # things fly out of the bag
        q=(e*1.1+i/6)%1;X=330+(-1 if i%2 else 1)*(150+70*(i//2))*q**.7;Y=1100-(700+120*(i%3))*q*(1-q)*1.1+120*q;k=i%3;c.save();c.translate(X,Y);c.rotate(t*5+i);c.scale(.9*min(1,q*6),.9*min(1,q*6)+.01)
        if k==0:rr(c,-40,-24,80,48,10);both(c,"#35c4e8",13)
        elif k==1:circ(c,0,0,30);both(c,"#ff9f1f",13)
        else:rr(c,-26,-44,52,88,20);both(c,"#ffffff",13);circ(c,0,-8,10);col(c,"#e3264f");c.fill()
        c.restore();c.new_path()
def bigdoor(c):
    def f(q):
        grad(q,0,0,0,H,[(0,TQ),(1,"#0a6f7c")]);q.paint()
        for m in(0,1):
            for i in range(4):
                X=60+m*560;rr(q,X,-120+i*540,400,460,24);both(q,TQ2,22);rr(q,X+56,-64+i*540,288,348,18);both(q,TQ,16);motif(q,X+200,110+i*540,2.1,"#7fe0d6")
                for a in(0,1):
                    for b_ in(0,1):circ(q,X+34+a*332,-86+i*540+b_*392,17);both(q,GOLD,10)
        col(q,INK);q.rectangle(532,0,16,H);q.fill()
        rr(q,250,560,580,86,30);both(q,STEEL2,26)
        for X in(300,780):circ(q,X,603,15);both(q,STEEL,9)
    paint(c,surf("bd",f))
def s3(c,t):
    """close on the big sleepy lock; the hammer winds up"""
    p=u(t,3);e=t-ST[3];D=EN[3]-ST[3];bigdoor(c);zoom(c,1+.07*ease(p),540,800)
    lock(c,430,900,1.12,t,lids=.62 if e<.7 else .35,mood=-.1,look=(.9,-.3))
    w=ease(e/.3);a=lerp(.5,.10,w)+.05*sin(t*14);hit=clamp((e-(D-.16))/.16);a=lerp(a,.75,ease((e-D+.5)/.3))-1.0*hit
    hammer(c,lerp(1250,860,w)-90*hit,lerp(500,700,w),1.12,rot=a,talk=lip(t,"H"),brow=.9,mood=.8,look=(-.8,.4),arms=((-170,70),(190,40+14*sin(t*12))))
    if hit<=0:
        for i in range(3):c.set_line_width(12);c.set_line_cap(1);col(c,"#ffffff",.7*w);c.new_path();c.arc(860,900,520+i*50,-1.1-.1*i,-.75);c.stroke()
def s4(c,t):
    """clang: he bounces off, the lock has not even moved"""
    p=u(t,4);e=t-ST[4];bigdoor(c);k=math.exp(-e*3.2);c.translate(26*k*sin(e*70),14*k*cos(e*61))
    if e<.28:
        star5(c,700,800,520*(.6+e*2),"#ffffff",.2);star5(c,700,800,360*(.6+e*2),GOLD,.5)
    lock(c,400,900,1.12,t,rot=.05*k*sin(e*50),lids=.55,mood=.8,look=(.9,0))
    hammer(c,820+150*ease(e/.2)*.3+20*k*sin(e*80),760,1.10,rot=.20+.10*sin(t*5)+.12*k*sin(e*66),talk=lip(t,"H"),dizzy=1,t=t,brow=-1,mood=-1,arms=((-200,-60),(215,-60)))
    for i in range(5):a=t*3.4+i*1.257;star5(c,800+270*cos(a),420+60*sin(a),34+10*sin(a),GOLD if i%2 else "#ffffff",t*2)
def s5(c,t):
    """the goat lifts the key to the lock: in, turn, click"""
    p=u(t,5);e=t-ST[5];bigdoor(c);op=ease((e-1.22)/.16)
    if op>0:glow(c,540,760,1000,"#fff0a8",.75*op);rays(c,540,720,t,.28*op)
    zoom(c,1+.05*ease(p),540,900);r=ease(e/.5);y=lerp(1420,1080,r)-54*ease((e-.5)/.18);tu=clamp((e-.78)/.4);sx=cos(tu*pi)
    lock(c,540,560,1.0,t,rot=.03*sin(t*40)*(0<tu<1),opened=op,lids=.5*(1-op),mood=.2+.8*op,look=(0,.8))
    line_(c,[(540,y+110),(500,y+190),(300,y+120),(250,1330)],"#e3264f",26,9)
    key(c,540,y-0,.92,up=True,sx=sx if abs(sx)>.25 else .25,talk=lip(t,"K"),mood=1,look=(0,-.9),brow=.2)
    goat(c,235,1500-30*r,.86,t,tilt=.20,chew=0,look=(.8,-.9))
    hammer(c,965,1130,.60,rot=.10+.03*sin(t*8),brow=-1,mood=-.5,look=(-.9,-.5),dizzy=0,arms=((-130,0),(150,0)) if op>.3 else None,talk=.8*op)
def s6(c,t):
    """first his memory: he ties the ribbon; then the door is open and नानी throws up her hands"""
    e=t-ST[6];D=EN[6]-ST[6];cut=D*.47
    if e<cut:
        def f(q):grad(q,0,0,0,H,[(0,"#ffe7a6"),(.7,"#ffc27a"),(1,"#f39a5c")]);q.paint();glow(q,540,500,800,"#fffbe0",.9);[motif(q,80+i*230,180+(i%2)*80,1.2,"#ffffff") for i in range(5)]
        paint(c,surf("mem",f));zoom(c,1.02+.05*ease(e/cut),540,1000)
        goat(c,690,860,1.06,t,tilt=-.10+.03*sin(t*4),happy=True,chew=t*6);key(c,690,1110,.72,rot=.10*sin(t*7),mood=1,happy=e>.8,look=(-.6,-.4))
        w=26*sin(t*13)
        for m in(-1,1):   # bow being tied
            c.save();c.translate(690,1008);c.rotate(m*.1+.05*sin(t*13));c.new_path();c.move_to(0,0);c.curve_to(m*40,-70,m*140,-70,m*130,0);c.curve_to(m*140,60,m*40,50,0,0);c.close_path();both(c,"#e3264f",18);c.restore()
        circ(c,690,1008,24);both(c,"#a3123a",13)
        golu(c,285,930,1.06,t,tilt=.10+.03*sin(t*5),talk=lip(t,"B"),look=(.9,.3));
        line_(c,[(430,1060),(520,1150),(560,1110),(588+w*.5,1030)],"#a96b42",48,10);circ(c,588+w*.5,1024,38);both(c,"#a96b42",18);line_(c,[(160,1060),(260,1330),(520,1300),(640-w*.5,1066)],"#a96b42",48,10);circ(c,640-w*.5,1060,38);both(c,"#a96b42",18)
        g=C.RadialGradient(540,860,620,540,860,1150);g.add_color_stop_rgba(0,1,1,1,0);g.add_color_stop_rgba(1,1,1,.95,.95);c.set_source(g);c.paint()
    else:
        q=(e-cut)/(D-cut);yard(c,t,300,opened=1);glow(c,540,800,620,"#fff2b0",.7);zoom(c,1.05+.05*ease(q),480,900)
        b=-20*abs(sin(t*6))
        nani(c,290,735,1.0,t,tilt=.06*sin(t*5),mood=1,brow=-.7,look=(.9,.1),hands=((-250,-60+16*sin(t*9)),None),talk=.0)
        goat(c,650,960,.80,t,tilt=.05*sin(t*5),happy=True,chew=t*9);key(c,650,1135,.68,rot=.2*sin(t*8),mood=1,happy=True)
        golu(c,930,1040+b,.74,t,tilt=-.08,talk=lip(t,"B"),look=(-.8,-.5),hands=((-215,70),None))
def s7(c,t):
    """a hug of three, the key between them says the thought"""
    p=u(t,7);e=t-ST[7]
    def f(q):grad(q,0,0,0,H,[(0,"#ffcf5a"),(.6,"#ff9a5a"),(1,"#f26a6a")]);q.paint()
    paint(c,surf("hug",f));rays(c,540,820,t,.22);glow(c,540,820,720,"#fff6c8",.8);zoom(c,1+.06*ease(p),540,1000);sw=.02*sin(t*2.6)
    for i in range(7):q=(e*.4+i/7)%1;motif(c,90+i*150+26*sin(t*2+i),1250-1150*q,.02+.88*sin(pi*q),"#ffffff")
    goat(c,540,640,.86,t,tilt=sw*2,happy=True,ribbon=False,body=1)
    nani(c,255,850,1.0,t,tilt=.16+sw,happy=True,mood=1,brow=-.5,tear=1);golu(c,838,900,.96,t,tilt=-.16+sw,happy=True,brow=-.5)
    k=ease(e/.25);glow(c,540,1120,330,"#fff8cf",.95);line_(c,[(430,800),(470,900),(510,960),(540,1010)],"#e3264f",24,8);line_(c,[(650,800),(610,900),(570,960),(540,1010)],"#e3264f",24,8)
    key(c,540,1100-20*sin(pi*clamp(e/.35)),(.66+.3*k),rot=.07*sin(t*3.4),talk=lip(t,"K"),mood=1,look=(0,0),brow=-.2,arms=((-205,-50+14*sin(t*6)),(205,-50-14*sin(t*6))))
def s8(c,t):
    """the goat nibbles the hammer's wooden handle"""
    global BITEBG
    p=u(t,8);e=t-ST[8];yard(c,t,-190);sunleaf(c,t);zoom(c,1.03+.05*ease(p),540,950)
    j=10*sin(t*24)
    goat(c,345,1120,1.16,t,tilt=.10+.03*sin(t*12),chew=t*13,look=(.9,-.7) if e<1.6 else (0,0),happy=False)
    key(c,345,1385,.62,rot=.16*sin(t*8),mood=1,happy=True)
    # the hammer hangs across her mouth, held by the handle
    hammer(c,790+j,690+.4*j,1.02,rot=.72+.03*sin(t*24),talk=lip(t,"H"),brow=-1,mood=-1,look=(-.8,.8),arms=((-170,-10+30*sin(t*20)),(190,10-30*sin(t*20))))
    c.save();c.translate(345,1120);c.rotate(.10);c.scale(1.16,1.16);ch=sin(t*13)*12;c.new_path();c.move_to(-60+ch,-34);c.curve_to(-40,-62,60,-70,98+ch,-40);c.curve_to(100,-6,60,2,20,0);c.curve_to(-30,2,-60,-10,-60+ch,-34);c.close_path();both(c,"#ffd3c4",18);c.restore();c.new_path()
    r=random.Random(int(t*9))
    for i in range(7):q=(t*2+i/7)%1;X=420+(i-3)*60*q*1.6;Y=1120+320*q*q-130*q;c.save();c.translate(X,Y);c.rotate(t*8+i);rr(c,-16,-7,32,14,4);both(c,WOOD,8);c.restore()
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
