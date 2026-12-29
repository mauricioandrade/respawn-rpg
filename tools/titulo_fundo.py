"""Fundo da tela de titulo: ceu de tempestade, raios, o castelo recortado, o piso da masmorra e a corrente.
Uso: python3 tools/titulo_fundo.py. Grava em assets/titulo/."""
import os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','titulo','')
H=lambda s:np.array([[int(c[i:i+2],16) for i in(0,2,4)] for c in s.split()],np.uint8)
W,A=640,260
def ruido(rng,sy,sx,w=W,a=A):
    x=nd.gaussian_filter(rng.standard_normal((a,w)),(sy,sx),mode=('nearest','wrap')); return x/x.std()
def bayer(a,w):
    m=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47; return np.tile(m,(a//4+1,w//4+1))[:a,:w]
def ceu():
    rng=np.random.default_rng(7); y=np.linspace(0,1,A)[:,None]
    n=ruido(rng,13,46)*.9+ruido(rng,6,20)*.55+ruido(rng,2.6,8)*.28
    # barriga das nuvens: clara por baixo, escura por cima
    luz=np.clip(n-np.roll(n,5,0),-1.5,1.5)
    horizonte=np.exp(-((y-.66)/.13)**2)
    P=H('0b0a1c 12112c 1b1a40 282657 3a3472 524690 7560ad 9f86c8')
    v=1.9+n*.75+luz*.9+horizonte*1.9-y*0.3
    Image.fromarray(P[np.clip(np.round(v+bayer(A,W)*.8),0,7).astype(int)]).save(O+'ceu.png')
    # o mesmo ceu na hora do raio
    Q=H('1d1a45 2f2b68 463f90 6458b4 8b7cd4 b5a8ec dcd4fb f8f5ff')
    Image.fromarray(Q[np.clip(np.round(v*1.05+.5+luz*.8+bayer(A,W)*.8),0,7).astype(int)]).save(O+'ceu_claro.png')
def raio(seed,nome,w=170,a=180,desvio=0):
    rng=np.random.default_rng(seed)
    im=Image.new('L',(w,a)); d=ImageDraw.Draw(im)
    def galho(x,y,ang,forca,ate):
        while y<ate and 3<x<w-3:
            p=rng.uniform(5,13); g=ang+rng.normal(0,.55); nx=x+np.sin(g)*p; ny=y+abs(np.cos(g))*p+1
            d.line([(x,y),(nx,ny)],fill=255 if forca>1 else 170 if forca==1 else 110,width=3 if forca>1 else 2 if forca==1 else 1)
            if forca>0 and rng.random()<(.2 if forca>1 else .14): galho(nx,ny,ang+rng.choice([-1,1])*rng.uniform(.6,1.1),forca-1,min(a,ny+rng.uniform(30,75)))
            x,y=nx,ny
    galho(w/2,0,desvio,2,a)
    n=np.array(im)/255.; halo=nd.gaussian_filter(n,5)*2.2+nd.gaussian_filter(n,1.4)*.6
    h=np.clip(halo+bayer(a,w)*.12,0,1); C=np.zeros((a,w,4),np.uint8)
    for lim,cor,al in((.12,(92,76,190),70),(.26,(120,104,226),130),(.45,(168,156,250),190)): C[h>lim]=(*cor,al)
    C[n>.3]=(196,188,255,255); C[n>.6]=(232,228,255,255); C[(n>.9)]=(255,255,255,255)
    Image.fromarray(C).save(O+nome)
def castelo():
    w,a=330,176; im=Image.new('RGBA',(w,a)); d=ImageDraw.Draw(im); rng=np.random.default_rng(3)
    B,M,L=(16,11,30,255),(27,20,48,255),(52,42,84,255); jan=[]
    def torre(x,mw,topo,tipo='ponta',cor=M):
        d.rectangle([x-mw,topo,x+mw,a],fill=cor); d.line([(x-mw,topo),(x-mw,a)],fill=L); d.rectangle([x+mw-max(2,mw//3),topo,x+mw,a],fill=B)
        d.rectangle([x-mw-3,topo,x+mw+3,topo+4],fill=cor); d.line([(x-mw-3,topo),(x+mw+3,topo)],fill=L)
        if tipo=='ponta':
            h=int(mw*3.3); d.polygon([(x-mw-3,topo-1),(x,topo-h),(x+mw+3,topo-1)],fill=cor); d.line([(x-mw-3,topo-1),(x,topo-h)],fill=L); d.polygon([(x+1,topo-h+2),(x+mw+3,topo-1),(x+2,topo-1)],fill=B); d.line([(x,topo-h-7),(x,topo-h)],fill=L)
        else:
            for k in range(x-mw-3,x+mw+2,7): d.rectangle([k,topo-5,k+3,topo],fill=cor); d.line([(k,topo-5),(k+3,topo-5)],fill=L)
        for y in range(topo+11,a-6,13):
            for q in range(x-mw+5,x+mw-4,9):
                if rng.random()<.42 and not (abs(q-165)<26 and y<66): jan.append((q,y))
    for t in((18,17,122,'ameia',B),(312,17,122,'ameia',B),(48,16,104,'ameia',B),(282,16,104,'ameia',B),(66,9,84),(264,9,84),(100,24,96,'ameia'),(230,24,96,'ameia'),(30,8,100),(300,8,100),(92,10,62),(238,10,62),(125,12,72),(205,12,72)): torre(*t)
    # torre do Rei: os chifres dele no alto
    torre(165,25,66,'ameia'); torre(165,15,44,'ameia')
    for s in(-1,1):
        pts=[(165+s*x,y) for x,y in((10,44),(20,40),(29,31),(33,18),(30,3),(27,16),(21,25),(13,30),(5,32))]; d.polygon(pts,fill=M if s<0 else B); d.line(pts[4:8] if s>0 else pts[:5],fill=L)
    d.polygon([(159,34),(165,20),(171,34),(171,44),(159,44)],fill=M)
    for x,y in jan:
        c=(226,66,34,255) if rng.random()<.55 else (255,150,52,255); d.rectangle([x,y,x+1,y+3],fill=c)
    # dois olhos e a porta acesa da torre
    for s in(-1,1): d.polygon([(165+s*4,58),(165+s*11,53),(165+s*11,59)],fill=(255,92,40,255))
    im.save(O+'castelo.png')
def piso():
    w,a=896,448; rng=np.random.default_rng(12); yy,xx=np.mgrid[:a,:w]; P=H('0e0d1c 191830 262546 36355e 4b4b78 666894')
    alt,larg=22,34; l=yy//alt; q=xx+(l%2)*17; c=q//larg; t=rng.random((40,40))[l%40,c%40]
    n=ruido(rng,9,9,w,a); f=ruido(rng,1,1,w,a); v=1.5+t*1.2+n*.28+f*.17
    v=np.where((yy%alt==1)|(q%larg==1),v+.8,v); v=np.where((yy%alt<1)|(q%larg<1),0,v); r=np.abs(ruido(rng,5,5,w,a)); v=np.where((r<.035)&(n>.2),0,v)
    b=P[np.clip(np.round(v),0,5).astype(int)]
    p=ruido(rng,7,20,w,a); m=p>1.45; e=m&~nd.binary_erosion(m,iterations=1)
    b[m]=H('15173a')[0]; b[m&(np.sin(yy*.9+n*2)>.86)]=H('5a5ca4')[0]; b[e]=H('3b3d78')[0]
    Image.fromarray(b).save(O+'piso.png')
def corrente():
    im=Image.new('RGBA',(9,132)); d=ImageDraw.Draw(im)
    for i in range(12):
        y=i*11
        if i%2: d.rectangle([3,y-1,5,y+11],fill=(38,40,66,255)); d.line([(4,y),(4,y+10)],fill=(112,118,158,255))
        else: d.rounded_rectangle([1,y,7,y+11],3,outline=(38,40,66,255),width=2); d.line([(2,y+3),(2,y+8)],fill=(134,140,182,255))
    im.save(O+'corrente.png')
ceu(); castelo(); piso(); corrente()
for i,(s,v) in enumerate(((21,.1),(34,-.12),(58,.05)),1): raio(s,f'raio_{i}.png',desvio=v)
