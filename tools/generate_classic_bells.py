#!/usr/bin/env python3
"""Generate the classic bell sounds (chime_westminster, chime_dingdong) as WAV in the current folder.
Needs numpy + scipy. Convert: ffmpeg -i chime_x.wav -af loudnorm=I=-14:TP=-1.5 -codec:a libmp3lame -q:a 2 chime_x.mp3
Westminster quarters melody (1793) is public domain."""
import numpy as np, scipy.io.wavfile as w, sys
SR=44100
def bell(f, dur=3.0, amp=1.0):
    t=np.arange(int(SR*dur))/SR
    # tubular-bell style partials: (ratio, amplitude, decay seconds)
    parts=[(0.5,0.35,2.2),(1.0,1.0,1.6),(1.19,0.45,1.1),(1.5,0.35,0.9),(2.0,0.5,0.8),(2.74,0.25,0.5),(3.0,0.2,0.4),(4.07,0.12,0.25)]
    s=np.zeros_like(t)
    for r,a,d in parts:
        s+=a*np.sin(2*np.pi*f*r*t+np.random.rand()*6.28)*np.exp(-t/d)
    att=np.minimum(1,t/0.004)
    return amp*s*att
def render(notes, total, name):
    out=np.zeros(int(SR*total))
    for start,f,a in notes:
        b=bell(f,amp=a); i=int(start*SR); n=min(len(b),len(out)-i); out[i:i+n]+=b[:n]
    # soft reverb (few echoes)
    for dly,g in [(0.07,0.25),(0.13,0.18),(0.21,0.12)]:
        d=int(dly*SR); out[d:]+=g*out[:-d].copy()
    fade=np.ones_like(out); fl=int(0.4*SR); fade[-fl:]=np.linspace(1,0,fl); out*=fade
    out=out/np.max(np.abs(out))*0.89
    w.write(name+'.wav',SR,(out*32767).astype(np.int16))
np.random.seed(7)
E4,D4,C4,G3=329.63,293.66,261.63,196.0
G4,E5,C5=392.0,659.25,523.25
# Westminster quarters (1793, public domain), first two phrases
q=0.55
mel=[E4,D4,C4,G3, C4,E4,D4,G3]
notes=[(i*q + (0.35 if i>=4 else 0),f,0.9) for i,f in enumerate(mel)]
render(notes, 8*q+0.35+3.0, 'chime_westminster')
# classic ding-dong (two bells), played twice
render([(0,E5,1.0),(0.6,C5,0.9),(1.6,E5,0.8),(2.2,C5,0.75)], 5.0, 'chime_dingdong')
