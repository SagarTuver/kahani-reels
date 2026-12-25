import sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from script import S
k=Kokoro("tts/kokoro-v1.0.onnx","tts/voices-v1.0.bin")
print([v for v in k.get_voices() if v[0]=='h'])
for v in ["hm_omega"]:
    allw=[];tot=0
    for i,(sc,t,p) in enumerate(S):
        a,sr=k.create(t,voice=v,speed=.95,lang="hi")
        n=np.where(abs(a)>.01)[0];a=a[max(0,n[0]-600):n[-1]+1800]
        sf.write(f"seg/{v}_{i:02d}.wav",a,sr);tot+=len(a)/sr+p
        allw+=[a,np.zeros(int(p*sr))]
    sf.write(f"seg/{v}_all.wav",np.concatenate(allw),sr);print(v,round(tot,1))
