"""Inimigos da regiao 1 em 128x96 (pe em y=91), virados para a direita.
Folha de batalha 768x96: 2 quadros de guarda, 3 de ataque, 1 de dano.
Uso: python3 tools/inimigos.py [pasta de saida]"""
import os, sys
from herois import *
R.update({
 'slm':hexs('0f2e2b 17513f 2a8250 55b565 9be07f e2ffc0'),
 'mus':hexs('14281a 22452a 38692f 5c913a 8dbb4e c6e07a'),
 'wf': hexs('161a2b 2b3248 48536b 6d7a92 9ba8ba d2dbe4'),
 'cw': hexs('0c0b18 191930 2a2e50 435080 6d82b0 a9bcdc'),
 'bo': hexs('1e1014 3c2220 613729 8a543a b27c55 d8a97e'),
 'bone':hexs('4c3a3a 8a7462 c4ae8c ece0bd fffbe6'),
})
W,H=128,96

def cogumelo(c,x,y,k=1.0,r='crm'):
    c.f([(x-1.2*k,y),(x+1.2*k,y),(x+1*k,y-4*k),(x-1*k,y-4*k)],'bone',0,2,False)
    c.f([(x-4*k,y-3.5*k),(x-3*k,y-6.5*k),(x,y-8*k),(x+3*k,y-6.5*k),(x+4*k,y-3.5*k),(x,y-2.8*k)],r,.4,3)
    c.px(x-1,y-6*k,'bone',4)

# ---------- gosma de musgo ----------
def gosma(i):
    # largura, altura, avanco, olhos
    w,h,dx,mood=[(28,35,0,'n'),(30,32,0,'n'),(33,26,-6,'z'),(23,45,20,'z'),(35,25,24,'z'),(25,36,-7,'x')][i]
    lift=9 if i==3 else 0
    c=S(W,H); x=58+dx; b=91-lift; t=b-h
    corpo=[(x-w,b-1),(x-w-1,b-6),(x-w+3,b-h*.55),(x-w*.55,t+3),(x,t),(x+w*.55,t+3),(x+w-3,b-h*.55),(x+w+1,b-6),(x+w,b-1),(x,b)]
    m=c.f(corpo,'slm',.1,11)
    c.shift(c.ell(x+2,b-h*.32,w*.62,h*.24),-1,m)                      # miolo mais escuro
    c.f([(x-w*.5,b-7),(x-w*.35,b-11),(x-w*.12,b-9),(x-w*.2,b-5)],'st',-1.2,3)   # pedra engolida
    c.l([(x-w*.62,b-3),(x-w*.2,b-2)],1.3,'lea',2)
    # manto de musgo escorrendo do topo
    y0=t+h*.27; pts=[(x-w*.78,y0+3)]
    for k in range(7): pts+= [(x-w*.72+k*w*.24,y0+(5 if k%2 else -1))]
    pts+=[(x+w*.78,y0+1),(x+w*.5,t+2),(x,t-2),(x-w*.5,t+2)]
    c.fill(c.poly(pts)&(m|c.ell(x,t+1,w*.5,3)),'mus',6,bias=.2,dith=.9,noise=.35,seed=4)
    cogumelo(c,x-w*.32,t+2,1.0); cogumelo(c,x-w*.02,t,.7,'au')
    c.l([(x+w*.3,t+2),(x+w*.38,t-5)],1,'mus',3); c.e(x+w*.42,t-6,2.6,1.5,'mus',.8,2,-.5)
    c.shift(c.ell(x-w*.62,b-h*.38,2.2,h*.13,.3),2,m)                  # brilho
    ex,ey=x+w*.34,b-h*.46; by=ey+min(7,h*.27)
    if mood=='x':
        for e in(ex-7,ex+5): c.l([(e-2,ey-2),(e+2,ey+2)],1.2,'coal',0); c.l([(e+2,ey-2),(e-2,ey+2)],1.2,'coal',0)
        c.l([(ex-4,by+1),(ex-1,by-1),(ex+2,by+1)],1.2,'coal',0)
    else:
        for e in(ex-7,ex+5):
            c.flat(c.ell(e,ey,2.7,3.4),'coal',0); c.px(e-1,ey-2,'lin',4); c.px(e,ey-2,'lin',4)
            if mood=='z': c.flat(c.poly([(e-4,ey-5),(e+4,ey-5),(e+(4 if e<ex else -4),ey-1.5)],False)&m,'slm',2)
        if mood=='n': c.l([(ex-4,by-1),(ex-1,by+.5),(ex+2,by-1)],1.2,'coal',0)
        else: c.flat(c.ell(ex-1,by,5,min(3.4,h*.11))&m,'crm',0); c.px(ex-4,by-1,'bone',4); c.px(ex+2,by-1,'bone',4)
    return c.out()

# ---------- lobo cinzento ----------
def lobo(i):
    # corpo (x,y), cabeca (dx,dy), boca, patas da frente/tras (dx,dy)
    P=[dict(b=(56,64),h=(0,0),j=0,f=(0,0),t=(0,0)),dict(b=(56,65),h=(0,1),j=0,f=(0,0),t=(0,0)),
       dict(b=(48,69),h=(-3,3),j=1,f=(6,0),t=(-2,0)),dict(b=(68,57),h=(4,-1),j=4,f=(17,-15),t=(-13,-4)),
       dict(b=(72,65),h=(5,5),j=2,f=(5,0),t=(-5,0)),dict(b=(50,65),h=(-5,-4),j=2,f=(-3,0),t=(-4,0))][i]
    c=S(W,H); x,y=P['b']; hx,hy=x+27+P['h'][0],y-13+P['h'][1]; g=91
    fx,fy=P['f']; tx,ty=P['t']
    def pata(ax,ay,px,py,dark,tras=False):
        q=-1.3 if dark else 0; mx=(ax+px)/2+(-4 if tras else 1); my=(ay+py)/2+(0 if tras else 1)
        c.limb((ax,ay),(mx,my),5.2 if tras else 4.2,3,'wf',q); c.limb((mx,my),(px,py-2.5),2.8,2.2,'wf',q)
        c.f([(px-2.5,py),(px-2.5,py-3),(px+1.5,py-4),(px+5,py-2),(px+5,py)],'wf',q+.4,3)
    # rabo
    r=[-3,-1,4,-9,0,7][i]
    c.f([(x-20,y-5),(x-29,y-9+r),(x-38,y-7+r*1.4),(x-42,y+1+r),(x-34,y+1+r),(x-24,y+3)],'wf',-.2,5)
    c.f([(x-36,y-6+r*1.3),(x-42,y+1+r),(x-36,y+1+r)],'wf',1.6,3)
    pata(x-15,y+4,x-11+tx,g+ty,True,True); pata(x+15,y+6,x+19+fx,g+fy,True)
    # tronco
    m=c.f([(x-24,y-4),(x-14,y-11),(x+2,y-10),(x+16,y-14),(x+25,y-8),(x+24,y+5),(x+14,y+11),(x-2,y+7),(x-14,y+8),(x-23,y+6)],'wf',.1,9)
    c.shift(c.poly([(x-20,y-9),(x+20,y-14),(x+18,y-7),(x-18,y-4)])&m,-1,m)      # lombo escuro
    c.shift(c.poly([(x-10,y+4),(x+14,y+6),(x+12,y+12),(x-8,y+9)])&m,1,m)
    pata(x-19,y+3,x-22+tx,g+ty,False,True); pata(x+12,y+6,x+11+fx,g+fy,False)
    # juba
    c.f([(x+8,y-13),(x+4,y-6),(x+9,y-4),(x+6,y+2),(x+13,y+3),(x+13,y+10),(x+20,y+7),(x+26,y+9),(hx+3,hy+8),(hx+2,hy-7),(hx-7,hy-9)],'wf',.7,7)
    for a in((x+9,y-5),(x+12,y+2),(x+18,y+6)): c.fold([a,(a[0]+6,a[1]-3)],-1,c.a)
    # cabeca
    j=P['j']
    c.f([(hx-6,hy-6),(hx-7,hy-16),(hx-1,hy-9)],'wf',-1.2,3,False)
    if j: c.f([(hx+2,hy+4),(hx+13,hy+3+j),(hx+15,hy+5+j),(hx+8,hy+7+j),(hx,hy+7)],'wf',-.2,3); c.flat(c.poly([(hx+4,hy+3),(hx+15,hy+2),(hx+13,hy+3+j),(hx+4,hy+5)],False),'crm',1)
    c.f([(hx-8,hy-4),(hx-3,hy-9),(hx+4,hy-8),(hx+9,hy-3),(hx+18,hy-1),(hx+18,hy+3),(hx+8,hy+5),(hx,hy+7),(hx-7,hy+4)],'wf',.5,6)
    c.f([(hx-1,hy-7),(hx+1,hy-17),(hx+5,hy-7)],'wf',.2,3,False); c.l([(hx+1.6,hy-13),(hx+2.4,hy-8)],1.2,'crm',1)
    c.shift(c.poly([(hx+4,hy+1),(hx+18,hy+1),(hx+16,hy+4),(hx+3,hy+6)]),1,c.a)
    c.flat(c.poly([(hx+16,hy-2),(hx+19.5,hy-1.5),(hx+19,hy+1),(hx+16.5,hy+1)],False),'coal',0)
    if i==5: c.l([(hx+3,hy-4),(hx+7,hy-2)],1.3,'coal',0)
    else:
        c.flat(c.poly([(hx+3,hy-4),(hx+8,hy-2.5),(hx+4,hy-1)],False),'au',4); c.px(hx+5,hy-3,'coal',0); c.l([(hx+1,hy-6),(hx+8,hy-3.5)],1.1,'wf',0)
    if j:
        for k in range(3): c.px(hx+8+k*3,hy+4,'bone',4)
        c.px(hx+14,hy+5,'bone',4)
        if j>2: c.px(hx+11,hy+3+j,'bone',4); c.px(hx+13,hy+2+j,'bone',4)
    return c.out()

# ---------- corvo ladrao ----------
def corvo(i):
    # corpo, asa (0 fechada, 1 aberta para cima, 2 aberta para baixo), no ar
    x,y,a,ar,lean=[(58,72,0,0,0),(58,73,0,0,0),(50,56,1,1,-2),(74,60,2,1,6),(64,54,1,1,0),(48,66,1,1,-6)][i]
    c=S(W,H)
    if a:   # asa de tras
        s=-1 if a==1 else 1
        c.f([(x+2,y-6),(x+12,y+s*18-4),(x+22,y+s*27-4),(x+20,y+s*17),(x+15,y+s*8)],'cw',-1.2,5)
    # cauda
    for k in(0,1,2): c.f([(x-12,y+1),(x-28,y+5+k*4-lean*.6),(x-27,y+8+k*4-lean*.6),(x-10,y+7)],'cw',-.5+k*.2,3)
    # pernas
    if ar:
        for k in(-3,3): c.l([(x+k,y+10),(x+k-5,y+15)],1.4,'au',1); c.l([(x+k-5,y+15),(x+k-8,y+14)],1.2,'au',2)
    else:
        for k in(-3,4): c.l([(x+k,y+10),(x+k,91)],1.6,'au',1); c.l([(x+k-2,90.5),(x+k+4,90.5)],1.4,'au',2)
    m=c.f([(x-15,y+1),(x-8,y-8),(x+3,y-12),(x+12,y-8),(x+13,y+2),(x+6,y+10),(x-4,y+11),(x-12,y+7)],'cw',.2,8)
    c.shift(c.ell(x+7,y+2,5,6),1,m)
    hx,hy=x+13+lean*.5,y-16+max(0,lean*.7)
    c.f([(hx-9,hy+11),(hx-8,hy),(hx-2,hy-7),(hx+5,hy-5),(hx+8,hy+2),(hx+4,hy+9),(hx,hy+13)],'cw',.4,6)
    for k in range(3): c.f([(hx-6+k*2,hy-3-k),(hx-12+k*2,hy-9-k*2),(hx-2+k*2,hy-6)],'cw',.2,2,False)     # topete
    # bico com moeda
    c.f([(hx+6,hy-3),(hx+17,hy+1),(hx+18,hy+4),(hx+7,hy+3)],'au',-.6,3); c.f([(hx+6,hy+3),(hx+15,hy+4),(hx+7,hy+7)],'au',-1.6,2)
    if i!=5: c.e(hx+17,hy+6,3.4,3.4,'au',1.2,3); c.px(hx+17,hy+6,'au',2); c.px(hx+16,hy+4,'au',5)
    else: c.e(hx+27,hy-6,3.4,3.4,'au',1.2,3); c.px(hx+26,hy-8,'au',5)
    # venda de ladrao
    c.f([(hx-9,hy-3),(hx+8,hy-4),(hx+8,hy+1),(hx-9,hy+2)],'crm',.2,3,False); c.f([(hx-9,hy-1),(hx-18,hy-5),(hx-16,hy),(hx-19,hy+5),(hx-8,hy+2)],'crm',-.3,2)
    if i==5: c.l([(hx+1,hy-2),(hx+5,hy)],1.2,'lin',4)
    else: c.flat(c.ell(hx+3.5,hy-1,2.3,2),'lin',4); c.px(hx+4,hy-1,'coal',0); c.px(hx+4,hy-2,'coal',0)
    # bolsa a tiracolo
    c.l([(x-6,y-7),(x+9,y+4)],1.5,'lea',1); c.f([(x+3,y+2),(x+11,y+1),(x+13,y+9),(x+7,y+12),(x+2,y+9)],'lea',.6,4); c.px(x+7,y+5,'au',4); c.px(x+8,y+5,'au',3)
    # asa da frente
    if a==0:
        w=c.f([(x-13,y-2),(x-4,y-8),(x+4,y-4),(x+2,y+4),(x-8,y+8),(x-22,y+9)],'cw',.7,5)
        for k in(0,1): c.fold([(x-17+k*3,y+7-k*3),(x-3+k*2,y+2-k*3)],-1,w)
    else:
        s=-1 if a==1 else 1; q=[(x+3,y-5),(x-1,y+s*16-3),(x-7,y+s*29-3),(x-12,y+s*23-3),(x-16,y+s*25-2),(x-18,y+s*17-2),(x-22,y+s*16),(x-19,y+s*7),(x-10,y+3)]
        w=c.f(q,'cw',.7,7)
        for k in range(3): c.fold([(x-8-k*5,y+s*(24-k*5)-3),(x-4-k*2,y+s*6-2)],-1,w)
    return c.out()

# ---------- javali de musgo ----------
def javali(i):
    P=[dict(x=56,y=58,h=(0,0),f=(0,0),t=(0,0)),dict(x=56,y=59,h=(0,1),f=(0,0),t=(0,0)),
       dict(x=48,y=61,h=(-3,9),f=(5,-6),t=(-2,0)),dict(x=70,y=57,h=(5,7),f=(13,-9),t=(-13,-5)),
       dict(x=68,y=58,h=(6,-8),f=(6,0),t=(-6,0)),dict(x=50,y=59,h=(-3,-7),f=(-3,0),t=(-3,0))][i]
    c=S(W,H); x,y=P['x'],P['y']; hx,hy=x+28+P['h'][0],y+3+P['h'][1]; g=91; fx,fy=P['f']; tx,ty=P['t']
    def pata(ax,ay,px,py,q,wd=7):
        c.limb((ax,ay),((ax+px)/2,(ay+py)/2),wd,5,'bo',q); c.limb(((ax+px)/2,(ay+py)/2),(px,py-4),4.8,3.6,'bo',q)
        c.f([(px-4.5,py),(px-4,py-5),(px+4,py-5),(px+5.5,py)],'coal',.3+q*.4,3,False)
    c.l([(x-36,y-6),(x-42,y-10),(x-43,y-4),(x-40,y-3)],1.8,'bo',2)      # rabinho
    pata(x-19,y+12,x-15+tx,g+ty,-1.4); pata(x+15,y+13,x+22+fx,g+fy,-1.4)
    m=c.f([(x-37,y),(x-33,y-15),(x-18,y-23),(x+2,y-29),(x+20,y-26),(x+32,y-14),(x+32,y+8),(x+18,y+18),(x-6,y+18),(x-28,y+16)],'bo',.1,16)
    c.shift(c.poly([(x-28,y+9),(x+22,y+11),(x+16,y+20),(x-24,y+18)])&m,-1,m)
    for k in range(9): a=x-26+k*6; c.fold([(a,y+4+(k*5)%7),(a-3,y+9+(k*5)%7)],1 if k%2 else -1,m,1.2)
    pata(x-26,y+10,x-28+tx,g+ty,0,8.5); pata(x+10,y+12,x+9+fx,g+fy,0,8)
    # manto de musgo com franja
    pts=[(x-37,y-4)]
    for k in range(12): pts.append((x-35+k*5.6,y+(3 if k%2 else -7)-k*.35+(k*7%4)))
    pts+=[(x+32,y-12),(x+22,y-28),(x+3,y-32),(x-18,y-26),(x-34,y-17)]
    mu=c.fill(c.poly(pts),'mus',10,bias=.1,dith=1.0,noise=.4,seed=9)
    rng=np.random.default_rng(3)
    for _ in range(20): a,b=x+rng.uniform(-28,24),y-rng.uniform(4,24); c.shift(c.ell(a,b,2.6,1.5,rng.uniform(-1,1)),1 if rng.random()<.6 else -1,mu)
    for a,b in((-24,-21),(-12,-27),(8,-31),(17,-28)):       # samambaias
        for d in(-4,0,4): c.l([(x+a,y+b+3),(x+a+d,y+b-5+abs(d)*.5)],1.2,'mus',4 if d<=0 else 3)
    cogumelo(c,x-17,y-22,1.35); cogumelo(c,x-7,y-27,1.0,'au'); cogumelo(c,x+1,y-29,1.5)
    # cabeca
    c.f([(hx-6,hy-14),(hx-14,hy-24),(hx+1,hy-17)],'bo',-1,3)
    k=c.f([(hx-15,hy-9),(hx-6,hy-18),(hx+5,hy-15),(hx+14,hy-6),(hx+23,hy-1),(hx+24,hy+7),(hx+14,hy+11),(hx+2,hy+14),(hx-11,hy+11)],'bo',.5,10)
    c.shift(c.poly([(hx-8,hy+6),(hx+16,hy+7),(hx+4,hy+15),(hx-10,hy+12)])&k,-1,k)
    c.fill(c.poly([(hx-17,hy-10),(hx-6,hy-20),(hx+5,hy-16),(hx+7,hy-11),(hx+1,hy-12),(hx-2,hy-7),(hx-7,hy-9),(hx-10,hy-2),(hx-15,hy-3)]),'mus',5,bias=.4,dith=.9,noise=.3,seed=2)
    c.f([(hx-1,hy-13),(hx-3,hy-25),(hx+7,hy-13)],'bo',.3,3); c.l([(hx-.5,hy-20),(hx+2,hy-14)],1.6,'crm',1)
    c.f([(hx+20,hy-3),(hx+25,hy-3),(hx+27,hy+3),(hx+25,hy+8),(hx+20,hy+8)],'crm',.6,4); c.px(hx+24,hy,'coal',0); c.px(hx+24,hy+1,'coal',0); c.px(hx+24,hy+4,'coal',0)
    c.l([(hx+4,hy+9),(hx+12,hy+8),(hx+19,hy+9)],1.2,'bo',0)
    c.f([(hx+9,hy+10),(hx+15,hy+9),(hx+22,hy+3),(hx+24,hy-6),(hx+19,hy-1),(hx+14,hy+3)],'bone',.5,3)       # presa
    if i==5: c.l([(hx+3,hy-6),(hx+9,hy-3)],1.5,'coal',0)
    else:
        c.flat(c.ell(hx+6,hy-4,3.4,2.4),'coal',0); c.flat(c.ell(hx+6.5,hy-4,2,1.4),'au',5 if i in(2,3) else 4); c.px(hx+7,hy-4,'crm',2); c.l([(hx+1,hy-9),(hx+10,hy-5)],1.8,'bo',0)
    if i in(2,3): c.l([(hx+28,hy+4),(hx+32,hy+3)],1.3,'lin',4); c.l([(hx+28,hy+7),(hx+31,hy+9)],1.3,'lin',3)
    return c.out()

INIMIGOS={'gosma_de_musgo':gosma,'lobo_cinzento':lobo,'corvo_ladrao':corvo,'javali_de_musgo':javali}
# ---------- variacoes por troca de cor ----------
def com(cores,f):
    def g(i):
        antes={k:R[k] for k in cores}; R.update(cores)
        try: return f(i)
        finally: R.update(antes)
    return g
INIMIGOS['javali_seco']=com({'mus':hexs('2a1c12 4a3320 73552f 9c7b42 c4a25c e6cd8c')},javali)   # musgo seco, depois do vapor
INIMIGOS['lobo_alfa']=com({'wf':hexs('0e0a14 1e1626 352538 543a4c 7d5a66 b8949a')},lobo)

if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','inimigos')
    os.makedirs(saida,exist_ok=True)
    for nome,f in INIMIGOS.items():
        b=Image.new('RGBA',(W*6,H)); [b.paste(f(i),(i*W,0)) for i in range(6)]; b.save(f'{saida}/{nome}.png')
