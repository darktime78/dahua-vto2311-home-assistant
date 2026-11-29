#!/usr/bin/env python3
"""Generate the fun bell sounds (bell_party, bell_cartoon, bell_ragtime) as WAV in the current folder.
Needs numpy + scipy. Convert: ffmpeg -i bell_x.wav -af loudnorm=I=-14:TP=-1.5 -codec:a libmp3lame -q:a 2 bell_x.mp3
bell_ragtime uses the opening of The Entertainer (Scott Joplin, 1902), public domain."""
import numpy as np, scipy.io.wavfile as w
from scipy.signal import lfilter
SR=44100; rng=np.random.default_rng(3)
mf=lambda m:440*2**((m-69)/12)
def T(d): return np.arange(int(SR*d))/SR
def env(t,att=0.003): return np.minimum(1,t/att)
def marimba(m,dur=0.6,a=1):
    f=mf(m);t=T(dur)
    s=np.sin(2*np.pi*f*t)*np.exp(-t/0.28)+0.3*np.sin(2*np.pi*f*3.93*t)*np.exp(-t/0.05)+0.1*np.sin(2*np.pi*f*9.2*t)*np.exp(-t/0.012)
    return a*s*env(t)
def musicbox(m,dur=1.4,a=1):
    f=mf(m);t=T(dur)
    s=np.sin(2*np.pi*f*t)*np.exp(-t/0.7)+0.35*np.sin(2*np.pi*2*f*t)*np.exp(-t/0.35)+0.15*np.sin(2*np.pi*5.4*f*t)*np.exp(-t/0.08)
    return a*s*env(t,0.002)
def toypiano(m,dur=0.9,a=1):
    f=mf(m);t=T(dur)
    s=sum(k*np.sin(2*np.pi*f*r*t)*np.exp(-t/d) for r,k,d in [(1,1,.4),(2,.5,.25),(3,.3,.15),(4.2,.25,.06),(6.8,.1,.03)])
    return a*s*env(t,0.002)
def bass(m,dur=0.35,a=1):
    f=mf(m);t=T(dur); ph=2*np.pi*f*t
    s=(np.sin(ph)+0.3*np.sin(2*ph)+0.15*np.sin(3*ph))*np.exp(-t/0.18)
    return a*s*env(t,0.004)
def kick(a=1):
    t=T(0.2); f=50+90*np.exp(-t/0.03)
    return a*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/0.09)
def clap(a=1):
    t=T(0.18); n=rng.standard_normal(len(t))
    n=lfilter([1,-0.95],[1],n)  # brighten
    e=np.zeros_like(t)
    for o in [0,0.011,0.022]: e+=np.where(t>=o,np.exp(-(t-o)/0.008),0)*(t<o+0.011)
    e+=np.where(t>0.033,np.exp(-(t-0.033)/0.05),0)
    return a*0.25*n*e
def hat(a=1):
    t=T(0.05); n=rng.standard_normal(len(t)); n=np.diff(np.concatenate([[0],n]))
    return a*0.15*n*np.exp(-t/0.012)
def glide(f0,f1,dur,a=1,vib=6,depth=0.02,curve=1):
    t=T(dur); x=(t/dur)**curve; f=f0*(f1/f0)**x*(1+depth*np.sin(2*np.pi*vib*t))
    s=np.sin(2*np.pi*np.cumsum(f)/SR)+0.1*np.sin(4*np.pi*np.cumsum(f)/SR)
    e=np.minimum(1,t/0.03)*np.minimum(1,(dur-t)/0.06)
    return a*s*e
def boing(a=1):
    t=T(0.9); f=220*np.exp(-t/0.5)+70; f=f*(1+0.25*np.sin(2*np.pi*14*t)*np.exp(-t/0.35))
    return a*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/0.35)*env(t)
class Mix:
    def __init__(s,dur): s.o=np.zeros(int(SR*dur))
    def add(s,t0,x,pan=0):
        i=int(t0*SR); n=min(len(x),len(s.o)-i)
        if n>0: s.o[i:i+n]+=x[:n]
    def save(s,name):
        o=s.o.copy()
        for d,g in [(0.045,0.18),(0.09,0.12),(0.15,0.08)]:
            k=int(d*SR); o[k:]+=g*o[:-k].copy()
        fl=int(0.25*SR); o[-fl:]*=np.linspace(1,0,fl)
        o=np.tanh(1.2*o/np.max(np.abs(o)))/np.tanh(1.2)*0.9
        w.write(name+'.wav',SR,(o*32767).astype(np.int16))

# ---------- 1. PARTY: bouncy marimba jingle + bass + drums + "ta-da!" ----------
b=60/150
m=Mix(13*b)
mel=[(0,67),(.5,72),(1,76),(1.5,79),(2,76),(2.5,79),(3.5,81), (4,79),(4.5,76),(5,72),(5.5,74),(6,76),(7,67),
     (8,77),(8.5,76),(9,74),(9.5,72),(10,74),(10.5,71),(11,72)]
for bt,n in mel: m.add(bt*b,marimba(n,0.6,0.9)); m.add(bt*b,musicbox(n+12,0.5,0.12))
for bt,n in [(0,48),(1,55),(2,48),(3,55),(4,45),(5,52),(6,43),(7,50),(8,41),(9,48),(10,43),(10.5,47)]:
    m.add(bt*b,bass(n,0.4,0.8))
for bt in range(11): m.add(bt*b,kick(0.7)); m.add((bt+.5)*b,hat(0.8))
for bt in [1,3,5,7,9]: m.add(bt*b,clap(1))
for n in [60,64,67,72,76]: m.add(11*b,musicbox(n,2.2,0.45)); m.add(11*b,marimba(n,0.8,0.4))
m.add(11*b,bass(36,1.2,1)); m.add(11*b,kick(1)); m.add(11*b,clap(1.2))
m.save('bell_party')

# ---------- 2. CARTOON: sneaky tiptoe tune + slide whistle + boing ----------
b=60/170
m=Mix(7.2)
sneak=[(0,64),(1,67),(2,64),(3,60),(4,65),(5,69),(6,65),(7,62),(8,64),(9,67),(10,71),(11,74)]
for i,(bt,n) in enumerate(sneak):
    m.add(bt*b,marimba(n,0.3,0.8)); m.add(bt*b,bass(n-24 if i%2==0 else n-17,0.18,0.6))
    if i%2==1: m.add(bt*b,hat(1.2))
t0=12*b
m.add(t0,glide(500,2200,0.55,0.55,vib=7,depth=0.015,curve=1.3))
m.add(t0+0.6,toypiano(84,0.6,0.7)); m.add(t0+0.6,toypiano(91,0.6,0.5))
m.add(t0+1.0,glide(1800,450,0.45,0.45,vib=9,depth=0.03,curve=0.8))
m.add(t0+1.5,boing(1.0))
m.add(t0+2.3,toypiano(72,0.4,0.6)); m.add(t0+2.45,toypiano(79,0.6,0.6))
m.save('bell_cartoon')

# ---------- 3. RAGTIME: The Entertainer (Joplin, 1902, public domain) on toy piano ----------
b=60/230   # eighth-note grid
m=Mix(20*b+1.6)
# D D# E C' E C' E C'~ | C' D' D#' E' C' D' E'~ B D' C'~
rag=[(0,74,1),(1,75,1),(2,76,1),(3,84,2),(5,76,1),(6,84,2),(8,76,1),(9,84,4)]
rag2=[(13,84,1),(14,86,1),(15,87,1),(16,88,1),(17,84,1),(18,86,1),(19,88,2),(21,83,1),(22,86,2),(24,84,4)]
m=Mix(28*b+1.6)
for bt,n,d in rag+rag2:
    m.add(bt*b,toypiano(n,0.5+0.12*d,0.75)); m.add(bt*b,musicbox(n+12,0.4,0.08))
# oom-pah left hand from the C' entry
for bt,n in [(3,48),(5,64),(7,43),(9,48),(11,64),(13,55),(15,64),(17,48),(19,67),(21,43),(23,62),(24,48)]:
    nt = n
    if n>=60:
        for c in [n,n+3 if n==64 else n+4,n+7]: m.add(bt*b,toypiano(c,0.25,0.22))
    else: m.add(bt*b,bass(n,0.35,0.7))
for n in [60,64,67,72]: m.add(24*b,toypiano(n,1.4,0.3))
m.save('bell_ragtime')
