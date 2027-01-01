import numpy as np,soundfile as sf,json
from scipy.signal import butter,lfilter
from script import S,SFX
sr=24000;t=.12;segs=[];v=[]
for i,(sc,tx,p,who) in enumerate(S):
    a,_=sf.read(f"seg/l_{i:02d}.wav");segs.append(dict(sc=sc,t=t,d=len(a)/sr,text=tx,who=who));v.append((t,a));t+=len(a)/sr+p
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
# music: tiptoeing plucked bass and santoor in a bright pentatonic; from the sunrise (scene 8) bansuri-like lead, pads and dholak
def string_(m,d=1.1,seed=0):
    N=int(sr/hz(m));L=int(d*sr);buf=np.random.default_rng(seed+m).uniform(-1,1,N);buf=np.convolve(np.r_[buf,buf[:4]],np.ones(5)/5,'valid');b_=np.zeros(N+1);b_[1]=0
    y=lfilter([1],np.r_[1,np.zeros(N-1),-.498,-.498],np.r_[buf,np.zeros(L-N)]);z=q(d);return y[:len(z)]*np.minimum(1,(d-z)/.1)
def dha(lo=1):z=q(.28);return np.sin(2*np.pi*((78 if lo else 210)*z+(26 if lo else 0)*(1-np.exp(-z*30))/30*6))*np.exp(-z*(14 if lo else 32))
def flute(m,d):
    z=q(d);ph=2*np.pi*hz(m)*z+.05*hz(m)/40*np.sin(2*np.pi*5.2*z)*np.minimum(1,z/.3);e=np.minimum(1,z/.07)*np.minimum(1,(d-z)/.12)
    return e*(np.sin(ph)+.25*np.sin(2*ph)+.03*rng.normal(size=len(z)))
b=.24;x=.05;i=0;B1=[48,55,52,55,45,52,43,50];M1=[76,None,79,74,None,72,76,None,69,None,72,74,None,67,69,None]
while x<scs[8]-.1:
    hush=scs[6]-.1<=x<scs[7]-.1
    if hush:
        if i%4==0:add(mus,pad([57,60,53,55][(i//4)%4],1.3),x,.12)
        if i%2==0:add(mus,string_([69,72,76,72][(i//2)%4],1.2),x,.35)
    else:
        if i%2==0:add(mus,pluck(B1[(i//2)%8],.3,14),x,.4)
        if M1[i%16]:add(mus,pluck(M1[i%16],.35,13),x,.16)
        if i%4==2:z=q(.05);add(mus,rng.normal(size=len(z))*np.exp(-z*90),x,.06)
    x+=b;i+=1
L2=[(76,2),(79,2),(81,3),(79,1),(76,2),(74,2),(72,4),(74,2),(76,2),(79,4),(81,2),(84,4),(79,4)];x=scs[8]+.25;x0=x
for m_,l_ in L2*2:
    if x>T:break
    add(mus,flute(m_,l_*b+.05),x,.2);x+=l_*b
x=x0;i=0
while x<T:
    if i%8==0:
        for m_ in([48,60,64,67],[53,60,65,69],[45,60,64,69],[48,60,64,67])[(i//8)%4]:add(mus,pad(m_,8*b+.5),x,.06)
    if i%8 in(0,3,6):add(mus,dha(1),x,.25)
    if i%8 in(2,5,7):add(mus,dha(0),x,.1)
    if i%2==0:add(mus,string_([60,64,67,72][(i//2)%4],.9),x,.25)
    x+=b;i+=1
def sfx(k):
    if k=="tick":z=q(1.2);return sum(np.where(z>o,np.exp(-(z-o).clip(0)*120)*np.sin(2*np.pi*(2400 if n_%2 else 1900)*(z-o)),0) for n_,o in enumerate((0,.25,.5,.75,1.0)))*.5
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
for s,k in SFX:add(fx,sfx(k),scs[s]-(.5 if k=="bell" else .12),.3)
rms=lambda z:np.sqrt((z**2)[abs(z)>1e-4].mean());fo=np.minimum(1,(T-np.arange(n)/sr)/.6).clip(0,1)
# music swells wherever nobody speaks
env=np.zeros(n)
for g in segs:env[int(max(0,g["t"]-.1)*sr):int((g["t"]+g["d"]+.1)*sr)]=1
k_=int(.25*sr);env=np.convolve(env,np.ones(k_)/k_,'same');duck=1-.55*env
mix=voc/rms(voc)*.13+mus/rms(mus)*.06*duck*fo+fx*1.1
sf.write("mix.wav",np.clip(mix,-.98,.98),sr);print("T",round(T,2),{k:round(z,2) for k,z in scs.items()})
