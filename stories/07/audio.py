import numpy as np,soundfile as sf,json
from scipy.signal import butter,lfilter
from script import S
sr=24000;t=.35;segs=[];v=[]
for i,(sc,tx,p) in enumerate(S):
    a,_=sf.read(f"seg/hm_omega_{i:02d}.wav");segs.append(dict(sc=sc,t=t,d=len(a)/sr,text=tx));v.append((t,a));t+=len(a)/sr+p
T=t;json.dump(dict(T=T,segs=segs),open("tl.json","w"),ensure_ascii=False)
n=int(T*sr)+1;voc=np.zeros(n)
for s,a in v:i=int(s*sr);voc[i:i+len(a)]+=a
scs={}
for s in segs:scs.setdefault(s["sc"],s["t"])
# original score: soft pads + plucks
mus=np.zeros(n);rng=np.random.default_rng(3)
def hz(m):return 440*2**((m-69)/12)
def add(x,s,g):
    i=int(s*sr)
    if i<n:x=x[:n-i];mus[i:i+len(x)]+=x*g
def pad(m,d):
    q=np.arange(int(d*sr))/sr;e=np.minimum(1,q/.9)*np.minimum(1,(d-q)/.9)
    return e*sum(np.sin(2*np.pi*hz(m)*k*(1+x)*q)/k**1.8 for k in(1,2,3) for x in(-.0015,.0015))
def pluck(m,d=1.6):
    q=np.arange(int(d*sr))/sr;return np.minimum(1,q/.006)*np.exp(-q*3.2)*(np.sin(2*np.pi*hz(m)*q)+.35*np.sin(4*np.pi*hz(m)*q)*np.exp(-q*4)+.12*np.sin(6*np.pi*hz(m)*q)*np.exp(-q*8))
sad=[[64,67,71],[60,64,67],[57,60,64],[59,63,66]];hop=[[60,64,67],[67,71,74],[64,67,71],[60,65,69]]
b=.74;x=0;i=0
while x<T:
    up=x>=segs[8]['t']-.3;sadz=scs[4]-.3<=x<scs[6]-.3;big=x>=segs[8]['t']-.3
    ch=(hop if (up or x<0) else sad)[i%4]
    for m in ch:add(pad(m,4*b+.9),x,.05 if not big else .075)
    add(pad(ch[0]-12,4*b+.9),x,.07)
    seq=[0,1,2,1,2,1,0,2] if not sadz else [0,2]
    st=4*b/len(seq)
    for j,k in enumerate(seq):add(pluck(ch[k]+12+(12 if big and j%2 else 0)),x+j*st,.07 if not big else .11)
    x+=4*b;i+=1
def whoosh(s,d,g):
    q=np.arange(int(d*sr))/sr;y=rng.normal(size=len(q));B,A=butter(2,[350/(sr/2),1400/(sr/2)],'band');add(lfilter(B,A,y)*np.sin(np.pi*q/d)**2,s,g)
whoosh(0,.8,.18);whoosh(scs[2]-.2,.7,.2);whoosh(scs[4]-.2,.8,.25);whoosh(scs[6]-.3,.8,.35);whoosh(segs[8]["t"]-.4,1.0,.22)
# old clock: soft tick-tock while she sleeps, a short bell when the alarm is remembered
for m,s in enumerate(np.arange(scs[5]-.1,scs[6]+segs[6]["d"],.5)):
    q=np.arange(int(.05*sr))/sr;add(np.sin(2*np.pi*(1900 if m%2 else 1500)*q)*np.exp(-q*130),s,.16)
a=scs[7]-.1
for s in np.arange(a,a+.75,.062):
    q=np.arange(int(.22*sr))/sr;add((np.sin(2*np.pi*2350*q)+.6*np.sin(2*np.pi*3170*q))*np.exp(-q*26),s,.035)
fo=np.minimum(1,(T-np.arange(n)/sr)/1.4).clip(0,1)
rms=lambda z:np.sqrt((z**2)[abs(z)>1e-4].mean())
mix=voc/rms(voc)*.13+mus/rms(mus)*.021*fo
B,A=butter(1,.002);sf.write("mix.wav",np.clip(mix,-.98,.98),sr);print("T",T,scs,abs(mix).max())
