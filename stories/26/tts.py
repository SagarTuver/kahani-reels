import numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from scipy.signal import resample
from script import S,CAST
k=Kokoro("tts/kokoro-v1.0.onnx","tts/voices-v1.0.bin");tot=0
for i,(sc,t,p,who) in enumerate(S):
    c=CAST[who];r=2**(c.get("pitch",0)/12)
    # slower/faster speech first, then resample: pitch moves, length stays
    a,sr=k.create(t,voice=c["voice"],speed=float(np.clip(c.get("speed",1.05)/r,.5,2)),lang="hi")
    if abs(r-1)>.001:a=resample(a,int(len(a)/r)).astype("float32")
    n=np.where(abs(a)>.01)[0];a=a[max(0,n[0]-500):n[-1]+1500];a=a/abs(a).max()*.8
    sf.write(f"seg/l_{i:02d}.wav",a,sr);tot+=len(a)/sr+p
print("total",round(tot,1),"s")
