"""Efeitos de batalha em pixel art, na mesma escala dos personagens (24 px = 1 unidade).
Cada efeito e uma folha horizontal em assets/efeitos/. O que tem direcao aponta para a direita.
Uso: python3 tools/efeitos.py [pasta de saida]"""
import os, sys, math
from multiprocessing import Pool
from PIL import ImageFont
from herois import *
R.update({
 'agua': hexs('123a86 2160bf 3a8cec 72b7ff b9e8ff ffffff'),
 'fogo': hexs('5a1424 a8261f e2541f f98a24 ffc845 fff3a6 ffffff'),
 'raio': hexs('7a3a10 d9781f ffb52e ffe27a fffbd6 ffffff'),
 'vapor':hexs('5b6a94 8597c4 b4c4e2 dbe6f6 f6faff ffffff'),
 'alma': hexs('0b3a44 0f6b70 1fa79a 4fe0c0 a5ffe2 f4fffb'),
 'tinta':hexs('5a0f1c 8f1a26 c92f38 e2503f ff8d6a'),
 'aco':  hexs('3a5a9c 6ba4f2 b9d8ff e6f1fc ffffff'),
 'ouro': hexs('6a3a10 b8741c ebb83f ffe27a fffbd6'),
 'lodo': hexs('17301f 2a5a2c 4f8a38 86b84a c6e07a'),
 'po':   hexs('3c2a2a 6b4a38 9c7450 c8a274 ead2a4'),
 'osso': hexs('6a4a40 a88a6a dcc49a f6ead0 ffffff'),
 'corte_v':hexs('5a0f1c a8261f e2503f ff9d7a fff0e0'),
 'mad':  hexs('22100c 47221a 71392a 9c573b c98055'),
 'erro': hexs('2a1046 d92f8a 35e0e0 f4fffb'),
})
FONTE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','fonts','PressStart2P.ttf')

# ---------- base ----------
def grade(w,h):
    """x e y medidos a partir do centro do quadro"""
    y,x=np.mgrid[:h,:w].astype(float); return x-w/2+.5,y-h/2+.5
def ruido(w,h,escala,seed):
    """ruido suave entre -1 e 1"""
    r=np.random.default_rng(seed).normal(0,1,(h,w)); r=nd.gaussian_filter(r,escala,mode='wrap'); return r/(np.abs(r).max()+1e-9)
def folha(quadros):
    h,w=quadros[0].shape[:2]; f=np.zeros((h,w*len(quadros),4),np.uint8)
    for i,q in enumerate(quadros): f[:,i*w:(i+1)*w]=q
    return Image.fromarray(f)
def vazio(w,h): return np.zeros((h,w,4),np.uint8)
def niveis(o,v,r,cortes):
    """pinta o campo v em cima de o: cada corte vencido sobe um tom da rampa"""
    for k,c in enumerate(cortes):
        m=v>c; o[m]=(*R[r][min(k,len(R[r])-1)],255)
    return o
def pinta(o,m,r,k): o[m]=(*R[r][k],255); return o
def linha(w,h,pts,esp):
    im=Image.new('L',(w*4,h*4)); ImageDraw.Draw(im).line([(a*4+2,b*4+2) for a,b in pts],fill=255,width=max(1,int(esp*4)),joint='curve')
    return np.asarray(im).reshape(h,4,w,4).mean((1,3))>110
def disco(w,h,cx,cy,r): x,y=grade(w,h); return (x-cx)**2+(y-cy)**2<=r*r
def letras(texto,escala=1):
    f=ImageFont.truetype(FONTE,8); im=Image.new('1',(len(texto)*8,8)); ImageDraw.Draw(im).text((0,0),texto,font=f,fill=1)
    a=np.asarray(im); return np.kron(a,np.ones((escala,escala),bool)).astype(bool)
def cola(o,m,x,y,cor):
    h,w=m.shape; X,Y=int(x),int(y); sub=o[max(Y,0):Y+h,max(X,0):X+w]; mm=m[max(-Y,0):max(-Y,0)+sub.shape[0],max(-X,0):max(-X,0)+sub.shape[1]]
    sub[mm]=(*cor,255); return o
def borda(o,cor):
    """contorno de 1 px por fora"""
    a=o[...,3]>0; m=nd.binary_dilation(a)&~a; o[m]=(*cor,255); return o
def raio(w,h,a,b,seed,desvio=7,passos=7):
    """caminho quebrado de um relampago"""
    g=np.random.default_rng(seed); n=(-(b[1]-a[1]),b[0]-a[0]); d=math.hypot(*n) or 1; p=[a]
    for i in range(1,passos):
        t=i/passos; k=g.uniform(-desvio,desvio); p.append((a[0]+(b[0]-a[0])*t+n[0]/d*k,a[1]+(b[1]-a[1])*t+n[1]/d*k))
    return p+[b]

# ---------- agua (Binga) ----------
def gota(i):
    w,h=28,16; x,y=grade(w,h); n=ruido(w,h,1.6,20+i)
    v=1-np.sqrt((np.where(x>4,x-4,(x-4)*.42)/6.2)**2+(y/5.6)**2)+n*.16
    o=niveis(vazio(w,h),v,'agua',(0,.16,.34,.56,.8))
    return pinta(o,disco(w,h,6,-2,1.3),'agua',5)
def espirro(i,r='agua',w=112,h=72,seed=5,forca=1.0):
    """coroa que sobe do chao e cai em gotas; o pe do quadro e o chao"""
    t=(i+.6)/8; g=np.random.default_rng(seed); o=vazio(w,h); n=len(R[r]); x,y=grade(w,h); chao=h/2-3
    for k in range(38):
        a=g.uniform(-1.25,1.25); v0=g.uniform(46,92)*forca; dx=math.sin(a)*v0*.72*t; dy=-math.cos(a)*v0*t+86*t*t
        px,py=dx,chao+dy; raio_=g.uniform(2.6,6.4)*(1.05-t*.7)
        if py>chao+1 or raio_<.7: continue
        q=1-np.sqrt((x-px)**2+(y-py)**2)/raio_; niveis(o,q,r,(0,.2,.42,.62,.82)[:n])
    if t<.75:                                            # lencol de agua da coroa
        alt=34*math.sin(min(1,t*1.5)*math.pi)*forca; larg=12+46*t
        rr=ruido(w,h,2.2,seed+i); topo=chao-alt*(.62+.26*np.cos(x*.3+seed)+.12*np.cos(x*.71))+rr*9
        v=np.where((np.abs(x)<larg)&(y>topo)&(y<chao),(y-topo)/max(8,alt)*.9+.1+rr*.25,-1)
        v=np.where(np.abs(x)<larg*max(0,t*1.5-.35),-1,v); m=v>0
        for k,c in enumerate((0,.25,.55)): pinta(o,v>c,r,min(n-1,(4,3,2)[k]))
    e=np.sqrt((x/(14+44*t))**2+((y-chao+1)/(2.4+3*t))**2); pinta(o,(e<1)&(e>t*1.02),r,min(3,n-2)); return o
def pingos(i):
    """gotas que escorrem de quem esta Encharcado; repete"""
    w,h=72,84; o=vazio(w,h); g=np.random.default_rng(8)
    for k in range(11):
        x0=g.uniform(-28,28); f=(g.uniform(0,1)+i/8)%1; y0=g.uniform(-34,-4); py=y0+(h/2-3-y0)*f*f
        if f<.9:
            q=1-np.sqrt(((grade(w,h)[0]-x0)/2.1)**2+((grade(w,h)[1]-py)/(2.4+2*f))**2); niveis(o,q,'agua',(0,.12,.35,.65))
        else: x,y=grade(w,h); e=np.sqrt(((x-x0)/5)**2+((y-h/2+3)/1.6)**2); pinta(o,(e<1)&(e>.45),'agua',3)
    return o
def poca(i):
    """poca vista de cima, para deitar no chao"""
    w=h=128; x,y=grade(w,h); t=min(1,(i+1)/5); a=np.arctan2(y,x); d=np.hypot(x,y)
    lim=58*math.sin(t*math.pi/2)*(1+.07*np.sin(a*5+1)+.05*np.sin(a*9))*(1 if i<8 else (1-.33*(i-7)))
    o=vazio(w,h); m=d<lim; pinta(o,m,'agua',2); pinta(o,m&(d>lim-4),'agua',1); pinta(o,m&(d>lim-2),'agua',4)
    for k in range(3):
        r=(i*9+k*22)%62; pinta(o,m&(np.abs(d-r)<1.3)&(np.sin(a*3+k*2+i)>-.35),'agua',4)
    pinta(o,m&(ruido(w,h,3,3)>.42)&(d<lim-6),'agua',3); return o
def gotao(i):
    """gota gigante que cai do ceu"""
    w,h=64,88; x,y=grade(w,h); n=ruido(w,h,3,40+i)
    corpo=np.where(y>10,((x/25)**2+((y-10)/27)**2),((x/(25*np.clip((y+44)/54,.02,1)**.8))**2)); v=1-corpo+n*.05; v=np.where(y<-43,-1,v)
    o=niveis(vazio(w,h),v,'agua',(0,.1,.3)); pinta(o,(v>.12)&(((x-6)/15)**2+((y-16)/16)**2<1),'agua',3)
    pinta(o,((x+11)/3.6)**2+((y-3-i%2)/10)**2<1,'agua',5); pinta(o,((x+9)/2.4)**2+((y-20)/2.6)**2<1,'agua',5); return o

# ---------- fogo, raio e vapor (Binga) ----------
def faisca(i):
    w=h=56; o=vazio(w,h); x,y=grade(w,h); g=np.random.default_rng(60+i)
    niveis(o,1-np.hypot(x,y)/19+ruido(w,h,2,61+i)*.42,'fogo',(.05,.2,.34,.5))
    for k in range(5):
        a=k*1.257+i*.8+g.uniform(-.3,.3); r=g.uniform(17,26); p=raio(w,h,(w/2,h/2),(w/2+math.cos(a)*r,h/2+math.sin(a)*r),k*9+i,4,5)
        pinta(o,linha(w,h,p,2.1),'raio',3); pinta(o,linha(w,h,p,1),'raio',5)
    pinta(o,disco(w,h,0,0,7.5+i%2),'raio',4); pinta(o,disco(w,h,0,0,5),'raio',5); return o
def explosao(i,r='fogo',tam=112,seed=70):
    """bola que cresce, rasga por dentro e vira fumaca"""
    n=10; w=h=tam; t=(i+.7)/n; x,y=grade(w,h); d=np.hypot(x,y*1.06); a=np.arctan2(y,x)
    raio_=(tam/2-4)*(1-(1-min(1,t*1.7))**2.6); nz=ruido(w,h,4.2,seed)*.55+ruido(w,h,2,seed+1)*.25
    v=1-d/raio_+nz*(.35+.5*t); v=np.where(d>tam/2-1.5,-1,v)
    furo=max(0,t-.3)*1.55; rasgo=ruido(w,h,4.6,seed+2)*.55+.5-d/tam*.35
    v=np.where(rasgo<furo*1.02,-1,v)
    esfria=t*.62; o=niveis(vazio(w,h),v,r,(.0,.06+esfria*.35,.13+esfria*.6,.22+esfria*.9,.34+esfria*1.25,.48+esfria*1.7,.62+esfria*2.4))
    if i<2:                                              # clarao em estrela
        s=np.abs(x)**.62+np.abs(y)**.62; pinta(o,s<(5.6 if i else 7.6)*(tam/112)**.62,r,len(R[r])-1)
    g=np.random.default_rng(seed+3)
    for k in range(16):                                  # fagulhas
        b=g.uniform(0,6.28); q=g.uniform(.5,1.05)*(tam/2-4)*(1-(1-t)**2); s=2.6*(1-t)+.4
        pinta(o,disco(w,h,math.cos(b)*q,math.sin(b)*q+t*t*12,s),r,4 if t<.6 else 2)
    return o
def nuvem(i,r='vapor',tam=144,n=11,seed=80):
    """vapor: bolas que sobem e se desfazem"""
    w,h=tam,tam; t=(i+.6)/n; x,y=grade(w,h); g=np.random.default_rng(seed); luz=np.full((h,w),-1.); 
    for k in range(19):
        a=g.uniform(0,6.28); q=g.uniform(.1,.72)*tam/2*(1-(1-t)**3); s=g.uniform(.13,.25)*tam*(math.sin(min(1,t*2.2)*math.pi/2))*(1-t*.35)
        cx,cy=math.cos(a)*q,math.sin(a)*q*.72-t*tam*.13; e=np.hypot(x-cx,y-cy)/max(1,s)
        l=np.where(e<1,.55+(-(x-cx)*.5-(y-cy)*.75)/max(1,s)*.5+(1-e)*.12,-1); luz=np.maximum(luz,l)
    luz=np.where(ruido(w,h,3.6,seed+1)*.5+.5<max(0,t-.38)*1.6,-1,luz)
    m=luz>-1; o=vazio(w,h); pinta(o,m,r,0)
    for k,c in enumerate((.22,.42,.66,.9)): pinta(o,m&(luz>c),r,min(k+1,len(R[r])-1))
    return o
def vapor(i):
    """vapor com relampagos: a Faisca em alvo Encharcado"""
    o=nuvem(i); w=h=144
    if i<6:
        for k in range(5):
            a=k*1.257+i*1.7; q=58; p=raio(w,h,(w/2,h/2),(w/2+math.cos(a)*q,h/2+math.sin(a)*q),k*7+i*31,11,8)
            pinta(o,linha(w,h,p,3.6),'raio',2); pinta(o,linha(w,h,p,1.7),'raio',5)
    if i<2: x,y=grade(w,h); pinta(o,np.abs(x)**.6+np.abs(y)**.6<(9.6 if i==0 else 6.5),'raio',5)
    return o

# ---------- bomba de combustivel (Binga) ----------
def bomba(i):
    """bomba de posto magica; o visor enche em 8 quadros"""
    w,h=56,80; c=S(w,h)
    c.f([(13,78),(43,78),(43,73),(13,73)],'st',-1,3,False); c.f([(16,74),(40,74),(40,14),(37,10),(19,10),(16,14)],'crm',.2,7,False)
    c.f([(19,34),(37,34),(37,16),(19,16)],'coal',-.4,3,False); c.f([(14,12),(42,12),(40,4),(16,4)],'au',.4,4,False)
    c.f([(20,70),(36,70),(36,42),(20,42)],'lin',-.4,3,False)
    cheio=int(round((i+1)/8*24)); c.flat(c.poly([(22,68),(34,68),(34,68-cheio),(22,68-cheio)],False),'cob',3)
    c.flat(c.poly([(22,68-cheio+2),(34,68-cheio+2),(34,68-cheio),(22,68-cheio)],False),'cob',5)
    for k in range(4): c.l([(31,46+k*6),(34,46+k*6)],1,'coal',1)
    c.l([(40,30),(48,34),(49,52),(45,58),(43,48),(41,46)],2,'coal',2); c.l([(40,30),(48,34),(49,52)],.8,'coal',4)
    o=np.asarray(c.out()).copy(); cola(o,letras('%02d'%((i+1)*3)),20,21,R['raio'][3]); return o
def orbe(i,r='agua'):
    w=h=18; x,y=grade(w,h); v=1-np.hypot(x,y)/(6.4+(i%2)*1.4)+ruido(w,h,1.4,90+i)*.14; o=niveis(vazio(w,h),v,r,(0,.12,.3,.5,.7))
    return pinta(o,(np.abs(x)+np.abs(y)<(8.6 if i%2 else 6))&((np.abs(x)<.8)|(np.abs(y)<.8)),r,len(R[r])-1)

# ---------- circulos de magia ----------
def circulo(i,r,pontas,seed):
    """circulo de runas visto de cima; os 6 primeiros quadros desenham, o resto brilha"""
    w=h=120; x,y=grade(w,h); d=np.hypot(x,y); a=(np.arctan2(y,x)+math.pi)/(2*math.pi); t=min(1,(i+1)/6); o=vazio(w,h); m=a<t+.001
    forte=len(R[r])-1; b=forte-(i%2)
    pinta(o,(np.abs(d-57)<1.6)&m,r,b-1); pinta(o,(np.abs(d-44)<1.1)&m,r,b-1); pinta(o,(np.abs(d-20)<1.1)&m,r,b-1)
    p=[(w/2+math.cos(k*2*math.pi/pontas-math.pi/2)*43,h/2+math.sin(k*2*math.pi/pontas-math.pi/2)*43) for k in range(pontas)]
    salto=2; estrela=np.zeros((h,w),bool)
    for k in range(pontas): estrela|=linha(w,h,[p[k],p[(k+salto)%pontas]],1.8)
    pinta(o,estrela&(d<44*t+2),r,b)
    g=np.random.default_rng(seed)
    for k in range(16):                                  # runas entre os aneis
        if k/16>t: break
        u=k/16*2*math.pi-math.pi; cx,cy=w/2+math.cos(u)*50.5-3,h/2+math.sin(u)*50.5-3; q=g.random((6,6))<.45; q[:,2]=True; cola(o,q&(np.add.outer(np.arange(6),np.arange(6))%5<4),cx,cy,R[r][b])
    pinta(o,(d<9+i%2*2)&(d>4),r,b); return o

# ---------- aco e giz (Dodo) ----------
def corte(i,r='aco',w=120,h=112,gira=0.0,seed=1):
    """rastro de lamina em meia-lua: nasce, passa e se desfaz"""
    x,y=grade(w,h); c,s=math.cos(gira),math.sin(gira); X,Y=x*c+y*s,-x*s+y*c; X=X+22
    d=np.hypot(X,Y*.92); a=np.arctan2(Y*.92,X); n=len(R[r])-1
    ini,fim=[(-1.45,-.75),(-1.45,.35),(-1.3,1.4),(-.6,1.5),(.15,1.52),(.8,1.52)][i]; meio=(ini+fim)/2; meia=(fim-ini)/2
    f=np.clip(1-((a-meio)/meia)**2,0,1); cheio=(5,17,20,15,9,4)[i]; fora=54; v=(d-(fora-cheio*f))/np.maximum(cheio*f,.01)
    m=(d<fora)&(v>0)&(f>.02)&(X>0); o=vazio(w,h); nz=ruido(w,h,2.4,seed)*.3 if i>2 else 0
    for k in range(n+1): pinta(o,m&(v+nz>k/(n+1)*.9),r,k)
    if i>3: o[(ruido(w,h,2,seed+4)*.5+.5<(i-3)*.24)]=0
    return o
def estrela(i,r='ouro',tam=72):
    """batida seca"""
    w=h=tam; x,y=grade(w,h); o=vazio(w,h); n=len(R[r])-1; q=(.72,1,.86,.62,.4)[i]*tam/2; furo=(0,0,.38,.66,.84)[i]
    for g0,k,esc in((0,n-2,1),(math.pi/4,n-1,.72),(0,n,.62)):
        c,s=math.cos(g0),math.sin(g0); X,Y=np.abs(x*c+y*s),np.abs(-x*s+y*c); f=(X/(q*esc))**.55+(Y/(q*esc))**.55; pinta(o,f<1,r,k)
    o[np.hypot(x,y)<furo*q*.62]=0
    for k in range(8):
        a=k*math.pi/4+.39; z=q*(.5+.12*i); p=[(w/2+math.cos(a)*z,h/2+math.sin(a)*z),(w/2+math.cos(a)*min(tam/2-2,z*1.35),h/2+math.sin(a)*min(tam/2-2,z*1.35))]; pinta(o,linha(w,h,p,1.6),r,n-1 if i<3 else 1)
    return o
def carimbo(i):
    """carimbo de professor, do tamanho de um boi"""
    w,h=104,104; c=S(w,h)
    c.e(52,18,17,14,'crm',.6,12); c.e(46,12,4,3,'crm',2.4); c.f([(45,28),(59,28),(62,52),(42,52)],'crm',.1,8); c.f([(41,50),(63,50),(66,57),(38,57)],'au',.4,4,False)
    c.f([(20,58),(84,58),(92,82),(12,82)],'lea',.6,14,False); c.l([(22,61),(82,61)],1.6,'lea',4); c.f([(10,81),(94,81),(94,91),(10,91)],'coal',.2,4,False); c.f([(14,90),(90,90),(90,97),(14,97)],'crm',-.2,3,False)
    return np.asarray(c.out()).copy()
def reprovado(i,texto='REPROVADO'):
    """marca de tinta: bate torta, seca e se desfaz"""
    m=letras(texto,2); w,h=m.shape[1]+24,72; q=np.zeros((h,w),bool); q[29:29+m.shape[0],12:12+m.shape[1]]=m
    y,x=np.mgrid[:h,:w]; cx=(x>5)&(x<w-6)&(y>20)&(y<h-21); q|=cx&~((x>8)&(x<w-9)&(y>23)&(y<h-24))
    im=Image.fromarray((q*255).astype(np.uint8)).rotate(9,Image.NEAREST); q=np.asarray(im)>0
    if i==0: q=nd.binary_dilation(q)
    o=vazio(w,h); q&=ruido(w,h,1.1,33)>(-.52 if i<5 else (-.1,.18)[i-5]); base=nd.binary_dilation(q)
    if i<5: pinta(o,base,'tinta',0)
    pinta(o,q,'tinta',4 if i==0 else (3 if i<3 else 2)); return o
def papel(i):
    """prova voando"""
    w=h=20; c=S(w,h); k=(1,.55,.15,.6)[i]; s=(0,2,1,-2)[i]
    c.f([(10-7*k,3+s),(10+7*k,3-s),(10+7*k,16-s),(10-7*k,16+s)],'lin',.5,3,False,False)
    if k>.3:
        for j in range(3): c.l([(10-4*k,7+j*3),(10+4*k,7+j*3)],1,'crm' if j==0 else 'lin',2 if j==0 else 1)
    return np.asarray(c.out()).copy()
def onda(i,r='aco',tam=160):
    """aneis de voz"""
    w=h=tam; x,y=grade(w,h); d=np.hypot(x,y); a=np.arctan2(y,x); o=vazio(w,h); t=(i+1)/9; n=len(R[r])-1
    for k in range(3):
        u=t*1.25-k*.17
        if 0<u<1:
            q=(tam/2-2)*(1-(1-u)**1.8); e=(1-u)*8+1; m=(d<q)&(d>q-e)&(np.sin(a*12+k)>(-1.1 if u<.55 else -1+(u-.55)*3.4)); pinta(o,m,r,max(1,n-1-k)); pinta(o,m&(d>q-e*.45),r,n)
    return o
def balao(i,texto,r_txt='crm',tom=2):
    """balao de fala com contorno; os 2 primeiros quadros crescem"""
    m=letras(texto,2); w,h=m.shape[1]+28,48; x,y=grade(w,h); k=(.45,1.08,1,1,1,1)[i]; o=vazio(w,h); W,H=(w/2-3)*k,16*k
    corpo=((np.abs(x)/W)**4+(np.abs(y+4)/H)**4<1)|((y>H-8)&(y<H+4)&(np.abs(x+w*.12)<(H+4-y)*.7)); pinta(o,corpo,'lin',4); pinta(o,corpo&(y>H*.45-4),'lin',3); borda(o,R['coal'][0])
    if i: cola(o,m,14,h/2-4-7,R[r_txt][tom])
    return o
def silencio(i): return balao(i,'SHHH!')
def pontinhos(i):
    w,h=60,40; x,y=grade(w,h); o=vazio(w,h); c=((np.abs(x)/26)**4+(np.abs(y+4)/12)**4<1)|((y>6)&(y<14)&(np.abs(x)<(14-y)*.7)); pinta(o,c,'lin',4); pinta(o,c&(y>2),'lin',3); borda(o,R['coal'][0])
    for k in range(3):
        if k<=i%4: pinta(o,disco(w,h,-13+k*13,-4,3.2),'coal',1)
    return o
def escudo(i):
    """redoma de vidro da defesa"""
    w,h=104,112; x,y=grade(w,h); e=np.sqrt((x/48)**2+((y)/54)**2); o=vazio(w,h); r='aco'; t=(i+1)/9; a=np.arctan2(y,x)
    m=(e<1)&(e>.93); vis=(np.abs(a-math.pi/2)/math.pi<t*2.2)|(np.abs(a+1.5*math.pi)/math.pi<t*2.2) if i<4 else np.ones((h,w),bool)
    if i>5: vis=ruido(w,h,3,12)*.5+.5>(i-5)*.26
    pinta(o,m&vis,r,2); pinta(o,(e<.97)&(e>.94)&vis,r,4)
    faixa=(x*.8+y*.5)-(-70+i*22); pinta(o,(e<.92)&(np.abs(faixa)<4.5)&((x.astype(int)+y.astype(int))%2==0),r,4); pinta(o,(e<.92)&(np.abs(faixa-13)<1.6)&((x.astype(int)+y.astype(int))%2==0),r,3)
    pinta(o,(np.abs(np.sqrt((x/40)**2+(y/46)**2)-1)<.03)&(x<-6)&(y<-14)&vis,r,4); return o

# ---------- espiritos e internet ruim (Daniel) ----------
def coluna(i,r='alma'):
    """pilar de luz por onde o espirito chega; o pe do quadro e o chao"""
    w,h=80,144; x,y=grade(w,h); o=vazio(w,h); n=len(R[r])-1; larg=(4,14,26,28,25,20,13,7,3)[i]; X=np.abs(x+np.sin(y*.12+i*1.3)*1.6)
    topo=ruido(w,h,2.4,100+i)*10; m=(X<larg)&(y>-h/2+6+topo+np.maximum(0,i-4)*9)
    listra=np.sin(x*.9+np.sin(y*.07-i*.9)*2.2); v=1-X/max(1,larg)+listra*.2+ruido(w,h,2.2,110+i)*.2
    for k,c in enumerate((-.2,.18,.42,.66,.9)): pinta(o,m&(v>c),r,min(k+1,n))
    if i>4: o[(ruido(w,h,2.6,7)*.5+.5<(i-4)*.17)]=0
    g=np.random.default_rng(9)
    for k in range(14):
        px,py=g.uniform(-36,36),h/2-((g.uniform(0,1)+i/9)%1)*h; pinta(o,(np.abs(x-px)<1.3)&(np.abs(y-py)<3.2),r,n-1)
    return o
def aura(i,r='alma'):
    """sopro que sobe em espiral em volta do corpo"""
    w,h=104,120; x,y=grade(w,h); o=vazio(w,h); t=(i+1)/10; n=len(R[r])-1
    for k in range(4):
        f=t*1.5-k*.15
        if not 0<f<1: continue
        for s in np.linspace(0,1,46):
            a=s*4.4+f*5+k*1.6; q=(46-10*f)*(.75+.25*math.sin(k)); px,py=math.cos(a)*q,h/2-10-f*78-s*20+math.sin(a)*8; e=(1-abs(s*2-1))*4.4*(1-f*.55)
            if e>.6: m=disco(w,h,px,py,e); pinta(o,m,r,(n-2 if math.sin(a)<0 else n-1)); pinta(o,disco(w,h,px,py-e*.3,e*.45),r,n)
    return o
def carregando(i):
    """rodinha de carregamento"""
    w=h=48; o=vazio(w,h); fundo=disco(w,h,0,0,22); pinta(o,fundo,'coal',0); pinta(o,disco(w,h,0,0,20.5),'coal',1)
    for k in range(8):
        a=k*math.pi/4-math.pi/2; q=(i-k)%8; pinta(o,disco(w,h,math.cos(a)*13.5,math.sin(a)*13.5,3.9-q*.27),'alma',max(1,5-q*2//3) if q<7 else 1)
    return o
def falha(i):
    """imagem travando: blocos rosa e ciano"""
    w,h=112,104; g=np.random.default_rng(200+i); o=vazio(w,h); q=(6,16,20,16,11,5)[i]
    for k in range(q):
        a,b=g.integers(6,46),g.choice([2,3,4,7]); X,Y=int(g.normal(w/2,20)-a/2),int(np.clip(g.normal(h/2,24),4,h-10)); X=max(1,min(w-a-1,X)); c=R['erro'][g.choice([1,2,3],p=[.4,.42,.18])]
        o[Y:Y+b,X:X+a]=(*c,255)
        if g.random()<.4: o[Y:Y+b,X+4:X+a:3]=0
    if i in(1,2,3): m=letras('LAG',3); X,Y=(w-m.shape[1])//2+int(g.integers(-3,4)),46; cola(o,m,X-2,Y,R['erro'][1]); cola(o,m,X+2,Y,R['erro'][2]); cola(o,m,X,Y,R['erro'][3])
    return o

# ---------- fusoes ----------
def raio_ceu(i):
    """raio que cai do alto; o pe do desenho fica no chao"""
    w,h=96,168; o=vazio(w,h);
    if i>=7: return o
    f=(.45,1,1,.95,.8,.55,.3)[i]; base=(w/2,h-6)
    p=raio(w,h,(w/2-14+i%3*9,-4),base,300+i//2,13,8); k=(3.2,7,6,4.6,3.4,2.2,1.4)[i]
    if i==0: p=p[:max(3,len(p)//2)]
    pinta(o,linha(w,h,p,k+3),'raio',2 if i<5 else 1); pinta(o,linha(w,h,p,k),'raio',4); pinta(o,linha(w,h,p,max(1,k*.45)),'raio',5)
    if i:
        for q in range(3):   # galhos
            a=p[len(p)//4*(q+1)-1]; pinta(o,linha(w,h,raio(w,h,a,(a[0]+(-1)**q*(16+6*q),a[1]+26),320+i*5+q,6,4),2.2 if i<4 else 1.2),'raio',3)
        x,y=grade(w,h); d=np.hypot(x,(y-(h/2-8))*2.4); r=8+i*6; pinta(o,(d<r)&(d>r-3.4*f-1),'raio',3 if i<5 else 1)
    return o
def arco_eletrico(i):
    """descarga correndo em volta de quem esta molhado"""
    w,h=136,96; o=vazio(w,h); g=np.random.default_rng(340+i); n=(5,7,7,6,4,2)[i]
    for k in range(n):
        a=g.uniform(0,6.28); b=a+g.uniform(1,2.2); r=(30,42,48,52,54,56)[i]; A,B=[(w/2+math.cos(q)*r,h/2+math.sin(q)*r*.62) for q in(a,b)]; p=raio(w,h,A,B,360+i*9+k,9,6)
        pinta(o,linha(w,h,p,3.4 if i<4 else 2),'agua',3); pinta(o,linha(w,h,p,1.4),'agua',5)
    return o
def porta(i):
    """porta de sala de aula: aparece aberta e bate na cara do alvo"""
    w,h=112,128; c=S(w,h); v=(1,1,.82,.5,.16,0,0)[i]; T=3 if i==5 else 0
    for x in(16+T,92+T): c.f([(x,6),(x+7,6),(x+7,126),(x,126)],'aco',.3,3,False)
    c.f([(14+T,2),(101+T,2),(101+T,11),(14+T,11)],'aco',.8,3,False)
    L=23+T; A=69*(1-v)+9*v; s=12*v   # folha gira no batente da esquerda
    c.f([(L,11),(L+A,11-s*.4),(L+A,126+s*.2),(L,126)],'mad',.7,8,False)
    if v<.6:
        c.f([(L+A*.24,24),(L+A*.76,24),(L+A*.76,58),(L+A*.24,58)],'agua',1,3,False); c.l([(L+A*.3,52),(L+A*.6,28)],2.4*(1-v)+.5,'agua',5)
        for y in(72,96): c.f([(L+A*.18,y),(L+A*.82,y),(L+A*.82,y+17),(L+A*.18,y+17)],'mad',-.6,3,False)
        c.e(L+A*.88,70,2.8*(1-v),2.8,'ouro',1)
    o=np.asarray(c.out()).copy()
    if i==5:
        for k in range(8): a=k*.785+.3; pinta(o,linha(w,h,[(56+46*math.cos(a),64+46*math.sin(a)),(56+56*math.cos(a),64+58*math.sin(a))],3),'ouro',3)
    return o
def espirito_bugado(i):
    """o espirito do Daniel com a imagem deslocada em rosa e ciano"""
    p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','herois','daniel.png')
    q=np.asarray(Image.open(p).convert('RGBA').crop((55,21,71,41))); o=vazio(24,22); m=q[...,3]>0; luz=q[...,:3].mean(2)
    for y in range(20):
        d=(0,0,3,3,0,0,0,-3,-3,0,0,2,2,2,0,0,-2,-2,0,0)[y]
        for x in range(16):
            if not m[y,x]: continue
            for k,cor in((-2,1),(2,2)): o[y+1,min(23,max(0,x+4+d+k))]=(*R['erro'][cor],255)
        for x in range(16):
            if m[y,x]: o[y+1,min(23,max(0,x+4+d))]=(*R['erro'][3 if luz[y,x]>165 else 2 if luz[y,x]>80 else 0],255)
    return o

# ---------- inimigos ----------
def lama(i,r='lodo'):
    w=h=24; x,y=grade(w,h); v=1-np.hypot(x*(1+.12*math.sin(i*1.6)),y*(1-.12*math.sin(i*1.6)))/9.5+ruido(w,h,1.8,130+i)*.25; o=niveis(vazio(w,h),v,r,(0,.14,.36,.62)); return pinta(o,disco(w,h,-3,-3,1.5),r,4)
def barril(i):
    """tambor vermelho girando no ar"""
    c=S(44,44); a=i*math.pi/2+.3; u,v=(math.cos(a),math.sin(a)),(-math.sin(a),math.cos(a)); P=lambda p,q:(22+u[0]*p+v[0]*q,22+u[1]*p+v[1]*q)
    c.f([P(-15,-9),P(-8,-11),P(8,-11),P(15,-9),P(15,9),P(8,11),P(-8,11),P(-15,9)],'crm',.2,9)
    for d in(-9,0,9): c.l([P(d,-10),P(d,10)],1.8,'crm',1)
    c.f([P(-5,-6),P(5,-6),P(5,6),P(-5,6)],'au',.6,3,False); c.e(*P(0,0),2.6,3.4,'coal',0,2); return np.asarray(c.out()).copy()
def fosforo(i):
    """palito aceso, girando"""
    w=h=32; x,y=grade(w,h); a=i*math.pi/2+.5; dx,dy=math.cos(a),math.sin(a); o=vazio(w,h); pinta(o,linha(w,h,[(16-dx*11,16-dy*11),(16+dx*5,16+dy*5)],2.2),'osso',3)
    niveis(o,1-np.hypot(x-dx*7,y-dy*7)/7+ruido(w,h,1.8,700+i)*.4,'fogo',(.05,.18,.32,.48,.66)); return o
def mordida(i):
    """duas fileiras de dentes que fecham"""
    w,h=88,88; o=vazio(w,h); ab=(34,30,19,3,1,4,9)[i]; n=5
    if i==6: return o
    for s in(-1,1):
        for k in range(n):
            cx=w/2+(k-2)*15+(3.5 if s>0 else -3.5); curva=abs(k-2)**2*1.7; alt=(27 if k in(1,3) else 19)
            if i==5: alt*=.6
            b=h/2+s*(ab+alt-curva); p=[(cx-7,b),(cx+7,b),(cx+s*1.5,b-s*alt)]
            im=Image.new('1',(w,h)); ImageDraw.Draw(im).polygon(p,fill=1); m=np.asarray(im).astype(bool); pinta(o,m,'osso',2 if i<5 else 1); x,_=grade(w,h); pinta(o,m&(x+w/2<cx),'osso',4 if i<5 else 2)
    borda(o,R['coal'][0])
    if i in(3,4): x,y=grade(w,h); pinta(o,(np.abs(x)/40)**.6+(np.abs(y)/(7 if i==3 else 3))**.6<1,'corte_v',4)
    return o
def garras(i,r='corte_v',n=3):
    """rasgos paralelos"""
    w=h=96; o=vazio(w,h); a0,b0=[(0,.35),(0,.8),(0,1),(.25,1),(.55,1),(.8,1)][i]; x,y=grade(w,h); T=(x*.55+y*.84)/78+.5; Q=x*.84-y*.55
    for k in range(n):
        c=(k-(n-1)/2)*19; dt=T-k*.05; e=np.sin(np.clip((dt-a0)/max(.05,b0-a0),0,1)*math.pi)*(6.2,6.8,6.4,5,3.4,2)[i]; q=np.abs(Q-c-np.sin(dt*3)*4); m=(q<e)&(dt>a0)&(dt<b0); pinta(o,m,r,2); pinta(o,m&(q<e*.72),r,3); pinta(o,m&(q<e*.4),r,4)
    return o
def poeira(i):
    """nuvem rente ao chao; o pe do quadro e o chao"""
    w,h=136,48; t=(i+.6)/8; x,y=grade(w,h); g=np.random.default_rng(140); luz=np.full((h,w),-1.)
    for k in range(30):
        s=-1 if k%2 else 1; q=s*(8+g.uniform(4,54)*(1-(1-t)**2)); e=g.uniform(6,12)*math.sin(min(1,t*2.4)*1.57)*(1-t*.45); cy=h/2-e*.7-g.uniform(0,16)*t; f=np.hypot(x-q,y-cy)/max(1,e); luz=np.maximum(luz,np.where(f<1,.5-((x-q)*.45+(y-cy)*.8)/max(1,e)*.5,-1))
    luz=np.where(ruido(w,h,2.6,141)*.5+.5<max(0,t-.35)*1.6,-1,luz); m=luz>-1; o=vazio(w,h); pinta(o,m,'po',1)
    for k,c in enumerate((.35,.62,.86)): pinta(o,m&(luz>c),'po',k+2)
    return o
def vento(i):
    """rajada que corta para a direita"""
    w,h=136,72; x,y=grade(w,h); o=vazio(w,h); t=(i+1)/7
    for k in range(5):
        yy=(k-2)*12+np.sin(x*.05+k)*4; fr=-70+t*190-abs(k-2)*16; m=(x<fr)&(x>fr-62*(1.1-t*.5))&(np.abs(y-yy)<(1-((x-fr+30)/34)**2).clip(0)*3.2); pinta(o,m,'aco',2); pinta(o,m&(np.abs(y-yy)<1.2),'aco',4)
    return o
def brilho(i,r='ouro'):
    """estrelinhas que sobem (cura)"""
    w,h=88,104; x,y=grade(w,h); o=vazio(w,h); g=np.random.default_rng(150); n=len(R[r])-1
    for k in range(13):
        px=g.uniform(-36,36); f=(i/9*1.3-g.uniform(0,.5))
        if not 0<f<1: continue
        py=h/2-12-f*80; s=6.6*math.sin(f*math.pi); X,Y=np.abs(x-px),np.abs(y-py)
        pinta(o,(X/max(.5,s))**.6+(Y/max(.5,s))**.6<1,r,n-1); pinta(o,X+Y<s*.36,r,n)
    return o

# ---------- flechas e agiotas (Gustavo) ----------
def flecha(i):
    """flecha voando para a direita, com rastro que treme"""
    w,h=56,18; c=S(w,h); c.l([(8,9),(44,9)],1.8,'mad',4); c.f([(43,4.6),(54,9),(43,13.4),(45.4,9)],'aco',.8,3,False)
    c.f([(3,4),(11,4.6),(14,9),(11,13.4),(3,14),(6,9)],'crm',.5,3,False); o=np.asarray(c.out()).copy()
    for k in range(3): a=(2,8,15)[k]; pinta(o,linha(w,h,[(0,a),((9,4,7)[(k+i)%3],a)],1),'aco',3)
    return o
def alvo(i,r='verde'):
    """mira que fecha no alvo"""
    w=h=96; x,y=grade(w,h); d=np.hypot(x,y); a=np.arctan2(y,x)+i*.22; q=(44,37,31,27,25,26,25,26)[i]; o=vazio(w,h); n=len(R[r])-1
    pinta(o,(np.abs(d-q)<2.6)&(np.abs(np.sin(a*2))>.3),r,n-1); pinta(o,(np.abs(d-q)<1.1)&(np.abs(np.sin(a*2))>.3),r,n)
    for s in(0,1):
        X,Y=(x,y) if s else (y,x); m=(np.abs(X)<1.7)&(np.abs(Y)>q-13)&(np.abs(Y)<q+4); pinta(o,m,r,n-1 if i<4 else n)
    pinta(o,d<(2.6 if i>2 else 0),'crm',4); return o
def nota(i):
    """nota de dinheiro girando no ar"""
    w,h=26,18; c=S(w,h); k=(1,.6,.18,.6)[i]; s=(0,1.6,0,-1.6)[i]
    c.f([(13-11*k,4+s),(13+11*k,4-s),(13+11*k,14-s),(13-11*k,14+s)],'verde',.3,3,False)
    if k>.4: c.e(13,9,3.2*k,3.2,'verde',1.6,3,False)
    return np.asarray(c.out()).copy()
def agiotas(i):
    """duas sombras de terno e chapeu, uma larga e uma comprida; so os olhos aparecem"""
    w,h=144,112; c=S(w,h); q=h-1
    def um(x,l,t):
        c.f([(x-l,q),(x-l*1.05,t+34),(x-l*.72,t+26),(x+l*.72,t+26),(x+l*1.05,t+34),(x+l,q)],'noi',.1,8,False)
        c.f([(x-3,t+27),(x+3,t+27),(x+1.6,t+48),(x,t+52),(x-1.6,t+48)],'crm',-.2,2,False)
        c.e(x,t+17,l*.42+3,10,'noi',.6,5,False); c.f([(x-l*.8-4,t+11),(x+l*.8+4,t+11),(x+l*.8+2,t+14),(x-l*.8-2,t+14)],'noi',-.6,2,False); c.f([(x-l*.45-2,t+11),(x-l*.4-1,t),(x+l*.4+1,t),(x+l*.45+2,t+11)],'noi',.2,3,False); c.l([(x-l*.45-2,t+9.6),(x+l*.45+2,t+9.6)],1.8,'crm',2)
        for s in(-1,1): c.l([(x+s*4-1.6,t+17),(x+s*4+1.6,t+17+s*.4)],1.7,'ouro',4)
    um(40,25,20); um(108,15,2); o=np.asarray(c.out()).copy()
    some=(.55,.2,0,0,0,0,.25,.6)[i]
    if some: o[ruido(w,h,2.2,410)*.5+.5<some]=0
    return o
def ping(i): return estrela(i,'aco',44)

# ---------- estoque do mercado (Serginho) ----------
def lata(i,r='crm'):
    """lata de refrigerante rolando"""
    a=i*math.pi/3; w=h=28; c=S(w,h); u,v=(math.cos(a),math.sin(a)),(-math.sin(a),math.cos(a)); P=lambda p,q:(14+u[0]*p+v[0]*q,14+u[1]*p+v[1]*q)
    c.f([P(-6,-9),P(6,-9),P(6,9),P(-6,9)],r,.4,5,False); c.l([P(-6,-9),P(6,-9)],2.2,'st',4); c.l([P(-6,9),P(6,9)],2.2,'st',2)
    c.l([P(-5,3),P(0,-2),P(5,-1)],2.6,'lin',4); return np.asarray(c.out()).copy()
def lata_flor(i): return lata(i,'agua')
def etiqueta(i,parada=False):
    """etiqueta de preco: bate no alvo e balanca"""
    w,h=72,48; c=S(w,h); k=(1.35,1,1,1,1,1)[i] if not parada else 1; g=(0,-3,2,-1,1,0)[i%6] if not parada else (0,1,2,1,0,-1,-2,-1)[i]
    X=lambda x:36+(x-36)*k; Y=lambda x,y:24+(y-24)*k+g*(x-14)/50
    c.f([(X(x),Y(x,y)) for x,y in((8,24),(18,10),(64,10),(64,38),(18,38))],'ouro',.7,4,False); c.e(X(17),Y(17,24),2.6,2.6,'coal',0,2,False)
    o=np.asarray(c.out()).copy(); m=letras('-50',1); cola(o,np.kron(m,np.ones((2,1),bool)),36-6+int(g*.4),16+int(g*.6),R['crm'][1]); cola(o,letras('%'),52,20+int(g*.7),R['crm'][1]); return o
def etiqueta_solta(i): return etiqueta(i,True)
def rasga(i):
    """a etiqueta se parte em pedacos"""
    q=etiqueta(5); h,w=q.shape[:2]; H,W=88,104; o=vazio(W,H); t=(i+1)/6; g=np.random.default_rng(420)
    for a in range(0,w,12):
        for b in range(0,h,12):
            dx,dy=(a-w/2)*t*.9+g.uniform(-6,6)*t,(b-h/2)*t*.8+t*t*20+g.uniform(-6,6)*t; p=q[b:b+12,a:a+12]; X,Y=int(W/2-w/2+a+dx),int(H/2-h/2+b+dy)
            if X<0 or Y<0 or X+p.shape[1]>W or Y+p.shape[0]>H or g.random()<t-.45: continue
            m=p[...,3]>0; o[Y:Y+p.shape[0],X:X+p.shape[1]][m]=p[m]
    return o
def caixas(i):
    """pilha de caixas de papelao que sobe na frente dele; o pe do quadro e o chao"""
    w,h=120,112; c=S(w,h); n=(2,4,6,6,6,6,6,6)[i]
    for k,(x,y,l) in enumerate(((22,110,34),(62,110,38),(98,110,30),(40,82,36),(78,82,34),(58,55,34))):
        if k>=n: break
        s=3 if k>=n-2 and i<3 else 0
        c.f([(x-l/2,y-s),(x+l/2,y-s),(x+l/2,y-27-s),(x-l/2,y-27-s)],'po',.2+.3*(k%2),5,False); c.l([(x,y-s-1),(x,y-26-s)],3.4,'po',4); c.l([(x-l/2,y-20-s),(x+l/2,y-20-s)],1,'po',1)
    o=np.asarray(c.out()).copy()
    if i>5: o[ruido(w,h,2.6,430)*.5+.5<(.3,.6)[i-6]]=0
    return o

# ---------- serra e coracao (Rael) ----------
def serra(i):
    """disco de serra girando"""
    w=h=56; x,y=grade(w,h); d=np.hypot(x,y); a=np.arctan2(y,x)+i*.13; dente=(a*12/(2*math.pi))%1; o=vazio(w,h); q=19+6.5*(1-dente)
    pinta(o,d<q,'aco',0); pinta(o,d<q-1.6,'aco',2); pinta(o,(d<18)&(np.sin(a*3+d*.09)>.2),'aco',3); pinta(o,(d<18)&(np.sin(a*3+d*.09)>.86),'aco',4)
    pinta(o,np.abs(d-13)<.8,'aco',1); pinta(o,d<7,'ouro',1); pinta(o,d<5.4,'ouro',3); pinta(o,d<1.9,'coal',0); return o
def gotas(i):
    """pingos vermelhos que escorrem em volta de quem esta sangrando"""
    w,h=72,72; o=vazio(w,h); g=np.random.default_rng(510)
    for k in range(6):
        cx,f=g.uniform(-28,28),(i/8+k/6)%1; cy=-16+f*46; e=1.5+1.5*math.sin(f*math.pi); x,y=grade(w,h); X,Y=x-cx,y-cy
        m=(X**2+Y**2<(e+1)**2)|((Y<0)&(Y>-e*3)&(np.abs(X)<(e+1)*(1+Y/(e*3)))); pinta(o,m,'crm',1); pinta(o,(X+.6)**2+(Y-.2)**2<(e*.7)**2,'crm',3)
    return o
def coracao_m(w,h,cx,cy,q):
    x,y=grade(w,h); X,Y=(x-cx)/q,-(y-cy)/q; return (X**2+Y**2-1)**3-X**2*Y**3<0
def coracao(i):
    """coracao que bate"""
    w=h=40; q=(11,13,12,11)[i]; o=vazio(w,h); pinta(o,coracao_m(w,h,0,1,q+1.6),'crm',0); pinta(o,coracao_m(w,h,0,1,q),'crm',2); pinta(o,coracao_m(w,h,-1,0,q*.72),'crm',3); pinta(o,disco(w,h,-q*.46,-q*.4,2.3),'lin',4); return o
def fora(i):
    """o coracao racha no meio e cai em dois pedacos"""
    w,h=80,72; o=vazio(w,h); t=(0,0,.12,.4,.75,1)[i]; x,y=grade(w,h); corte_=np.array([((v//5)%2)*6-3 for v in range(h)])[:,None]
    q=vazio(w,h); pinta(q,coracao_m(w,h,0,-6,19),'crm',0); pinta(q,coracao_m(w,h,0,-6,17),'crm',2); pinta(q,coracao_m(w,h,-1.4,-7.4,12.5),'crm',3); pinta(q,disco(w,h,-8,-14,3),'lin',4)
    if i: q[(np.abs(x-corte_)<1.6)&(q[...,3]>0)]=(*R['coal'][0],255)
    for s in(-1,1):
        p=q.copy(); p[(x<corte_) if s>0 else (x>=corte_)]=0; dx,dy=int(s*t*15),int(t*t*22); p=np.roll(np.roll(p,dx,1),dy,0); m=p[...,3]>0; o[m]=p[m]
    if i>3: o[ruido(w,h,2,520)*.5+.5<(i-3)*.28]=0
    return o
def serragem(i): return nuvem(i,'po',112,10,530)

# ---------- tribunal (Mauricio) ----------
def autos(i):
    """pasta de processo girando, com folhas saindo"""
    w=h=44; a=i*math.pi/3; c=S(w,h); u,v=(math.cos(a),math.sin(a)),(-math.sin(a),math.cos(a)); P=lambda p,q:(22+u[0]*p+v[0]*q,22+u[1]*p+v[1]*q)
    c.f([P(-10,-15),P(13,-13),P(12,13),P(-9,15)],'lin',.3,3,False); c.f([P(-13,-14),P(9,-14),P(9,14),P(-13,14)],'crm',.2,6,False); c.f([P(-9,-8),P(5,-8),P(5,-1),P(-9,-1)],'lin',.8,3,False); c.l([P(-7,-5),P(3,-5)],1.2,'coal',1); c.l([P(-13,6),P(9,6)],2.2,'ouro',3)
    return np.asarray(c.out()).copy()
def malhete(i):
    """martelo gigante que desce, bate e some; o pe do quadro e o chao"""
    w,h=144,144; c=S(w,h); g=(-1.15,-.75,-.2,0,0,0,0,0)[i]; X0,Y0=134,112; P=lambda p,q:(X0-p*math.cos(g)+q*math.sin(g),Y0+p*math.sin(g)+q*math.cos(g))
    c.f([P(0,-5),P(66,-5),P(66,5),P(0,5)],'mad',.5,4,False); c.f([P(0,-6),P(8,-6),P(8,6),P(0,6)],'ouro',.4,3,False)
    c.f([P(58,-30),P(104,-30),P(104,30),P(58,30)],'mad',.8,10,False)
    for q in(-30,20): c.f([P(55,q),P(107,q),P(107,q+10),P(55,q+10)],'ouro',.5,4,False)
    c.l([P(64,-18),P(64,18)],2,'mad',4); o=np.asarray(c.out()).copy()
    if i>5: o[ruido(w,h,2.4,540)*.5+.5<(.35,.68)[i-6]]=0
    return o
def intimacao(i):
    """folha com lacre pairando na frente do alvo"""
    w,h=48,60; c=S(w,h); s=(0,1,2,2,1,0,-1,-1)[i]; c.f([(9,6+s),(39,6+s),(39,50+s),(9,50+s)],'lin',.6,4,False); c.f([(9,6+s),(39,6+s),(39,12+s),(9,12+s)],'crm',.1,3,False)
    for k,y in enumerate((18,23,28,33)): c.l([(13,y+s),(35-6*(k%2),y+s)],1.3,'coal',2)
    c.f([(27,42+s),(24,55+s),(29,52+s),(33,55+s),(32,42+s)],'crm',.3,3,False); c.e(29.5,42+s,6,6,'crm',1.1,5,False); c.e(29.5,42+s,2.4,2.4,'ouro',1,3,False); return np.asarray(c.out()).copy()
def algema(i):
    """corrente que pesa no alvo: elos roxos descendo"""
    w,h=88,40; o=vazio(w,h); x,y=grade(w,h)
    for k in range(9):
        cx=-36+k*9; cy=10-((cx/38)**2)*16+math.sin((i/8+k/9)*2*math.pi)*1.6; e=(5.6,3.4) if k%2 else (3.6,4.6); d=np.sqrt(((x-cx)/e[0])**2+((y-cy)/e[1])**2)
        pinta(o,d<1.25,'pena',0); pinta(o,d<1.02,'pena',3 if (k+i)%8<6 else 4); pinta(o,d<.46,'pena',0)
    return o
def grades(i):
    """as grades caem na frente do alvo; o pe do quadro e o chao"""
    w,h=112,136; c=S(w,h); s=(-96,-40,0,-3,0,0,0,0)[i]; T,B=10+s,h-2+s
    for k in range(6): x=12+k*17.6; c.f([(x-2.6,T),(x+2.6,T),(x+2.6,B),(x-2.6,B)],'aco',.1,4,False)
    for y in(T+4,T+62,B-8): c.f([(4,y-3),(108,y-3),(108,y+3),(4,y+3)],'aco',-.4,3,False)
    c.f([(46,T+50),(66,T+50),(66,T+76),(46,T+76)],'ouro',.4,4,False); c.e(56,T+61,3,3,'coal',0,2,False); o=np.asarray(c.out()).copy()
    if i>5: o[ruido(w,h,2.4,550)*.5+.5<(.35,.68)[i-6]]=0
    return o
def desacato(i): return balao(i,'DESACATO!')

# ---------- tintas (Anderson) ----------
def frasco(i,r):
    """frasco de formula girando no ar, com o liquido da cor"""
    w=h=36; a=i*math.pi/3; c=S(w,h); u,v=(math.cos(a),math.sin(a)),(-math.sin(a),math.cos(a)); P=lambda p,q:(18+u[0]*p+v[0]*q,18+u[1]*p+v[1]*q)
    c.f([P(-3,-12),P(3,-12),P(3,-4),P(10,8),P(8,12),P(-8,12),P(-10,8),P(-3,-4)],'vapor',.6,4,False); c.f([P(-5,2),P(5,2),P(8.5,8),P(7,10.5),P(-7,10.5),P(-8.5,8)],r,.5,4,False)
    c.f([P(-3.6,-15),P(3.6,-15),P(3.6,-11),P(-3.6,-11)],'mad',.4,3,False); c.l([P(-5,5),P(-6,8)],1.4,r,4); return np.asarray(c.out()).copy()
def jato_tinta(i):
    """tres gotas de tinta, uma de cada cor, voando juntas"""
    w,h=56,32; o=vazio(w,h); x,y=grade(w,h)
    for k,r in enumerate(('ciano','magenta','amarelo')):
        cx,cy=(12,0,-12)[k],math.sin((i/4+k/3)*2*math.pi)*6; X,Y=x-cx,y-cy; d=np.sqrt((np.where(X>0,X,X*.45)/6.4)**2+(Y/5.4)**2)
        pinta(o,d<1.15,r,0); pinta(o,d<1,r,2); pinta(o,d<.62,r,3); pinta(o,disco(w,h,cx+1.6,cy-1.8,1.2),r,4)
    return o
def bolhas(i,r):
    """bolhas da formula subindo em volta de quem bebeu"""
    w,h=80,96; o=vazio(w,h); g=np.random.default_rng(600)
    for k in range(13):
        f=(i/10+g.uniform(0,1))%1; cx=g.uniform(-30,30)+math.sin(f*7+k)*3; cy=42-f*86; q=g.uniform(2.2,5.2)*math.sin(min(1,f*1.6+.15)*math.pi*.5)
        if f>.93: continue
        pinta(o,disco(w,h,cx,cy,q+.9),r,1); pinta(o,disco(w,h,cx,cy,q-.3),r,3); pinta(o,disco(w,h,cx-q*.35,cy-q*.35,q*.3),r,4)
    return o
def tontura(i):
    """estrelinhas das tres tintas rodando sobre a cabeca de quem bebeu demais"""
    w,h=88,36; o=vazio(w,h); x,y=grade(w,h)
    for k in sorted(range(6),key=lambda k:math.sin((i/8+k/6)*2*math.pi)):
        a=(i/8+k/6)*2*math.pi; cx,cy=math.cos(a)*34,math.sin(a)*10; s=np.abs(x-cx)**.7+np.abs(y-cy)**.7; r=('ciano','magenta','amarelo')[k%3]; pinta(o,s<4.4,r,1); pinta(o,s<3.4,r,3)
    return o
def gotas_veneno(i):
    """o mesmo pingar do sangramento, em verde"""
    o=gotas(i); m=o[...,3]>0; claro=(o[...,:3]==R['crm'][3]).all(-1); o[m]=(*R['lodo'][1],255); o[m&claro]=(*R['lodo'][4],255); return o

# ---------- baralho (Pedro) ----------
def carta(i,r,simbolo):
    """carta voando deitada, girando no proprio eixo"""
    w=h=44; a=i*math.pi/4; k=(1,.8,.45,.8)[i%4]; c=S(w,h); u,v=(math.cos(a),math.sin(a)),(-math.sin(a)*k,math.cos(a)*k); P=lambda p,q:(22+u[0]*p+v[0]*q,22+u[1]*p+v[1]*q)
    ret=lambda b,l:[P(-b,-l),P(b,-l),P(b,l),P(-b,l)]
    c.f(ret(11,15.5),'lin',.3,3,False); c.f(ret(9,13.5),r,.4,5,False)
    if simbolo=='losango': c.f([P(0,-8),P(5.5,0),P(0,8),P(-5.5,0)],'lin',.8,3,False)
    elif simbolo=='sol': c.f([P(math.cos(q*math.pi/6)*(7 if q%2 else 3.6),math.sin(q*math.pi/6)*(7 if q%2 else 3.6)) for q in range(12)],'lin',.8,3,False)
    else: c.f([P(0,-8),P(5,2),P(3.4,6.4),P(0,7.8),P(-3.4,6.4),P(-5,2)],'lin',.8,3,False)
    return np.asarray(c.out()).copy()
def leque(i):
    """as tres cartas se abrem em leque sobre a cabeca"""
    w,h=112,72; t=(0,.35,.75,1,1,1)[i]; c=S(w,h)
    for k,r in((-1,'crm'),(1,'agua'),(0,'ouro')):
        a=k*.52*t; X,Y=56,66; u,v=(math.cos(a),math.sin(a)),(-math.sin(a),math.cos(a)); P=lambda p,q:(X+u[0]*p+v[0]*q,Y+u[1]*p+v[1]*q)
        c.f([P(-12,-54),P(12,-54),P(12,-18),P(-12,-18)],'lin',.3,3,False); c.f([P(-9.6,-51.6),P(9.6,-51.6),P(9.6,-20.4),P(-9.6,-20.4)],r,.4,5,False); c.f([P(0,-44),P(5,-36),P(0,-28),P(-5,-36)],'lin',.8,3,False)
    o=np.asarray(c.out()).copy()
    if i==5: o[ruido(w,h,2.2,620)*.5+.5<.45]=0
    return o

# ---------- licoes do deserto ----------
def livro(i):
    """livro aberto de frente, virando uma pagina; e o escudo do Dodo"""
    w,h=88,64; c=S(w,h); X=w/2
    for s in(-1,1): c.f([(X,20),(X+s*36,12),(X+s*36,50),(X,58)],'agua',-.4,4,False); c.f([(X,16),(X+s*32,9),(X+s*32,45),(X,53)],'lin',.7,5,False)
    for s in(-1,1):
        for k in range(5): c.l([(X+s*5,23.5+k*5.6),(X+s*(27-6*(k==4)),18.6+k*5.6)],1.5,'aco',0)
    a=(1,.72,.3,-.3,-.72,-1)[i]; c.f([(X,15),(X+30*a,6-5*(1-abs(a))),(X+30*a,42-5*(1-abs(a))),(X,52)],'lin',1.1,4,False)
    return np.asarray(c.out()).copy()
def halter(i):
    """barra de supino com as anilhas nas cores das cartas; sobe e enverga"""
    w,h=120,60; c=S(w,h); y=(36,32,26,23,25,25)[i]; v=(3,3,2,0,1,1)[i]; X=w/2
    c.l([(10,y+v),(X-22,y),(X,y-v*.4),(X+22,y),(110,y+v)],3,'st',4)
    for s in(-1,1):
        for k,(r,q) in enumerate((('crm',20),('ouro',16),('agua',12))): x=X+s*(30+k*7); c.f([(x-3,y-q+v*.6),(x+3,y-q+v*.6),(x+3,y+q+v*.6),(x-3,y+q+v*.6)],r,.6,3,False)
    return np.asarray(c.out()).copy()

# ---------- torre dos espiritos ----------
def bituca(i):
    """cigarro aceso, girando no ar"""
    w=h=32; x,y=grade(w,h); a=i*math.pi/2+.5; dx,dy=math.cos(a),math.sin(a); o=vazio(w,h)
    pinta(o,linha(w,h,[(16-dx*11,16-dy*11),(16+dx*7,16+dy*7)],4.6),'coal',0); pinta(o,linha(w,h,[(16-dx*4,16-dy*4),(16+dx*6,16+dy*6)],2.8),'lin',4); pinta(o,linha(w,h,[(16-dx*10,16-dy*10),(16-dx*5,16-dy*5)],2.8),'ouro',2)
    niveis(o,1-np.hypot(x-dx*9,y-dy*9)/5+ruido(w,h,1.6,720+i)*.3,'fogo',(.05,.18,.32,.48,.66)); return o
def bituca_acesa(i):
    """a mesma, no chao: a brasa pulsa e a fumaca sobe; o pe do quadro e o chao"""
    w,h=48,64; x,y=grade(w,h); o=vazio(w,h); X,Y=x+w/2,y+h/2
    for k in range(3):
        u=((i/8)+k/3)%1; cx=34+math.sin(u*6+k)*4; cy=54-u*46; r=2.2+u*4.5
        if u<.9: pinta(o,np.hypot(X-cx,Y-cy)+ruido(w,h,1.8,730+k)*1.6<r*(1.1-u*.5),'vapor',2 if u<.5 else 1)
    pinta(o,linha(w,h,[(8,60),(35,56)],6.4),'coal',0); pinta(o,linha(w,h,[(17,58.6),(32,56.4)],4),'lin',4); pinta(o,linha(w,h,[(9,59.8),(16,58.8)],4),'ouro',2)
    q=(5,6,7.5,9,7.5,6,5,4.5)[i]; niveis(o,1-np.hypot(X-36,Y-56)/q,'fogo',(.05,.18,.32,.48,.66)); return o
def sino(i):
    """sino de recreio balancando"""
    w,h=88,88; c=S(w,h); a=(0,.38,.1,-.34,-.1,.24,0,-.12)[i]; u=(math.cos(a),math.sin(a)); P=lambda p,q:(44+u[0]*p-u[1]*q,12+u[1]*p+u[0]*q)
    c.e(*P(0,4),5,5,'ouro',.6,4); c.e(*P(-math.sin(a)*22,58),6,6,'st',.4,4)
    c.f([P(-9,8),P(9,8),P(17,20),P(20,40),P(27,52),P(-27,52),P(-20,40),P(-17,20)],'ouro',.5,10); c.l([P(-24,48),P(24,48)],2.4,'ouro',1); c.l([P(-15,38),P(-12,20),P(-6,13)],2.6,'ouro',4)
    return np.asarray(c.out()).copy()
def etiqueta_gelada(i):
    """etiqueta presa numa pedra de gelo: o preco nao se mexe mais"""
    w,h=54,40; o=vazio(w,h); x,y=grade(w,h); X,Y=x+w/2,y+h/2
    d=np.maximum(np.abs(x)/25,np.abs(y+1)/16)+np.abs(ruido(w,h,2.2,740))*.07; pinta(o,d<1,'agua',0); g=d<.93; pinta(o,g,'agua',2); pinta(o,g&(Y<7+X*.06),'agua',4); pinta(o,g&(X>47),'agua',1)
    t=(X>7)&(X<45)&(Y>9)&(Y<30)&(np.abs(Y-19.5)<(X-6)*1.1); pinta(o,nd.binary_dilation(t),'agua',1); pinta(o,t,'ouro',4); pinta(o,(np.abs(X-14)<1.6)&(np.abs(Y-19.5)<1.6),'coal',1)
    cola(o,np.kron(letras('-50',1),np.ones((2,1),bool)),17,13,R['crm'][1])
    b=(X+Y*.7-(i*13-12))%104; pinta(o,g&(b<4),'agua',4); pinta(o,g&(b>7)&(b<8.6),'agua',4)
    for k in(8,21,32,44): pinta(o,(np.abs(X-k)<2.6-(Y-33)*.5)&(Y>=33)&(Y<38),'agua',3)
    return o

R['ciano']=hexs('0a3a56 0f7fa8 22b8e0 7fe4f8 f0feff')
R['magenta']=hexs('560a3a a8156e e0349c ff8acb fff0fa')
R['amarelo']=hexs('5e4408 b88a10 f2c81e ffe97a fffde0')
R['preta']=hexs('07070d 14141f 26263a 4a4a68 8a8ab0 e8e8ff ffffff')
R['pena']=hexs('1c0f3a 3d2377 6a3fc0 a57af0 e2d0ff')
R['noi']=hexs('07070f 0e0f1e 181a30 262a48 3a4068')
R['verde']=hexs('17513f 2a8250 55b565 9be07f f0ffd8')
R['tilt']=hexs('3d0d2c 8f1f4a e2406a ff9db0 fff0f0')
EFEITOS={
 'gota':(gota,4),'espirro':(espirro,8),'pingos':(pingos,8),'poca':(poca,10),'gotao':(gotao,2),
 'faisca':(faisca,4),'explosao':(explosao,10),'vapor':(vapor,11),'bomba':(bomba,8),'orbe':(orbe,4),
 'circulo_binga':(lambda i:circulo(i,'ouro',5,1),8),'circulo_daniel':(lambda i:circulo(i,'alma',7,2),8),'circulo_dodo':(lambda i:circulo(i,'aco',8,3),8),
 'corte':(corte,6),'estrela':(estrela,5),'carimbo':(carimbo,1),'reprovado':(reprovado,7),'papel':(papel,4),
 'onda':(onda,9),'silencio':(silencio,6),'pontinhos':(pontinhos,4),'escudo':(escudo,9),
 'orbe_fogo':(lambda i:orbe(i,'fogo'),4),'brilho_agua':(lambda i:brilho(i,'agua'),10),
 'coluna':(coluna,9),'aura':(aura,10),'aura_tilt':(lambda i:aura(i,'tilt'),10),'orbe_alma':(lambda i:orbe(i,'alma'),4),'explosao_alma':(lambda i:explosao(i,'alma',80,75),10),
 'carregando':(carregando,8),'falha':(falha,6),
 'raio':(raio_ceu,8),'arco_eletrico':(arco_eletrico,6),'porta':(porta,7),'expulso':(lambda i:reprovado(i,'EXPULSO'),7),'espirito_bugado':(espirito_bugado,1),
 'flecha':(flecha,3),'alvo':(alvo,8),'nota':(nota,4),'agiotas':(agiotas,8),'ping':(ping,5),'circulo_gustavo':(lambda i:circulo(i,'verde',6,4),8),
 'lata':(lata,6),'lata_azul':(lata_flor,6),'etiqueta':(etiqueta,6),'etiqueta_solta':(etiqueta_solta,8),'rasga':(rasga,6),'caixas':(caixas,8),'circulo_serginho':(lambda i:circulo(i,'fogo',4,5),8),
 'corte_curto':(lambda i:corte(i,'fogo',96,88,.7,7),6),'corte_volta':(lambda i:corte(i,'aco',96,88,-.7,8),6),
 'serra':(serra,4),'gotas':(gotas,8),'coracao':(coracao,4),'fora':(fora,6),'serragem':(serragem,11),'circulo_rael':(lambda i:circulo(i,'ouro',9,6),8),'corte_serra':(lambda i:corte(i,'corte_v',128,120,.25,9),6),'corte_serra_volta':(lambda i:corte(i,'ouro',128,120,-.45,10),6),
 'autos':(autos,6),'malhete':(malhete,8),'intimacao':(intimacao,8),'algema':(algema,8),'grades':(grades,8),'desacato':(desacato,6),'culpado':(lambda i:reprovado(i,'CULPADO'),7),'julgado':(lambda i:reprovado(i,'JULGADO'),7),'indeferido':(lambda i:reprovado(i,'INDEFERIDO'),7),'vencido':(lambda i:reprovado(i,'VENCIDO'),7),'circulo_mauricio':(lambda i:circulo(i,'pena',5,8),8),
 'jato_tinta':(jato_tinta,4),'frasco_vermelho':(lambda i:frasco(i,'crm'),6),'frasco_azul':(lambda i:frasco(i,'agua'),6),'frasco_verde':(lambda i:frasco(i,'lodo'),6),'frasco_preto':(lambda i:frasco(i,'preta'),6),
 'bolhas_vermelhas':(lambda i:bolhas(i,'crm'),10),'bolhas_azuis':(lambda i:bolhas(i,'agua'),10),'bolhas_verdes':(lambda i:bolhas(i,'verde'),10),'tontura':(tontura,8),'gotas_veneno':(gotas_veneno,8),
 'explosao_preta':(lambda i:explosao(i,'preta',128,630),10),'explosao_azul':(lambda i:explosao(i,'agua',88,640),10),'nuvem_verde':(lambda i:nuvem(i,'lodo',112,10,650),10),'circulo_anderson':(lambda i:circulo(i,'ciano',6,11),8),
 'carta_vermelha':(lambda i:carta(i,'crm','losango'),8),'carta_amarela':(lambda i:carta(i,'ouro','sol'),8),'carta_azul':(lambda i:carta(i,'agua','gota'),8),'leque':(leque,6),'circulo_pedro':(lambda i:circulo(i,'agua',3,12),8),
 'lama':(lama,4),'espirro_lama':(lambda i:espirro(i,'lodo',96,56,6,.8),8),'mordida':(mordida,7),'garras':(garras,6),'poeira':(poeira,8),'vento':(vento,7),
 'presas':(lambda i:corte(i,'osso',120,112,-.9,3),6),'brilho':(lambda i:brilho(i,'verde'),10),'fumaca':(lambda i:nuvem(i,'vapor',80,8,85),8),
 'livro':(livro,6),'halter':(halter,6),'fiado':(lambda i:reprovado(i,'FIADO'),7),'liberado':(lambda i:reprovado(i,'LIBERADO'),7),
 'corte_quente':(lambda i:corte(i,'fogo',136,124,.25,14),6),
 'espirro_oleo':(lambda i:espirro(i,'preta',128,88,15,1.15),8),'bolha_oleo':(lambda i:lama(i,'preta'),4),'bolhas_oleo':(lambda i:bolhas(i,'preta'),10),'fumaca_preta':(lambda i:nuvem(i,'preta',80,8,86),8),'barril':(barril,4),'fosforo':(fosforo,4),
 'bituca':(bituca,4),'bituca_acesa':(bituca_acesa,8),'sino':(sino,8),'etiqueta_gelada':(etiqueta_gelada,8),'fiador':(lambda i:reprovado(i,'FIADOR'),7),'juros':(lambda i:reprovado(i,'JUROS'),7),
}
def quadro(pedido): nome,i=pedido; return EFEITOS[nome][0](i)
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','efeitos')
    os.makedirs(saida,exist_ok=True)
    with Pool(min(6,os.cpu_count() or 1)) as p:
        prontos=iter(p.map(quadro,[(nome,i) for nome,(_,n) in EFEITOS.items() for i in range(n)],chunksize=4))
    for nome,(_,n) in EFEITOS.items(): folha([next(prontos) for _ in range(n)]).save(f'{saida}/{nome}.png')
