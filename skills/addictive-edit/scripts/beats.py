# Finds tempo, beat times and the biggest hits in a track. Usage: beats.py in.wav out.json
import sys,json,numpy as np
from scipy.io import wavfile; from scipy.signal import stft
sr,x=wavfile.read(sys.argv[1]); x=x.astype(float); x=x.mean(1) if x.ndim>1 else x; x/=abs(x).max()
hop=480; f,t,Z=stft(x,sr,nperseg=2048,noverlap=2048-hop); M=np.log1p(100*abs(Z)); flux=np.maximum(0,np.diff(M,axis=1))
env=flux.sum(0)+2*flux[f<160].sum(0)*(len(f)/max(1,(f<160).sum()))*0.3; env=env-np.convolve(env,np.ones(100)/100,'same'); env=np.maximum(0,env); fr=sr/hop
best=None
for bpm in np.arange(80,170,0.05):
    per=60/bpm*fr; n=int(len(env)/per)-1; ph=np.arange(0,per,1.0)
    idx=(ph[:,None]+np.arange(n)*per); s=env[np.minimum(idx.astype(int),len(env)-1)].mean(1); k=s.argmax()
    if best is None or s[k]>best[0]: best=(s[k],bpm,ph[k]/fr)
_,bpm,ph=best; dur=len(x)/sr; b=[round(ph+i*60/bpm,3) for i in range(int((dur-ph)*bpm/60))]
low=(abs(Z)[f<160]**2).sum(0); e=[float(low[int(a*fr):int((a+.15)*fr)].mean()) if a<dur-.2 else 0 for a in b]; m=max(e)
rms=[round(float(np.sqrt((x[int(s*sr):int((s+1)*sr)]**2).mean())),3) for s in range(int(dur))]
json.dump({'bpm':round(float(bpm),2),'beats':b,'kick':[round(v/m,2) for v in e],'loudness_per_second':rms},open(sys.argv[2],'w')); print(sys.argv[1],round(float(bpm),2),b[:4],rms)
