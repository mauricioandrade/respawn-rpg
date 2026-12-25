"""Mini motor de pixel art: formas -> sombreamento em rampas de cor -> contorno."""
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd

def hexs(s): return [tuple(int(c[i:i+2],16) for i in (0,2,4)) for c in s.split()]

# rampas: escuro -> claro
R = {
 'skinB': hexs('5a2f2c 8f5140 bd7a58 dea078 f3c79c ffe3c0'),
 'skinA': hexs('43231f 6e3d2b 99593a bd7a4f d99b6b efbd8e'),
 'skinD': hexs('4f2a28 82493a b0704f d2946c eab98d fbd9b2'),
 'hair':  hexs('0d0b14 1a1722 2a2533 3f394b 5d566a'),
 'beard': hexs('120d12 1e171d 2e242a 43363c 5a4a4e'),
 'purple':hexs('16122e 262053 3b327f 5649a8 7d6fd0 aca2f0'),
 'gold':  hexs('4a2a12 85501a c08428 ebb83f ffe27a fff7c8'),
 'white': hexs('4d5273 7d84a8 aeb5d0 d8ddec f6f8ff'),
 'steel': hexs('1b2138 343f63 566694 8597c4 b9c8e6 eef5ff'),
 'blue':  hexs('0f1f4d 173a86 2160bf 3a8cec 72b7ff b9e0ff'),
 'rose':  hexs('7a4a55 b07a80 dba9a6 f3d0c8 fff0ea'),
 'black': hexs('0a0a12 14141f 20202f 303046 47476a'),
 'teal':  hexs('0b3a44 0f6b70 1fa79a 4fe0c0 a5ffe2 f0fff9'),
 'wood':  hexs('2b1710 4c2a19 754425 a0673a c89156'),
 'board': hexs('10291f 1a4030 275a43 387556'),
 'red':   hexs('3d0d1c 75162a b32a36 e2503f ff8d5a'),
 'fire':  hexs('8f1f1f d9431f f98a24 ffc845 fff3a6 ffffff'),
 'jean':  hexs('121a33 1f2d55 304680 4a66a8 6f8dcb'),
 'boot':  hexs('1a0f12 33201f 553830 7c5643 a57c5c'),
 'stone': hexs('14162a 1f2340 2d3357 404873 5a6592 7f8bb5'),
 'green': hexs('0e2a24 17493a 24704a 3f9a55 78c56a'),
}
BAY = np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47
L = np.array([-.5,-.62,.6]); L/=np.linalg.norm(L)

def spline(p, n=10):
    p=np.array(p,float); o=[]
    for i in range(len(p)):
        a,b,c,d=p[i-1],p[i],p[(i+1)%len(p)],p[(i+2)%len(p)]
        for t in np.linspace(0,1,n,endpoint=False):
            o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return o

class Cv:
    def __init__(s,w,h):
        s.w,s.h=w,h; s.col=np.zeros((h,w,3),np.uint8); s.a=np.zeros((h,w),bool)
        s.ramp=np.full((h,w),'',object); s.lv=np.zeros((h,w),int); s.T=(0,0,1)
    def at(s,x=0,y=0,k=1): s.T=(x,y,k); return s
    def _t(s,p): x,y,k=s.T; return [(a*k+x,b*k+y) for a,b in p]
    def poly(s,p,smooth=True):
        p=s._t(p); p=spline(p) if smooth else p; q=8
        im=Image.new('L',(s.w*q,s.h*q)); ImageDraw.Draw(im).polygon([(a*q,b*q) for a,b in p],fill=255)
        return np.asarray(im).reshape(s.h,q,s.w,q).mean((1,3))>120
    def ell(s,cx,cy,rx,ry=None,rot=0):
        ry=ry or rx; t=np.linspace(0,2*np.pi,28,endpoint=False); c,n=np.cos(rot),np.sin(rot)
        return s.poly([(cx+rx*np.cos(u)*c-ry*np.sin(u)*n, cy+rx*np.cos(u)*n+ry*np.sin(u)*c) for u in t],False)
    def stroke(s,p,w=1.0):
        p=s._t(p); q=8; im=Image.new('L',(s.w*q,s.h*q)); d=ImageDraw.Draw(im)
        ww=max(1,int(w*s.T[2]*q)); d.line([(a*q,b*q) for a,b in p],fill=255,width=ww,joint='curve')
        return np.asarray(im).reshape(s.h,q,s.w,q).mean((1,3))>105
    def fill(s,m,r,bulge=6,bias=0,dith=.35,edge=True,lo=0,hi=9,noise=0,seed=1):
        n=len(R[r])
        pad=np.pad(m,1); d=nd.distance_transform_edt(pad)[1:-1,1:-1]
        b=max(1.2,bulge*(s.T[2] if s.T[2]!=1 else 1)); u=np.clip(d/b,0,1); h=np.sqrt(np.clip(1-(1-u)**2,0,1))*b
        h=nd.gaussian_filter(h,.8); gy,gx=np.gradient(h); z=np.sqrt(gx*gx+gy*gy+1)
        l=(-gx*L[0]-gy*L[1]+L[2])/z
        yy,xx=np.mgrid[:s.h,:s.w]
        v=l*(n-1)*.98+bias+BAY[yy%4,xx%4]*dith
        if noise: v=v+np.random.default_rng(seed).normal(0,noise,v.shape)
        lv=np.clip(np.round(v),max(lo,0),min(hi,n-1)).astype(int)
        if edge:
            br=m&~(np.roll(m,-1,1)&np.roll(m,-1,0)); lv[br]=np.maximum(lv[br]-2,0)
        s.lv[m]=lv[m]; s.ramp[m]=r; s.a|=m; return m
    def flat(s,m,r,l): s.lv[m]=l; s.ramp[m]=r; s.a|=m; return m
    def shift(s,m,k,clip=None):
        m=m&s.a
        if clip is not None: m=m&clip
        for r in set(s.ramp[m]):
            q=m&(s.ramp==r); s.lv[q]=np.clip(s.lv[q]+k,0,len(R[r])-1)
    def px(s,x,y,r,l):
        x,y=int(round(x)),int(round(y))
        if 0<=x<s.w and 0<=y<s.h: s.ramp[y,x]=r; s.lv[y,x]=l; s.a[y,x]=True
    def stamp(s,x,y,rows,key):
        for j,row in enumerate(rows):
            for i,c in enumerate(row):
                if c in key: s.px(x+i,y+j,*key[c])
    def erase(s,m): s.a[m]=False
    def render(s,outline=True):
        o=np.zeros((s.h,s.w,4),np.uint8)
        for r in set(s.ramp[s.a]):
            m=s.a&(s.ramp==r); o[m,:3]=np.array(R[r],np.uint8)[s.lv[m]]; o[m,3]=255
        if outline:
            for dy,dx in ((0,1),(0,-1),(1,0),(-1,0)):
                sh=np.zeros_like(s.a); 
                sh[max(dy,0):s.h+min(dy,0),max(dx,0):s.w+min(dx,0)]=s.a[max(-dy,0):s.h+min(-dy,0),max(-dx,0):s.w+min(-dx,0)]
                m=sh&~s.a&(o[...,3]==0); o[m]=(12,10,22,255)
        return Image.fromarray(o)
