"""Musique de fond libre de droits, synthétisée par code (aucune source externe).
python3 fond.py sortie.wav duree decalage_scenes
Les « whoosh » tombent sur les changements de scène de la pub v4 (+ décalage pour les accroches)."""
import sys, numpy as np, wave
SR=44100; BPM=112; B=60/BPM
out,dur,off=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
N=int(SR*dur); L=np.zeros(N); R=np.zeros(N)
rng=np.random.default_rng(7)
def add(sig,t,pan=0.0,g=1.0):
    i=int(t*SR)
    if i<0: sig=sig[-i:]; i=0
    s=sig[:max(0,N-i)]*g
    if i>=N or len(s)==0: return
    L[i:i+len(s)]+=s*(1-pan)*.5*2**.5/1.41; R[i:i+len(s)]+=s*(1+pan)*.5*2**.5/1.41
def env(n,a=.005,d=.2):
    t=np.arange(n)/SR; e=np.minimum(1,t/a)*np.exp(-t/d); return e
def kick():
    n=int(.35*SR); t=np.arange(n)/SR; f=50+90*np.exp(-t*30)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*7)
def hat(): n=int(.06*SR); return rng.standard_normal(n)*env(n,.001,.015)*.5
def clap():
    n=int(.2*SR); return rng.standard_normal(n)*env(n,.002,.06)*.6
def note(f,l,wav='saw',a=.01,d=.3):
    n=int(l*SR); t=np.arange(n)/SR
    if wav=='saw': s=sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,8))*.6
    elif wav=='sq': s=sum(np.sin(2*np.pi*f*k*t)/k for k in (1,3,5,7))*.6
    else: s=np.sin(2*np.pi*f*t)
    return s*env(n,a,d)
mid=lambda m:440*2**((m-69)/12)
prog=[(57,[57,60,64]),(53,[53,57,60]),(48,[48,52,55]),(55,[55,59,62])]  # Am F C G
bars=int(dur/(4*B))+2
for bar in range(bars):
    root,ch=prog[bar%4]; t0=bar*4*B
    intro = t0 < 1.0*4*B
    for b in range(4):
        t=t0+b*B
        if not intro: add(kick(),t,0,.9)
        add(hat(),t+B/2,.3,.5); add(hat(),t+B/4*3,-.3,.25)
        if b in (1,3) and not intro: add(clap(),t,0,.35)
    for e in range(8):
        add(note(mid(root-12),B/2*.9,'sq',.005,.12),t0+e*B/2,0,.32)
    for m in ch: add(note(mid(m),4*B,'saw',.25,1.6),t0,(m%3-1)*.4,.07)
    arp=ch+[ch[0]+12]
    for e in range(8):
        add(note(mid(arp[e%4]+12),B/2,'sine',.003,.09),t0+e*B/2,.5 if e%2 else -.5,.12)
def whoosh():
    n=int(.6*SR); t=np.arange(n)/SR; x=rng.standard_normal(n)
    y=np.convolve(x,np.ones(30)/30,'same')-np.convolve(x,np.ones(300)/300,'same')
    return y*np.sin(np.pi*t/.6)**2*2.2
def impact():
    n=int(1.2*SR); t=np.arange(n)/SR
    return (np.sin(2*np.pi*45*t)*np.exp(-t*3)+rng.standard_normal(n)*np.exp(-t*12)*.3)
for c in [2.45,4.5,7.3,10.84,14.72,17.76,19.68,22.93]:
    if c+off>0.5: add(whoosh(),c+off-.35,0,.6)
add(impact(),27.8+off,0,.9)
if off>0: add(whoosh(),off-.35,0,.6)
st=np.stack([L,R],1)
fi=np.minimum(1,np.arange(N)/(SR*.4)); fo=np.clip((dur-np.arange(N)/SR)/2.0,0,1)
st*=(fi*fo)[:,None]; st/=np.abs(st).max()*1.12
with wave.open(out,'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype(np.int16).tobytes())
print("OK",out)
