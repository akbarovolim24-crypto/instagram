# python3 _engine/audio.py <scene dir> : voice + own synthesised bed and effects -> audio.wav
import numpy as np,subprocess,sys,wave
sr=44100;name=sys.argv[1]
CUE={ # (type, time, gain)
'antipodes':(16.8,46.25,[('whoosh',.2,.5),('drill',.95,3.1,.22),('boom',4.16,.8),('splash',5.0,.5),('tick',7.08,.6),('tick',7.84,.6),('tick',8.44,.6),('whoosh',10.45,.4),('chime',11.05,.5),('boom',13.1,.6),('whoosh',14.0,.35)]),
'squad-birthdays':(26,41.2,[('boom',.05,.6),('chime',3.1,.4),('whoosh',4.6,.5)]+[('tick',5.35+i*.1,.25) for i in range(13)]+[('tick',8.15+i*.085,.45) for i in range(16)]+[('boom',9.6,.8),('boom',11.44,.7),('whoosh',11.9,.45)]+[('tick',13.3+i*.1,.2) for i in range(25)]+[('boom',16.65,.8),('chime',16.9,.4)]+[('tick',19.3+i*.06,.2) for i in range(25)]+[('boom',20.9,.7),('whoosh',22.2,.4)]),
'diomede':(22.6,49.0,[('wind',0,22.6,.16),('boom',1.36,.5),('whoosh',2.7,.35),('tick',5.1,.5),('whoosh',6.9,.35),('boom',9.2,.5),('tick',12.3,.5),('boom',13.05,.6),('chime',14.9,.4),('boom',17.75,.8),('whoosh',20.9,.4)])}
D,root,cues=CUE[name];N=int(sr*D);t=np.arange(N)/sr;rng=np.random.default_rng(1)
def band(n,lo,hi):
    F=np.fft.rfft(rng.standard_normal(n));f=np.fft.rfftfreq(n,1/sr);F*=np.exp(-((np.log(np.maximum(f,1))-np.log((lo*hi)**.5))/np.log(hi/lo)*2)**2);x=np.fft.irfft(F,n);return x/np.abs(x).max()
fx=np.zeros(N)
def put(t0,s,g):
    i=int(t0*sr);e=min(N,i+len(s))
    if i<N:fx[i:e]+=g*s[:e-i]
for c in cues:
    k=c[0]
    if k=='whoosh':n=int(1.1*sr);u=np.arange(n)/n;put(c[1]-.35,band(n,300,2500)*np.sin(np.pi*u)**3,c[2]) if c[1]>.35 else put(0,band(n,300,2500)*(1-u)**2,c[2]*.6)
    if k=='boom':u=np.arange(int(2*sr))/sr;put(c[1],np.sin(2*np.pi*(46*u+9*(1-np.exp(-u*18))))*np.exp(-u*2.8),c[2]*.8)
    if k=='tick':u=np.arange(int(.09*sr))/sr;put(c[1],np.sin(2*np.pi*1900*u)*np.exp(-u*70),c[2]*.35)
    if k=='chime':
        u=np.arange(int(2.5*sr))/sr;put(c[1],sum(np.sin(2*np.pi*f*u)*np.exp(-u*(2+i)) for i,f in enumerate((880,1318.5,1760)))/3,c[2]*.5)
    if k=='splash':n=int(1.6*sr);u=np.arange(n)/sr;put(c[1],band(n,500,6000)*np.exp(-u*3),c[2])
    if k=='drill':n=int(c[2]*sr);u=np.arange(n)/sr;put(c[1],(band(n,80,500)+.5*np.sin(2*np.pi*(60*u+14*u*u)))*np.minimum(1,u*4)*np.minimum(1,(c[2]-u)*8),c[3])
    if k=='wind':n=int(c[2]*sr);u=np.arange(n)/sr;put(c[1],band(n,180,900)*(.6+.4*np.sin(2*np.pi*.13*u)),c[3])
bed=sum(a*np.sin(2*np.pi*root*m*t+p)*(.7+.3*np.sin(2*np.pi*r*t+p)) for m,a,p,r in ((1,1,0,.07),(1.5,.5,1,.11),(2,.45,2,.05),(3,.22,.5,.09),(4,.12,3,.13),(4.756,.08,1.3,.06)))*.055
pulse=np.zeros(N)
for b in np.arange(0,D,1.0):
    u=np.arange(int(.5*sr))/sr;i=int(b*sr);s=np.sin(2*np.pi*root*u)*np.exp(-u*9)*.14;e=min(N,i+len(s));pulse[i:e]+=s[:e-i]
raw=subprocess.run(['ffmpeg','-v','error','-i',f'{name}/voice_ru.mp3','-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout
v=np.frombuffer(raw,np.float32).astype(float);v=v[:N];v=np.pad(v,(0,N-len(v)));v*=.8/np.abs(v).max()
env=np.convolve(np.abs(v),np.ones(4410)/4410,'same');duck=1-.55*np.clip(env/.06,0,1)
mix=v+(bed+pulse)*duck+fx*.55*(1-.35*np.clip(env/.06,0,1));fade=np.minimum(1,np.minimum(t/.03+.3,(D-t)/.35));mix=np.tanh(mix*fade*1.05)
w=wave.open(f'{name}/audio.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((mix/np.abs(mix).max()*.93*32767).astype('<i2').tobytes());w.close()
