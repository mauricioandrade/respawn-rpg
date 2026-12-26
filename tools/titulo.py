"""Logo da tela de inicio: letras medievais de pena larga, em ouro com relevo, e o subtitulo.
Uso: python3 tools/titulo.py [pasta de saida]"""
import os, sys, math
import numpy as np
import scipy.ndimage as nd
from PIL import Image, ImageDraw, ImageFont
from pixelkit import hexs
AQUI=os.path.dirname(os.path.abspath(__file__))
FONTE=os.path.join(AQUI,'fontes','Jacquard12-Regular.ttf')
OURO=hexs('4a1c12 7c3a14 b8641c e09a2c f8cc52 ffee9e fffdea'); TINTA=(26,10,30); BORDO=(122,22,42)
K=6   # desenha maior e reduz, para a curva sair limpa

def curva(p,n=26):
    """bezier de grau qualquer"""
    p=[np.array(q,float) for q in p]; o=[]
    for t in np.linspace(0,1,n):
        q=p
        while len(q)>1: q=[a*(1-t)+b*t for a,b in zip(q,q[1:])]
        o.append(tuple(q[0]))
    return o
def pena(d,pts,larg,ox,oy,ang=42):
    """arrasta uma pena chata inclinada pelo caminho"""
    c,s=math.cos(math.radians(ang))*larg/2,-math.sin(math.radians(ang))*larg/2; t=.9
    for (ax,ay),(bx,by) in zip(pts,pts[1:]):
        for e in(-t,0,t):
            q=[(ax-c,ay-s+e),(ax+c,ay+s+e),(bx+c,by+s+e),(bx-c,by-s+e)]
            d.polygon([((x+ox)*K,(y+oy)*K) for x,y in q],fill=255)
def ponta(d,pts,ox,oy): d.polygon([((x+ox)*K,(y+oy)*K) for x,y in pts],fill=255)

# cada letra: largura, tracos (pena larga), tracos finos, pontas; altura de 0 a 60
def losango(x,y,a=5.5,b=6.5): return [(x-a,y),(x,y-b),(x+a,y),(x,y+b)]
HASTE=lambda x,a=7,b=53:[(x,a),(x,b)]
LETRAS={
 'R':(47,[HASTE(12),curva([(5,10),(22,-2),(44,6),(38,28),(17,30)]),curva([(20,30),(29,34),(32,54),(44,50)])],[],[losango(12,55),[(1,13),(9,3),(12,14)],[(38,53),(49,42),(44,56)]]),
 'E':(43,[curva([(32,10),(14,-4),(4,20),(6,40),(12,62),(35,49)]),curva([(12,30),(20,27),(24,31),(30,27)])],[],[[(27,6),(37,3),(34,17)],[(31,52),(41,40),(37,55)]]),
 'S':(39,[curva([(33,11),(20,-2),(2,8),(10,24),(22,30),(42,38),(30,58),(14,56),(6,48)])],[],[[(28,7),(38,2),(36,18)],[(1,41),(11,50),(3,57)]]),
 'P':(40,[HASTE(12,7,56),curva([(5,10),(22,-2),(46,6),(40,32),(17,34)])],[],[[(6,52),(18,52),(13,68)],[(1,13),(9,3),(12,14)]]),
 'A':(47,[curva([(24,5),(17,24),(13,44),(6,54)]),curva([(21,5),(30,22),(34,42),(38,53)])],[[(14,36),(33,34)]],[[(10,8),(22,-1),(27,8)],losango(39,55),[(1,57),(6,47),(13,56)]]),
 'W':(66,[curva([(7,7),(9,26),(12,42),(19,54)]),curva([(33,7),(31,24),(26,44),(19,54)]),curva([(32,7),(34,26),(37,42),(44,54)]),curva([(58,9),(57,26),(52,44),(44,54)])],[],[[(0,11),(9,1),(12,12)],[(26,11),(35,1),(38,12)],[(53,9),(64,1),(62,14)]]),
 'N':(48,[HASTE(10,8,52),curva([(8,6),(19,22),(27,40),(38,54)]),HASTE(39,8,52)],[],[losango(10,55),[(0,12),(9,1),(13,12)],losango(39,7),[(34,48),(44,48),(41,64)]]),
}
def palavra(texto,esp=2,alt=72,margem=8):
    w=sum(LETRAS[c][0]+esp for c in texto)+2*margem; im=Image.new('L',(w*K,(alt+2*margem)*K)); d=ImageDraw.Draw(im); x=margem
    for c in texto:
        l,grossos,finos,pontas=LETRAS[c]
        for p in grossos: pena(d,p,11.5,x,margem+2)
        for p in finos: pena(d,p,5,x,margem+2)
        for p in pontas: ponta(d,p,x,margem+2)
        x+=l+esp
    return np.asarray(im.resize((w,alt+2*margem),Image.BOX))>118
def relevo(m):
    """ouro com chanfro: claro em cima e a esquerda, escuro embaixo, com uma faixa de brilho no meio"""
    h,w=m.shape; d=nd.distance_transform_edt(m); s=nd.gaussian_filter(np.minimum(d,4.5),.7); gy,gx=np.gradient(s)
    y=np.mgrid[:h,:w][0]; ys=np.where(m.any(1))[0]; t=(y-ys[0])/(ys[-1]-ys[0])
    v=3.5-1.9*t-(gx*.9+gy*1.5)*-1.5; v+=np.where(np.abs(t-.42)<.025,1.3,0)+np.where((t>.47)&(t<.62),-.7,0)
    i=np.clip(np.round(v),0,len(OURO)-1).astype(int); o=np.zeros((h,w,4),np.uint8); o[m]=np.c_[np.array(OURO)[i[m]],np.full(m.sum(),255)]; return o
def contorno(o,cor,n=1,cruz=False):
    a=o[...,3]>0; b=nd.binary_dilation(a,nd.generate_binary_structure(2,1 if cruz else 2),n)&~a; o[b]=(*cor,255); return o
def logo():
    o=relevo(palavra('RESPAWN')); contorno(o,TINTA,1); contorno(o,BORDO,1,True); contorno(o,TINTA,1,True)
    s=np.zeros_like(o); a=o[...,3]>0; s[3:,2:][a[:-3,:-2]]=(*TINTA,150); s[a]=o[a]; return Image.fromarray(s)
def subtitulo():
    f=ImageFont.truetype(FONTE,24); t='Sararīman-tachi no bōken'; l,c,r,b=f.getbbox(t); im=Image.new('1',(r-l+8,b-c+8)); ImageDraw.Draw(im).text((4-l,4-c),t,font=f,fill=1)
    m=np.asarray(im); o=np.zeros((*m.shape,4),np.uint8); y=np.mgrid[:m.shape[0],:m.shape[1]][0]; o[m]=(255,246,214,255); o[m&(y>m.shape[0]*.58)]=(*OURO[4],255)
    contorno(o,TINTA,2); return Image.fromarray(o)
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(AQUI,'..','assets','titulo'); os.makedirs(saida,exist_ok=True)
    logo().save(f'{saida}/respawn.png'); subtitulo().save(f'{saida}/subtitulo.png')
