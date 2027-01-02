import numpy as np,soundfile as sf,json
from scipy.signal import butter,lfilter
from script import S,SFX,PRE
sr=24000;t=.12;segs=[];v=[]
for i,(sc,tx,p,who) in enumerate(S):
    t+=PRE.get(sc,0);a,_=sf.read(f"seg/l_{i:02d}.wav");segs.append(dict(sc=sc,t=t,d=len(a)/sr,text=tx,who=who));v.append((t,a));t+=len(a)/sr+p
T=t;json.dump(dict(T=T,segs=segs),open("tl.json","w"),ensure_ascii=False)
n=int(T*sr)+1;voc=np.zeros(n);mus=np.zeros(n);fx=np.zeros(n);rng=np.random.default_rng(3)
for s,a in v:i=int(s*sr);a=a[:n-i];voc[i:i+len(a)]+=a
scs={}
for s in segs:scs.setdefault(s["sc"],s["t"])
def hz(m):return 440*2**((m-69)/12)
def add(b,x,s,g):
    i=max(0,int(s*sr))
    if i<n:x=x[:n-i];b[i:i+len(x)]+=x*g
def q(d):return np.arange(int(d*sr))/sr
def pluck(m,d=.5,k=9):z=q(d);return np.minimum(1,z/.004)*np.exp(-z*k)*(np.sin(2*np.pi*hz(m)*z)+.4*np.sin(4*np.pi*hz(m)*z))
def pad(m,d):z=q(d);return np.minimum(1,z/.5)*np.minimum(1,(d-z)/.5)*sum(np.sin(2*np.pi*hz(m)*h*z)/h**1.8 for h in(1,2,3))
def shift(a,r):return np.interp(np.arange(0,len(a),r),np.arange(len(a)),a)
def string_(m,d=1.1,seed=0):
    N=int(sr/hz(m));L=int(d*sr);buf=np.random.default_rng(seed+m).uniform(-1,1,N);buf=np.convolve(np.r_[buf,buf[:4]],np.ones(5)/5,'valid');b_=np.zeros(N+1);b_[1]=0
    y=lfilter([1],np.r_[1,np.zeros(N-1),-.498,-.498],np.r_[buf,np.zeros(L-N)]);z=q(d);return y[:len(z)]*np.minimum(1,(d-z)/.1)
def dha(lo=1):z=q(.28);return np.sin(2*np.pi*((78 if lo else 210)*z+(26 if lo else 0)*(1-np.exp(-z*30))/30*6))*np.exp(-z*(14 if lo else 32))
def flute(m,d):
    z=q(d);ph=2*np.pi*hz(m)*z+.05*hz(m)/40*np.sin(2*np.pi*5.2*z)*np.minimum(1,z/.3);e=np.minimum(1,z/.07)*np.minimum(1,(d-z)/.12)
    return e*(np.sin(ph)+.25*np.sin(2*ph)+.03*rng.normal(size=len(z)))
# music: sea song in A minor, 12/8 guitar with a low drum; it opens to C major with flute when the kite climbs (5) and blooms at the reunion (7)
def gtr(m,d=1.3):return string_(m,d)+.35*pluck(m,d,5)
AM=[(57,60,64),(53,57,60),(55,59,62),(52,56,59)];CM=[(60,64,67),(55,59,62),(57,60,64),(53,57,60)];ARP=(0,1,2,1,2,1)
TUNE=[(76,3),(79,2),(76,1),(74,3),(71,3),(72,2),(74,1),(76,2),(72,1),(69,3),(72,3)]
t5,t7,t9=scs[5]-.1,scs[7]-.1,scs[9]-.1;x=.05;i=0
while x<T:
    up=x>=t5;b=.17;k=(i//6)%4;ch=(CM if up else AM)[k]
    add(mus,gtr(ch[ARP[i%6]]+(12 if up else 0),.9),x,.5)
    if i%6==0:
        add(mus,pluck(ch[0]-24,.9,4),x,.8);add(mus,dha(1),x,.5)
        for m_ in ch:add(mus,pad(m_,6*b+.5),x,.11 if up else .05)
    if i%6==3:add(mus,dha(0),x,.14);add(mus,pluck(ch[0]-17,.6,6),x,.4)
    if x>=t7 and i%3==2:add(mus,dha(0),x,.10)
    x+=b;i+=1
for a0,a1,oc,g in((t5,t9,0,.26),(t9,T,12,.16)):
    x=a0
    for m_,l_ in TUNE*3:
        if x+l_*.17>a1:break
        add(mus,flute(m_+oc,max(.3,l_*.17)),x,g);x+=l_*.17
# surf: two slow waves of filtered noise through the whole reel
z=np.arange(n)/sr;B,A=butter(2,[250/(sr/2),1500/(sr/2)],'band');surf=lfilter(B,A,rng.normal(size=n))*(.35+.65*np.sin(2*np.pi*z/4.6+.6)**2)*.07
def sfx(k):
    if k=="foghorn":z=q(1.5);return sum(np.sin(2*np.pi*92*h*z)/h for h in range(1,7))*np.minimum(1,z/.15)*np.minimum(1,(1.5-z)/.5)*.3
    if k in("scribble","rub"):
        d=1.7;z=q(d);B,A=butter(2,([1800/(sr/2),6000/(sr/2)] if k=="scribble" else [300/(sr/2),1700/(sr/2)]),'band');return lfilter(B,A,rng.normal(size=len(z)))*(np.abs(np.sin(2*np.pi*(4.8 if k=="scribble" else 1.6)*z))**1.5)*np.minimum(1,(d-z)/.3)*(.55 if k=="scribble" else .9)
    if k=="horn":z=q(.55);e=np.where(((z<.16)|(z>.24))&(z<.5),1,0);e=np.convolve(e,np.ones(200)/200,'same');return e*sum(np.sin(2*np.pi*f*h*z)/h for f in(415,523) for h in(1,2,3))*.3
    if k=="zoom":z=q(1.6);f=np.cumsum(np.interp(z,[0,.5,1.6],[90,190,70]))/sr;B,A=butter(2,[300/(sr/2),2500/(sr/2)],'band');return (.5*sum(np.sin(2*np.pi*f*h)/h for h in range(1,6))+lfilter(B,A,rng.normal(size=len(z))))*np.sin(np.pi*z/1.6)**1.3*.8
    if k=="cricket":z=q(2.2);return np.sin(2*np.pi*4300*z)*(np.sin(2*np.pi*28*z)>0)*((z*1.9)%1<.35)*.16
    if k=="splash":z=q(.8);B,A=butter(2,[400/(sr/2),3200/(sr/2)],'band');return lfilter(B,A,rng.normal(size=len(z)))*np.minimum(1,z/.02)*np.exp(-z*6)*1.3
    if k=="mew":
        z=q(1.5);o_=0
        for o,d_,f0 in((.15,.42,820),(.62,.3,1010),(.95,.45,900)):
            w_=((z-o)/d_).clip(0,1);f=f0*(1+.28*np.sin(np.pi*w_)-.15*w_);ph=2*np.pi*np.cumsum(f)/sr;o_=o_+np.sin(np.pi*w_)**.8*(np.sin(ph)+.5*np.sin(2*ph)+.3*np.sin(3*ph))
        return o_*.3
    if k=="creak":z=q(.7);f=np.cumsum(140+90*z+25*np.sin(2*np.pi*3*z))/sr;B,A=butter(2,[500/(sr/2),2400/(sr/2)],'band');return lfilter(B,A,np.sign(np.sin(2*np.pi*f)))*np.sin(np.pi*z/.7)*.7
    if k=="patter":z=q(1.0);return sum(np.where(z>o,np.exp(-(z-o).clip(0)*40)*np.sin(2*np.pi*190*(z-o)),0) for o in(0,.14,.28,.42,.56))*.9
    if k=="rise":z=q(1.9);return sum(np.where(z>o,np.exp(-(z-o).clip(0)*6)*np.sin(2*np.pi*f*(z-o)),0) for o,f in zip(np.arange(8)*.21,(523,587,659,784,880,1047,1175,1319)))*.3
    if k=="page":z=q(.6);B,A=butter(2,[1500/(sr/2),6000/(sr/2)],'band');return lfilter(B,A,rng.normal(size=len(z)))*np.sin(np.pi*z/.6)**3*.9
    if k=="chirp":z=q(.5);return sum(np.where((z>o)&(z<o+.09),np.sin(2*np.pi*(3200*(z-o)+9000*(z-o)**2))*np.sin(np.pi*((z-o)/.09).clip(0,1)),0) for o in(0,.13,.3))*.35
    if k=="drop":z=q(.9);return sum(np.where(z>o,np.exp(-(z-o).clip(0)*18)*np.sin(2*np.pi*(700*(z-o)+900*(z-o)**2)),0) for o in(0,.5))*.35
    if k=="steps":z=q(1.3);return sum(np.where(z>o,np.exp(-(z-o).clip(0)*22)*np.sin(2*np.pi*85*(z-o)),0) for o in(0,.4,.8))*1.2
    if k=="grow":z=q(1.5);return np.sin(2*np.pi*(300*z+260*z*z))*np.sin(np.pi*z/1.5)**2*.3+sum(np.where(z>o,np.exp(-(z-o).clip(0)*8)*np.sin(2*np.pi*f*(z-o)),0) for o,f in((1.05,1175),(1.12,1480),(1.19,1760)))*.35
    if k=="tick":z=q(1.2);return sum(np.where(z>o,np.exp(-(z-o).clip(0)*120)*np.sin(2*np.pi*(2400 if n_%2 else 1900)*(z-o)),0) for n_,o in enumerate((0,.25,.5,.75,1.0)))*.5
    if k=="whirl":z=q(1.5);B,A=butter(2,[500/(sr/2),2200/(sr/2)],'band');return lfilter(B,A,rng.normal(size=len(z)))*np.sin(np.pi*z/1.5)*(.55+.45*np.sin(2*np.pi*(2*z+2.2*z*z)))*1.2
    if k=="door":
        z=q(1.3);f=lambda h,o:np.where(z>o,np.exp(-(z-o).clip(0)*3.5)*(np.sin(2*np.pi*h*(z-o))+.3*np.sin(4*np.pi*h*(z-o))),0);return .7*(f(1175,0)+f(932,.3))
    if k=="stick":z=q(1.6);return sum(np.where(z>o,np.exp(-(z-o).clip(0)*9)*np.sin(2*np.pi*f*(z-o)),0) for o,f in((1.0,1397),(1.07,1760),(1.14,2093),(1.21,2794)))*.5
    if k=="ring":z=q(1.9);return np.where(z>.75,1,0)*np.minimum(1,(1.9-z)/.1)*(np.sin(2*np.pi*2093*z)+.6*np.sin(2*np.pi*2637*z))*(.5+.5*np.sign(np.sin(2*np.pi*17*z)))*.2
    if k=="flap":z=q(.7);B,A=butter(2,[300/(sr/2),1500/(sr/2)],'band');return lfilter(B,A,rng.normal(size=len(z)))*np.abs(np.sin(2*np.pi*6*z))*np.exp(-z*3)*1.6
    if k=="moo":z=q(1.0);f=np.cumsum(150+30*np.sin(np.pi*z/1.0))/sr;x_=sum(np.sin(2*np.pi*f*h)/h for h in range(1,7));return x_*np.sin(np.pi*z/1.0)**.7*.35
    if k=="pop":z=q(.09);return np.sin(2*np.pi*(500+5000*z)*z)*np.exp(-z*35)*.8
    if k=="boing":z=q(.45);return np.sin(2*np.pi*(190*z+9*np.sin(2*np.pi*9*z)/2/np.pi))*np.exp(-z*7)*.8
    if k=="bell":
        z=q(1.1);f=lambda h,o:np.where(z>o,np.exp(-(z-o).clip(0)*4)*(np.sin(2*np.pi*h*(z-o))+.35*np.sin(4*np.pi*h*(z-o))),0);return .8*(f(1318,0)+f(1046,.32))
    if k=="clink":z=q(.4);return sum(np.where(z>o,np.exp(-(z-o).clip(0)*22)*(np.sin(2*np.pi*2300*(z-o))+.5*np.sin(2*np.pi*3710*(z-o))),0) for o in(0,.13))*.6
    if k=="alarm":z=q(.5);return np.sign(np.sin(2*np.pi*880*z))*.22*((z*8)%1<.5)*np.exp(-z*1.5)
    if k=="yawn":z=q(.5);return np.sin(2*np.pi*(420*z-330*z*z))*np.sin(np.pi*z/.5)*.6
    if k=="ting":z=q(.7);return np.exp(-z*7)*(np.sin(2*np.pi*1568*z)+.3*np.sin(2*np.pi*3136*z))*.45
    if k=="shine":z=q(.7);return sum(np.where(z>o,np.exp(-(z-o).clip(0)*11)*np.sin(2*np.pi*f*(z-o)),0) for o,f in((0,1318),(.07,1661),(.14,1975),(.21,2637)))*.4
    if k=="heart":z=q(.6);return sum(np.where(z>o,np.exp(-(z-o).clip(0)*16)*np.sin(2*np.pi*70*(z-o)),0) for o in(0,.22))*1.1
    if k=="bubble":z=q(.6);return sum(np.where(z>o,np.exp(-(z-o).clip(0)*26)*np.sin(2*np.pi*(f+1800*(z-o))*(z-o)),0) for o,f in((0,420),(.1,560),(.19,480),(.3,700),(.4,620)))*.6
    if k=="wind":z=q(1.1);B,A=butter(2,[300/(sr/2),700/(sr/2)],'band');return lfilter(B,A,rng.normal(size=len(z)))*np.sin(np.pi*z/1.1)**2*1.3
    if k=="coins":z=q(1.2);return sum(np.where(z>o,np.exp(-(z-o).clip(0)*20)*(np.sin(2*np.pi*f*(z-o))+.5*np.sin(2*np.pi*f*1.51*(z-o))),0) for o,f in((0,2500),(.09,3100),(.2,2700),(.29,3400),(.42,2900),(.55,3200),(.72,2600)))*.35
    if k=="morning":z=q(1.6);return sum(np.where(z>o,np.exp(-(z-o).clip(0)*3.5)*np.sin(2*np.pi*f*(z-o)),0) for o,f in((0,880),(.14,1108),(.28,1318),(.42,1760)))*.35
    if k=="dhol":z=q(.9);return sum(np.where(z>o,np.exp(-(z-o).clip(0)*9)*np.sin(2*np.pi*62*(z-o)),0) for o in(0,.16,.34))*1.3
    if k=="mystery":z=q(2.6);return np.minimum(1,z/.3)*np.exp(-z*1.1)*(np.sin(2*np.pi*220*z+2*np.sin(2*np.pi*5*z))+.7*np.sin(2*np.pi*311*z)+.4*np.sin(2*np.pi*622*z))*.4
    if k=="hit":z=q(.35);return np.sin(2*np.pi*(90*z-60*z*z))*np.exp(-z*12)+.3*rng.normal(size=len(z))*np.exp(-z*50)
    z=q(.5);B,A=butter(2,[350/(sr/2),1800/(sr/2)],'band');return lfilter(B,A,rng.normal(size=len(z)))*np.sin(np.pi*z/.5)**2
for s,k in SFX:add(fx,sfx(k),scs[s]-PRE.get(s,0)-.12,.3)
rms=lambda z:np.sqrt((z**2)[abs(z)>1e-4].mean());fo=np.minimum(1,(T-np.arange(n)/sr)/.6).clip(0,1)
# music swells wherever nobody speaks
env=np.zeros(n)
for g in segs:env[int(max(0,g["t"]-.1)*sr):int((g["t"]+g["d"]+.1)*sr)]=1
k_=int(.25*sr);env=np.convolve(env,np.ones(k_)/k_,'same');duck=1-.55*env
mix=voc/rms(voc)*.13+mus/rms(mus)*.06*duck*fo+fx*1.1+surf
sf.write("mix.wav",np.clip(mix,-.98,.98),sr);print("T",round(T,2),{k:round(z,2) for k,z in scs.items()})
