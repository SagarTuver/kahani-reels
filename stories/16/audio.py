import numpy as np,soundfile as sf,json
from scipy.signal import butter,lfilter
from script import S,MOOD,TURN,SFX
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
# music: tanpura drone, plucked string in a minor folk scale, soft dholak; thins out before the reveal
def string_(m,d=1.1,seed=0):
    N=int(sr/hz(m));L=int(d*sr);buf=np.random.default_rng(seed+m).uniform(-1,1,N);buf=np.convolve(np.r_[buf,buf[:4]],np.ones(5)/5,'valid');b_=np.zeros(N+1);b_[1]=0
    y=lfilter([1],np.r_[1,np.zeros(N-1),-.498,-.498],np.r_[buf,np.zeros(L-N)]);z=q(d);return y[:len(z)]*np.minimum(1,(d-z)/.1)
def dha(lo=1):z=q(.28);return np.sin(2*np.pi*((78 if lo else 210)*z+(26 if lo else 0)*(1-np.exp(-z*30))/30*6))*np.exp(-z*(14 if lo else 32))
MEL=[69,71,72,76,74,72,71,67,69,72,71,69,67,64,67,69]
FUN=[69,73,76,73,78,76,73,71,69,71,73,76,73,71,69,64]  # brighter and quicker once the minister starts his trick
for k_ in np.arange(0,T,2.0):
    for m,o in((45,0),(52,.5),(57,1.0),(57,1.5)):add(mus,string_(m,2.2),k_+o,.16)
b=.25;i=0;x=.05
while x<T:
    calm=scs[2]<=x<scs[3] or scs[4]<=x<scs[5]-1 or x>scs[8]+.3;fun=scs[5]-.2<=x<=scs[8]+.3;b=.2 if fun else .25
    if i%(4 if calm else 2)==0:add(mus,string_((FUN if fun else MEL)[(i//2)%16],1.0),x,.42 if not calm else .3)
    if not calm:
        if i%8 in(0,3,6):add(mus,dha(1),x,.34)
        if i%8 in(2,5,7):add(mus,dha(0),x,.13)
    x+=b;i+=1
def sfx(k):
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
    if k=="fire":
        z=q(2.2);y=np.zeros(len(z))
        for o in np.sort(rng.uniform(0,2,34)):y+=np.where(z>o,np.exp(-(z-o).clip(0)*rng.uniform(90,240)),0)*rng.normal(size=len(z))*rng.uniform(.3,1)
        return y*.9
    if k=="steps":z=q(1.6);return sum(np.where(z>o,np.exp(-(z-o).clip(0)*26)*np.sin(2*np.pi*95*(z-o)),0) for o in(0,.3,.6,.9,1.2))*.9
    if k=="hit":z=q(.35);return np.sin(2*np.pi*(90*z-60*z*z))*np.exp(-z*12)+.3*rng.normal(size=len(z))*np.exp(-z*50)
    z=q(.5);B,A=butter(2,[350/(sr/2),1800/(sr/2)],'band');return lfilter(B,A,rng.normal(size=len(z)))*np.sin(np.pi*z/.5)**2
for s,k in SFX:add(fx,sfx(k),scs[s]-(.5 if k=="bell" else .12),.3)
rms=lambda z:np.sqrt((z**2)[abs(z)>1e-4].mean());fo=np.minimum(1,(T-np.arange(n)/sr)/.6).clip(0,1)
# cold wind bed under the night scenes; music swells wherever nobody speaks
B_,A_=butter(2,[250/(sr/2),800/(sr/2)],'band');w_=lfilter(B_,A_,rng.normal(size=n));tt=np.arange(n)/sr
night_=np.clip((scs[3]-tt)/.3,0,1)+np.clip((tt-scs[4]+.2)/.2,0,1)*np.clip((scs[5]-tt)/.3,0,1)
w_=w_/rms(w_)*(.6+.4*np.sin(tt*2.1)**2)*night_*.018
env=np.zeros(n)
for g in segs:env[int(max(0,g["t"]-.1)*sr):int((g["t"]+g["d"]+.1)*sr)]=1
k_=int(.25*sr);env=np.convolve(env,np.ones(k_)/k_,'same');duck=1-.55*env
mix=voc/rms(voc)*.13+mus/rms(mus)*.06*duck*fo+w_*duck+fx*1.1
sf.write("mix.wav",np.clip(mix,-.98,.98),sr);print("T",round(T,2),{k:round(z,2) for k,z in scs.items()})
