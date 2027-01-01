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
def string_(m,d=1.1,seed=0):
    N=int(sr/hz(m));L=int(d*sr);buf=np.random.default_rng(seed+m).uniform(-1,1,N);buf=np.convolve(np.r_[buf,buf[:4]],np.ones(5)/5,'valid');b_=np.zeros(N+1);b_[1]=0
    y=lfilter([1],np.r_[1,np.zeros(N-1),-.498,-.498],np.r_[buf,np.zeros(L-N)]);z=q(d);return y[:len(z)]*np.minimum(1,(d-z)/.1)
def dha(lo=1):z=q(.28);return np.sin(2*np.pi*((78 if lo else 210)*z+(26 if lo else 0)*(1-np.exp(-z*30))/30*6))*np.exp(-z*(14 if lo else 32))
def flute(m,d):
    z=q(d);ph=2*np.pi*hz(m)*z+.05*hz(m)/40*np.sin(2*np.pi*5.2*z)*np.minimum(1,z/.3);e=np.minimum(1,z/.07)*np.minimum(1,(d-z)/.12)
    return e*(np.sin(ph)+.25*np.sin(2*ph)+.03*rng.normal(size=len(z)))
# music: a clockwork waltz in F: wood-block tick-tock, marimba bass, music box; when father comes home (scene 7) warm strings and a fuller tune
def block(f):z=q(.07);return np.sin(2*np.pi*f*z)*np.exp(-z*70)
def box(m,d=1.2):z=q(d);return np.minimum(1,z/.003)*np.exp(-z*4.2)*(np.sin(2*np.pi*hz(m)*z)+.35*np.exp(-z*6)*np.sin(2*np.pi*hz(m)*4*z)+.12*np.sin(2*np.pi*hz(m)*2.01*z))
def marimba(m,d=.45):z=q(d);return np.minimum(1,z/.004)*np.exp(-z*9)*(np.sin(2*np.pi*hz(m)*z)+.3*np.exp(-z*25)*np.sin(2*np.pi*hz(m)*3.9*z))
b=.22;x=.05;i=0;CH=[(41,57,60),(38,57,62),(46,58,62),(48,58,64)]
M1=[77,None,81,84,None,81, 77,None,74,77,None,None, 74,None,77,82,None,77, 79,76,None,72,None,None]
while x<scs[7]-.1:
    c3=CH[(i//6)%4]
    add(mus,block(1250 if i%2 else 900),x,.13)
    if i%6==0:add(mus,marimba(c3[0]+12,.6),x,.42)
    if i%6 in(2,4):add(mus,marimba(c3[1],.3),x,.16);add(mus,marimba(c3[2],.3),x,.16)
    if M1[i%24]:add(mus,box(M1[i%24]),x,.15)
    x+=b;i+=1
L2=[(81,3),(84,2),(86,1),(84,3),(81,3),(82,2),(81,1),(79,2),(77,1),(79,6),(77,3),(81,2),(84,1),(89,6)];x=scs[7]+.05;x0=x
for m_,l_ in L2*2:
    if x>T:break
    add(mus,box(m_,1.5),x,.2);add(mus,flute(m_-12,l_*b+.04),x,.09);x+=l_*b
x=x0;i=0
while x<T:
    c3=CH[(i//6)%4]
    if i%6==0:
        add(mus,marimba(c3[0]+12,.8),x,.42)
        for m_ in(c3[0]+12,c3[1],c3[2],c3[1]+12):add(mus,pad(m_,6*b+.5),x,.07)
    if i%6 in(2,4):add(mus,string_(c3[1],.8),x,.2);add(mus,string_(c3[2],.8),x,.2)
    add(mus,block(1250 if i%2 else 900),x,.07)
    x+=b;i+=1
def sfx(k):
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
for s,k in SFX:add(fx,sfx(k),scs[s]-(.5 if k=="bell" else .12),.3)
rms=lambda z:np.sqrt((z**2)[abs(z)>1e-4].mean());fo=np.minimum(1,(T-np.arange(n)/sr)/.6).clip(0,1)
# music swells wherever nobody speaks
env=np.zeros(n)
for g in segs:env[int(max(0,g["t"]-.1)*sr):int((g["t"]+g["d"]+.1)*sr)]=1
k_=int(.25*sr);env=np.convolve(env,np.ones(k_)/k_,'same');duck=1-.55*env
mix=voc/rms(voc)*.13+mus/rms(mus)*.06*duck*fo+fx*1.1
sf.write("mix.wav",np.clip(mix,-.98,.98),sr);print("T",round(T,2),{k:round(z,2) for k,z in scs.items()})
