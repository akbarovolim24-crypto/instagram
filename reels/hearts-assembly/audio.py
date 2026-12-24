# Synthesizes the soundtrack: assembly whoosh + lock impact per heart, then each heart beating at its real tempo.
import numpy as np, wave
sr=44100; D=34.5; SEG=4.9; CLIP=3.36; N=int(sr*D); a=np.zeros(N); rng=np.random.default_rng(7)
def add(t0,s,amp=1.0):
    i=int(t0*sr); e=min(N,i+len(s))
    if 0<=i<N: a[i:e]+=amp*s[:e-i]
def thump(t0,f,dec,amp,click=0.0):
    n=int(sr*min(dec*6,2.5)); t=np.arange(n)/sr
    s=np.sin(2*np.pi*f*t*(1+0.6*np.exp(-t/0.03)))*np.exp(-t/dec)
    s+=0.5*np.sin(2*np.pi*2*f*t)*np.exp(-t/(dec*0.6))+0.25*np.sin(2*np.pi*3*f*t)*np.exp(-t/(dec*0.4))
    s+=click*np.sin(2*np.pi*900*t)*np.exp(-t/0.004)
    add(t0,s,amp)
def whoosh(t0,dur,amp):
    n=int(sr*dur); t=np.arange(n)/sr; x=rng.standard_normal(n)
    # crude swept band-pass: one-pole low-pass with rising cutoff, minus a slower one
    y=np.zeros(n); z=np.zeros(n); p=q=0.0
    for i in range(n):
        k=0.02+0.35*(i/n)**2; p+=k*(x[i]-p); q+=0.01*(x[i]-q); y[i]=p-q
    add(t0,y*(t/dur)**2*np.exp(-np.maximum(0,t-dur*0.92)/0.02),amp)
def impact(t0,amp):
    n=int(sr*1.6); t=np.arange(n)/sr
    s=np.sin(2*np.pi*48*t*(1+1.2*np.exp(-t/0.05)))*np.exp(-t/0.35)+0.25*rng.standard_normal(n)*np.exp(-t/0.05)
    s+=0.18*(np.sin(2*np.pi*880*t)+0.6*np.sin(2*np.pi*1320*t))*np.exp(-t/0.5)
    add(t0,s,amp)
# bpm, base freq, decay, amp, second-sound gap
rows=[(2,45,0.45,1.0,0.6),(30,60,0.16,0.5,0.25),(70,80,0.09,0.42,0.1),(1200,240,0.012,0.10,0.0),(1500,420,0.008,0.07,0.0)]
for i,(bpm,f,dec,amp,gap) in enumerate(rows):
    t0=i*SEG; whoosh(t0+0.3,2.1,0.5); impact(t0+2.45,0.55)
    P=60/bpm; t=t0+CLIP+0.05
    while t<D:
        thump(t,f,dec,amp,0.3 if bpm<100 else 0.6)
        if gap: thump(t+gap*min(1,P),f*1.25,dec*0.7,amp*0.6,0.2)
        t+=P
t=np.arange(N)/sr
a+=0.035*(np.sin(2*np.pi*55*t)+0.6*np.sin(2*np.pi*82.5*t))*(0.7+0.3*np.sin(2*np.pi*0.1*t))
a*=np.minimum(1,np.minimum(t/0.3,(D-t)/0.5)); a=np.tanh(a*1.3); a/=np.abs(a).max()/0.9
w=wave.open('audio.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a*32767).astype(np.int16).tobytes()); w.close()
