"""Chefe da regiao 2, a Diretora Espectral, em 128x96 (barra da saia em y=91), virada para a direita.
Folha de batalha 768x96: 2 quadros de guarda, 3 de ataque, 1 de dano.
Uso: python3 tools/diretora.py [pasta de saida]"""
import os, sys
from inimigos_regiao2 import *
R.update({
 'fan':hexs('1c2a4a 3a5c86 6a9cc0 9ccfe0 cdf0f2 f4ffff'),
 'rox':hexs('1c1030 35204e 553678 7c56a4 a888cc d8c4ee'),
 'gris':hexs('2c2c44 54587a 8488a8 b4bacc e0e4ee ffffff'),
 'lou':hexs('0e2a24 1c4a3c 2f7058 4c9a78 7cc4a0'),
})
def regua(c,x,y,a,de=-8,ate=40):
    barra(c,x,y,a,de,ate,2.8,2.8,'ama',.3); n=a+90
    for d in range(de+5,ate-1,4): p=pol(x,y,a,d); c.l([pol(*p,n,-2.6),pol(*p,n,-.4 if (d//4)%2 else .8)],1,'ama',0)
def diretora(i,size=(W,H),g=(0,0,1)):
    P=[dict(x=48,y=0,l=0,m=(19,16),a=-58,n=(13,13),j=0,s=0),dict(x=48,y=2,l=0,m=(19,17),a=-55,n=(13,14),j=0,s=2),
       dict(x=44,y=0,l=-4,m=(-7,-3),a=-124,n=(16,8),j=2,s=-3),dict(x=58,y=1,l=7,m=(23,2),a=-4,n=(6,15),j=4,s=6),
       dict(x=57,y=3,l=6,m=(18,14),a=30,n=(6,15),j=2,s=5),dict(x=42,y=1,l=-8,m=(12,14),a=-48,n=(14,3),j=4,s=-5)][i]
    c=S(*size); c.g=g; x,y=P['x'],P['y']; l,s=P['l'],P['s']; q=(x,62+y); o=(x+l*.5,41+y); hx,hy=x+4+l,23+y; mao=(o[0]+P['m'][0],o[1]+P['m'][1]); mao2=(o[0]+P['n'][0],o[1]+P['n'][1])
    # farrapos de alma atras da saia
    for k,(a,t) in enumerate(((-12,1.),(-4,.7),(8,.6))):
        X,Y=q[0]+a,q[1]+12; c.l(curva4([(X,Y),(X-4*t-s*.4,Y+7),(X+2*t-s*.8,Y+12),(X-6*t-s*1.2,Y+17)]),5-k,'fan',1+k%2)
    # braco de tras segura o livro de chamada
    c.limb((o[0]+7,o[1]+3),(o[0]+11,o[1]+11),4.2,3.6,'rox',-1); c.limb((o[0]+11,o[1]+11),mao2,3.4,2.8,'rox',-.7)
    # saia reta que se desfaz em ponta
    m=c.f([(q[0]-10,q[1]-5),(q[0]+9,q[1]-5),(q[0]+13-s*.3,q[1]+9),(q[0]+12-s*.7,q[1]+22),(q[0]+7-s*.8,q[1]+17),(q[0]+4-s,q[1]+29),(q[0]-1-s*.8,q[1]+19),(q[0]-6-s,q[1]+27),(q[0]-9-s*.7,q[1]+18),(q[0]-15-s*.8,q[1]+23),(q[0]-13-s*.3,q[1]+8)],'rox',-.1,9)
    c.shift(c.poly([(q[0]-20,q[1]+13),(q[0]+20,q[1]+11),(q[0]+20,q[1]+34),(q[0]-20,q[1]+34)])&m,1,m)
    for a in(-5,1,6): c.l([(q[0]+a,q[1]),(q[0]+a*1.3-s*.5,q[1]+15)],1,'rox',1,m)
    # paleto, gola, camafeu
    c.f([(o[0]-11,o[1]-4),(o[0]+9,o[1]-5),(o[0]+11,o[1]+7),(q[0]+9,q[1]-3),(q[0]-10,q[1]-3),(o[0]-12,o[1]+8)],'rox',.4,9)
    c.f([(o[0]+1,o[1]-5),(o[0]+9,o[1]-5),(o[0]+5,o[1]+9)],'gris',.4,3,False); c.l([(o[0],o[1]-4),(o[0]+5,o[1]+10),(o[0]+10,o[1]-4)],1.7,'rox',4)
    c.e(o[0]+5,o[1]-2.6,2.2,2.2,'mol',1,2); 
    for k in(0,5): c.e(o[0]+5.4,o[1]+13+k,1.3,1.3,'au',.6,2)
    c.f([(q[0]-10,q[1]-6),(q[0]+9,q[1]-6),(q[0]+9,q[1]-3),(q[0]-10,q[1]-3)],'coal',.9,2,False)
    # livro de chamada
    b=mao2; c.f([(b[0]-6,b[1]-8),(b[0]+8,b[1]-10),(b[0]+9,b[1]+5),(b[0]-5,b[1]+7)],'mol',.2,3,False); c.l([(b[0]-4,b[1]+5.4),(b[0]+8,b[1]+3.6)],1.6,'gris',4); c.f([(b[0]-2,b[1]-5),(b[0]+5,b[1]-6),(b[0]+5,b[1]-2),(b[0]-2,b[1]-1)],'gris',.6,2,False); c.e(b[0]-3,b[1]+1,3,2.8,'fan',.4,3)
    # coque com lapis espetado
    c.e(hx-12,hy-13,7,6.6,'gris',-.3,6); c.l([(hx-17,hy-12),(hx-12,hy-16),(hx-8,hy-14)],1,'gris',1); c.l([(hx-16,hy-8),(hx-11,hy-12)],1,'gris',1); c.l([(hx-7.5,hy-18),(hx-6,hy-12),(hx-9,hy-7)],2,'rox',0); c.l([(hx-17,hy-19),(hx-2,hy-8)],2.4,'ama',3); c.l([(hx-19,hy-20.4),(hx-17,hy-19)],2.4,'ros',3)
    # rosto comprido de queixo fino
    j=P['j']; c.l([(o[0]+3,o[1]-3),(hx,hy+8)],5.6,'fan',2)
    f=c.f([(hx-9,hy-6),(hx+4,hy-10),(hx+10,hy-4),(hx+10.5,hy+2),(hx+14,hy+5),(hx+10,hy+6.6),(hx+9,hy+11+j*.8),(hx+4,hy+14+j),(hx-4,hy+10+j*.4),(hx-9,hy+4)],'fan',.55,8)
    if j: c.flat(c.poly([(hx+2,hy+8),(hx+9,hy+7.6),(hx+8,hy+8.4+j),(hx+3.4,hy+8.8+j)],False),'coal',0)
    else: c.l([(hx+3,hy+9.6),(hx+9,hy+8.6)],1.3,'coal',0)
    c.l([(hx-2,hy+5),(hx,hy+10)],1,'fan',1,f)
    # cabelo repuxado
    c.f([(hx-12,hy+3),(hx-13,hy-7),(hx-7,hy-15),(hx+3,hy-16),(hx+10,hy-11),(hx+11,hy-5),(hx+4,hy-9),(hx-4,hy-7),(hx-7,hy+3)],'gris',.4,7); c.l([(hx-10,hy-8),(hx-2,hy-13),(hx+7,hy-11)],1,'gris',5); [c.l([(hx-11+k*4,hy-2-k*4.4),(hx-9+k*5,hy-9-k*2),(hx-3+k*4,hy-14)],1,'gris',1) for k in range(3)]
    # oculos de gatinho que brilham
    for a,r in((hx+1,4.4),(hx+9.6,3.4)):
        c.flat(c.ell(a,hy-1.5,r,3.8),'coal',0)
        if i==5: c.l([(a-2,hy-3.4),(a+2,hy+.4)],1.3,'fan',5); c.l([(a+2,hy-3.4),(a-2,hy+.4)],1.3,'fan',5)
        else: c.flat(c.ell(a,hy-1.4,r-1.3,2.5),'ama',4 if i in(0,1) else 5); c.px(a-1,hy-2.6,'gris',5)
    c.l([(hx-3,hy-4),(hx-8,hy-6.4)],1.6,'coal',0); c.l([(hx-2,hy-7.4),(hx+5,hy-5.2)],1.6,'gris',1); c.l([(hx+7.6,hy-5),(hx+12.4,hy-7)],1.4,'gris',1)
    c.l(curva4([(hx-7,hy),(hx-9,hy+7),(o[0]-5,o[1]),(o[0]-2,o[1]+4)]),1,'au',3)
    # braco da frente com a regua
    if i==2: regua(c,*mao,P['a'])
    cot=((o[0]+mao[0])/2-4,(o[1]+mao[1])/2+(6 if i!=2 else 1)); c.limb((o[0]-8,o[1]+2),cot,5,4.2,'rox',.4); c.limb(cot,mao,4,3.2,'rox',.6); c.e(*((cot[0]+mao[0]*3)/4,(cot[1]+mao[1]*3)/4),3.4,3.2,'gris',.4,2)
    if i!=2: regua(c,*mao,P['a'])
    c.e(*mao,3.6,3.3,'fan',.6,3)
    return c.out()
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','inimigos')
    os.makedirs(saida,exist_ok=True); b=Image.new('RGBA',(W*6,H)); [b.paste(diretora(i),(i*W,0)) for i in range(6)]; b.save(f'{saida}/diretora_espectral.png')
