# Synthesizes the soundtrack: rising whoosh while the capsule assembles, a lock impact, then a pulse bed with crackle as bacteria burst.
import numpy as np, wave
sr=44100; D=9.7; N=int(sr*D); a=np.zeros(N); rng=np.random.default_rng(3)
def add(t0,s,amp=1.0):
    i=int(t0*sr); e=min(N,i+len(s))
    if 0<=i<N: a[i:e]+=amp*s[:e-i]
def whoosh(t0,dur,amp):
    n=int(sr*dur); t=np.arange(n)/sr; x=rng.standard_normal(n); y=np.zeros(n); p=q=0.0
    for i in range(n):
        k=0.02+0.35*(i/n)**2; p+=k*(x[i]-p); q+=0.01*(x[i]-q); y[i]=p-q
    add(t0,y*(t/dur)**2*np.exp(-np.maximum(0,t-dur*0.94)/0.02),amp)
def impact(t0,amp,f=48):
    n=int(sr*1.8); t=np.arange(n)/sr
    s=np.sin(2*np.pi*f*t*(1+1.2*np.exp(-t/0.05)))*np.exp(-t/0.4)+0.25*rng.standard_normal(n)*np.exp(-t/0.05)
    s+=0.2*(np.sin(2*np.pi*880*t)+0.6*np.sin(2*np.pi*1320*t))*np.exp(-t/0.6)
    add(t0,s,amp)
def blip(t0,f,amp):
    n=int(sr*0.25); t=np.arange(n)/sr; add(t0,np.sin(2*np.pi*f*t)*np.exp(-t/0.05),amp)
def pop(t0,amp):
    n=int(sr*0.5); t=np.arange(n)/sr
    add(t0,rng.standard_normal(n)*np.exp(-t/0.06)+np.sin(2*np.pi*90*t*(1+np.exp(-t/0.03)))*np.exp(-t/0.12),amp)
whoosh(0.3,2.6,0.55); impact(2.95,0.7)
t=np.arange(N)/sr
# pulse bed (8th notes at 120 bpm) from the cut to the bacteria scene
for k in np.arange(4.8,D,0.25):
    n=int(sr*0.22); tt=np.arange(n)/sr; add(k,np.sin(2*np.pi*55*tt)*np.exp(-tt/0.07),0.28)
impact(4.8,0.45,40)
for k in np.arange(5.0,8.2,0.125): blip(k,[1318,1568,1976,2349][int(rng.integers(4))],0.05)   # molecules attaching
for k in [7.6,8.0,8.3,8.55,8.8,9.0,9.15,9.3]: pop(k,0.35)                                     # cell walls rupture
a+=0.03*(np.sin(2*np.pi*55*t)+0.6*np.sin(2*np.pi*82.5*t))
a*=np.minimum(1,np.minimum(t/0.2,(D-t)/0.4)); a=np.tanh(a*1.3); a/=np.abs(a).max()/0.9
w=wave.open('audio.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a*32767).astype(np.int16).tobytes()); w.close()
