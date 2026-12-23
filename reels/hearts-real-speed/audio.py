import numpy as np, wave
sr=44100; D=34; a=np.zeros(sr*D)
def thump(t0,f,dec,amp,click=0.0):
    n=int(sr*min(dec*6,2.5)); t=np.arange(n)/sr
    s=np.sin(2*np.pi*f*t*(1+0.6*np.exp(-t/0.03)))*np.exp(-t/dec)
    s+=0.5*np.sin(2*np.pi*2*f*t)*np.exp(-t/(dec*0.6))+0.25*np.sin(2*np.pi*3*f*t)*np.exp(-t/(dec*0.4))
    s+=click*np.sin(2*np.pi*900*t)*np.exp(-t/0.004)
    i=int(t0*sr); e=min(len(a),i+n)
    if i<len(a): a[i:e]+=amp*s[:e-i]
rows=[(2,0.5,45,0.45,1.0,0.6),(30,8.4,60,0.16,0.5,0.25),(70,10.8,80,0.09,0.42,0.1),(1200,12.6,240,0.012,0.10,0.0),(1500,14.9,420,0.008,0.07,0.0)]
for bpm,b0,f,dec,amp,gap in rows:
    P=60/bpm; t=b0
    while t<D:
        thump(t,f,dec,amp,0.3 if bpm<100 else 0.6)
        if gap: thump(t+gap*min(1,P),f*1.25,dec*0.7,amp*0.6,0.2)
        t+=P
t=np.arange(len(a))/sr
a+=0.035*(np.sin(2*np.pi*55*t)+0.6*np.sin(2*np.pi*82.5*t))*(0.7+0.3*np.sin(2*np.pi*0.1*t))
env=np.interp(t,[0,0.3,1.2,20.1,20.6,26.3,26.8,30.4,30.5,31.6,33.2,34],[1,1,.3,.3,1,1,.3,.3,1,.35,.35,.8]); a*=env
fade=np.minimum(1,np.minimum(t/0.3,(D-t)/0.5)); a*=fade
a=np.tanh(a*1.3)*0.8
w=wave.open('audio.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a*32767).astype(np.int16).tobytes()); w.close()
