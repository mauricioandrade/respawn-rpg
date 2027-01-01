"""Deserto de Oleo Negro (regiao 3): areia das salas, poca de oleo, chapa enferrujada, placas e plantas.
Uso: python3 tools/deserto.py [pasta de saida, padrao assets/]"""
import sys
from escola import *
hx=lambda t:np.array(hexs(t))
AREIA=hx('6a4630 8a5e3c a87a4c c2955e d8b07a')
OLEO=hx('08070e 12101c 1e1a2c 34304a 5a5678')
CHAOS={
 '3a':dict(seed=61,trilha=lambda x:1.6+.5*np.sin(x*.2),oleo=[(9.5,-3.4,2.6,1.1)]),
 '3b':dict(seed=62,trilha=lambda x:1.4+1.1*np.sin(x*.28),oleo=[(2.4,1.8,3.6,1.7),(-7,-4.6,2.2,1.1),(9.6,5.6,2.4,1.0)]),
 '3c':dict(seed=63,trilha=lambda x:1.6+.3*np.sin(x*.3),oleo=[(-3,-2.6,3.4,1.0),(9.4,1.2,3.2,1.6),(-12,4,2,.8)]),
 '3d':dict(seed=64,trilha=lambda x:1.6+.2*np.sin(x*.3),oleo=[(10,5.4,2,.8)],laje=[(0,-1,9.6,4.6)]),
 '3e':dict(seed=65,trilha=lambda x:2.4+.3*np.sin(x*.5),oleo=[],laje=[]),
 '3f':dict(seed=66,trilha=lambda x:1.6+.0*x,oleo=[(-4.6,2,3.4,1.5),(8.4,1.4,3.6,1.6),(1.8,-4.8,2.2,.9)],laje=[(1,-.6,14,5.6)]),
 '3i':dict(seed=69,trilha=lambda x:2.0+.4*np.sin(x*.3),oleo=[(3.2,-3.6,3.6,1.6),(-6,4.6,2.4,1.0),(9.4,3.8,2.2,1.0)]),
 '3j':dict(seed=70,trilha=lambda x:1.8+.9*np.sin(x*.34),oleo=[]),
 '3g':dict(seed=67,trilha=lambda x:np.where(x<-6,1.6,99),oleo=[(3.4,1,7,4)],laje=[(1.6,.6,10.6,6)])}
def ruido(rng,s,h=CH,w=CW):
    n=nd.gaussian_filter(rng.random((h,w)),s); return (n-n.mean())/n.std()
def areia(seed,trilha,oleo=(),laje=()):
    """mesma escala de regiao1.chao: 16 px por unidade, x de -28 a 28 e z de -12 a 16"""
    rng=np.random.default_rng(seed); yy,xx=np.mgrid[:CH,:CW]; X=xx/16-28; Z=yy/16-12; g=ruido(rng,30); n=ruido(rng,5); f=ruido(rng,1.2)
    # ondas que o vento faz: linhas quase paralelas, tortas pelo ruido grande
    onda=np.sin((yy*.36+xx*.07+g*8+n*.9)); v=2.1+g*.42+np.where(onda>.8,.55,0)-np.where(onda<-.86,.6,0)+f*.12
    t=np.abs(Z-trilha(X))<1.7+n*.25; v=np.where(t,2.35+f*.35+n*.12,v)
    b=AREIA[np.clip(np.round(v),0,4).astype(int)].astype(float)
    grao=rng.random((CH,CW)); b[grao>.994]=AREIA[0]; b[grao<.004]=AREIA[4]
    if laje:
        P=np.zeros((CH,CW),bool)
        for x,z,a,c in laje: P|=(((X-x)/a)**4+((Z-z)/c)**4<1+n*.14)&~(g*.6+n*.5>1.15)
        cx,cy=xx//40,yy//24; k=np.random.default_rng(seed+1).random((60,60))[cy%60,cx%60]
        L=hx('3a3238 544a50 6e636a 877b80'); q=np.clip(1.2+k*1.3+f*.25,0,3).round().astype(int); junta=((xx+(cy%2)*20)%40<1)|(yy%24<1); q=np.where(junta,0,q)
        b[P]=L[q][P]; e=P&~nd.binary_erosion(P,iterations=2,border_value=1); b[e]*=.6
    for x,z,a,c in oleo:
        m=((X-x)/a)**2+((Z-z)/c)**2+n*.12; b=np.where((m<1.28)[...,None],b*.72,b); d=m<1; b[d]=OLEO[1]
        b[d&(m>.86)]=OLEO[0]; br=d&(np.abs(np.sin(X*1.1+Z*3.2+n*.5))>.985)&(m<.7); b[br]=OLEO[3]
    return Image.fromarray(np.clip(b,0,255).astype(np.uint8))
def poca():
    """a poca que cobre o chao da luta, 288x112 = 18x7 unidades; borda recortada e brilho de arco-iris apagado"""
    h,w=112,288; rng=np.random.default_rng(70); yy,xx=np.mgrid[:h,:w]; n=ruido(rng,6,h,w); g=ruido(rng,16,h,w)
    m=(np.abs(xx-w/2)/(w/2-4))**2.6+(np.abs(yy-h/2)/(h/2-3))**2.6+n*.09
    v=np.where(m<1,1,0); o=np.zeros((h,w,4),np.uint8); o[v>0,:3]=OLEO[1]; o[v>0,3]=255
    o[(m<1)&(m>.88),:3]=OLEO[0]; s=np.sin(xx*.05+yy*.23+g*1.7)
    dentro=m<.8
    for a,b,c in((.93,.97,(42,34,74)),(.97,.99,(38,66,86)),(.99,1.1,(92,84,120))): o[dentro&(s>a)&(s<=b),:3]=c
    for x,y,a,b in((26,16,9,4),(258,96,10,4),(150,8,7,3)): o[(((xx-x)/a)**2+((yy-y)/b)**2<1)&(o[...,3]==0)]=(*OLEO[1],255)
    return Image.fromarray(o)
def chapa():
    """chapa de metal pintada e enferrujada, 32x32, repete"""
    rng=np.random.default_rng(71); t=nd.gaussian_filter(rng.random((32,32)),2.2,mode='wrap'); t=(t-t.mean())/t.std(); C=hx('3c4650 4e5a64 62707a'); F=hx('5a2c1a 7e4022 a45c2e')
    b=C[np.clip(1+np.round(t*.5),0,2).astype(int)]; r=t>.75; b[r]=F[np.clip(np.round((t[r]-.75)*2),0,2).astype(int)]; b[31]=C[0]*.7; b[:,31]=C[0]*.7
    for y in(3,27): b[y,3::8]=C[2]; b[(y+1),3::8]=C[0]
    return Image.fromarray(b.astype(np.uint8))
def cacto(i):
    """cacto de 40x64: 0 inteiro, 1 pingando oleo"""
    c=S(40,64); r='mus'; c.limb((20,64),(20,12),7,6,r,.4)
    for s,y,h in((-1,40,22),(1,32,14)): c.limb((20,y),(20+s*13,y-2),4,4,r,.2); c.limb((20+s*13,y),(20+s*13,h),4,3.6,r,.4)
    for y in range(14,62,6): c.px(18+(y//6)%3*2,y,'bone',3)
    if i:
        for x,y,q in((14,10,16),(22,8,24),(31,14,12)): c.l([(x,y),(x,y+q)],3,'coal',1); c.px(x,y+3,'coal',3)
    return c.out()
def ossada():
    """costelas de um bicho grande meio enterradas, 80x40"""
    c=S(80,40); c.l([(4,38),(22,27),(48,24),(76,32)],4,'bone',2)
    for k in range(6): x=12+k*10; c.l([(x,34-k%3),(x-3,18-6*math.sin(k*.6)),(x+5,8-5*math.sin(k*.6)),(x+10,14)],2.6,'bone',3 if k%2 else 2)
    return c.out()
def aviso():
    """placa de aviso com chama riscada, 40x40"""
    a=fundo(40,40,'au',3); d=moldura(a,'coal',1); d.polygon([(20,8),(27,20),(25,29),(15,29),(13,20)],fill=esc('refA',2)); d.polygon([(20,17),(23,24),(20,28),(17,24)],fill=esc('au',4)); d.line([(7,32),(33,7)],fill=esc('coal',0),width=3); return a
def manometro():
    """manometro com o ponteiro no vermelho, 24x24"""
    c=S(24,24); c.e(12,12,11,11,'st',.6); c.e(12,12,8.4,8.4,'pap',1.2,3); c.l([(17,7),(19,12)],2,'crm',3); c.l([(12,12),(17,8)],1.6,'coal',0); return c.out()
def planta():
    """planta dos oleodutos na parede, 72x56"""
    a=fundo(72,56,'azu' if 'azu' in R else 'esc2',1); d=moldura(a,'wood',1); k=esc('giz',2)
    d.line([(6,28),(66,28)],fill=k)
    for x,t in((16,'V'),(36,'P'),(56,'T')): d.line([(x,28),(x,14)],fill=k); d.rectangle([x-5,5,x+5,15],outline=k); txt(d,x-3,6,t,k)
    d.ellipse([28,36,44,50],outline=esc('crm',3)); txt(d,33,39,'!',esc('crm',3)); d.line([(36,28),(36,36)],fill=k); return a
def grade_piso():
    """piso de metal da Casa das Valvulas: placas com antiderrapante e um rastro de oleo"""
    rng=np.random.default_rng(68); yy,xx=np.mgrid[:CH,:CW]; X=xx/16-28; Z=yy/16-12; n=ruido(rng,5); g=ruido(rng,26); C=hx('2e363e 3c4650 4a5660 5c6a74'); F=hx('4a261a 6a3822')
    v=1+(g>.9)*1-(g<-1.1)*1; k=((xx//4+yy//4)%2==0)&(xx%4==1)&(yy%4<3); v=np.where(k,v+1,v); v=np.where((xx%48<1)|(yy%48<1),0,np.where((xx%48<2)|(yy%48<2),v+1,v)); b=C[np.clip(v,0,3)].astype(float)
    r=(n+g*.5>1.5); b[r]=F[(n[r]>1.6).astype(int)]
    for x,z,a,c in((-7,4.4,2.4,.9),(6.6,-1.4,2.8,1.1)):
        m=((X-x)/a)**2+((Z-z)/c)**2+n*.12; b=np.where((m<1.28)[...,None],b*.72,b); b[m<1]=OLEO[1]; b[(m<1)&(m>.86)]=OLEO[0]; b[(m<.7)&(np.abs(np.sin(X*1.1+Z*3.2+n*.5))>.985)]=OLEO[3]
    return Image.fromarray(np.clip(b,0,255).astype(np.uint8))
def porta_ferro(i):
    """porta de correr da Casa das Valvulas, 56x68: 0 emperrada, 1 aberta para o escuro"""
    c=S(56,68); c.f([(0,0),(56,0),(56,68),(0,68)],'st',-1.2,3,False)
    if i: c.flat(c.poly([(4,4),(52,4),(52,68),(4,68)],False),'coal',0); c.f([(44,4),(52,4),(52,68),(44,68)],'mol2',-1.1,2,False); return c.out()
    c.f([(4,4),(52,4),(52,68),(4,68)],'mol2',-.9,3,False)
    for y in(16,34,52): c.f([(5,y-2),(51,y-2),(51,y+2),(5,y+2)],'st',.3,2,False)
    for x in(8,48):
        for y in(16,34,52): c.px(x,y,'st',4)
    c.e(28,34,9,9,'crm',.5); c.e(28,34,5.6,5.6,'coal',0,2,False)
    for a in range(4): c.l([(28,34),(28+8*math.cos(a*math.pi/2+.4),34+8*math.sin(a*math.pi/2+.4))],2,'crm',3)
    return c.out()
def cerca(i):
    """cerca de tabuas do Poco em Chamas, 72x60: 0 fechada, 1 com um rombo no meio"""
    c=S(72,60)
    for k in range(6):
        x=1+k*12; y=(9,4,1,8,3,6)[k]
        if i and k in(2,3): c.f([(x,46+k*2),(x+4,42),(x+7,48),(x+11,44),(x+11,60),(x,60)],'wood',-.4,3,False); continue
        c.f([(x,y+4),(x+5,y),(x+11,y+3),(x+11,60),(x,60)],'wood',.5+.25*(k%2),3,False); c.px(x+5,20,'coal',0); c.px(x+5,44,'coal',0)
    for y in(18,42):
        for a,b in(((0,24),(49,72)) if i else((0,72),)): c.f([(a,y),(b,y),(b,y+5),(a,y+5)],'wood',-.2,3,False)
    return c.out()
def cortina(i):
    """cortina de areia da Tempestade, 80x72: 0 fechada, 1 com a passagem aberta no meio"""
    h,w=72,80; o=np.zeros((h,w,4),np.uint8); yy,xx=np.mgrid[:h,:w]; rng=np.random.default_rng(72); n=ruido(rng,5,h,w); f=ruido(rng,1.4,h,w)
    risco=np.sin(yy*.62+xx*.16+n*1.6)+f*.35; v=np.clip(np.round(2+risco*1.1),0,4).astype(int); d=np.minimum(np.minimum(xx,w-1-xx)/9.,(yy+2)/9.)+n*.25; m=(d>.55)&(risco>-1.15)
    if i: m&=(np.abs(xx-w/2)>19+n*2.5+(yy<14)*-30)
    o[m,:3]=AREIA[v[m]]; o[m,3]=255; return Image.fromarray(o)
def painel():
    """painel de controle com alavancas, manometros e um manual aberto em cima, 88x60"""
    c=S(88,60); c.f([(2,20),(86,20),(86,60),(2,60)],'mol2',-1,4,False); c.f([(0,16),(88,16),(84,24),(4,24)],'st',.7,3,False)
    for x in(16,72): c.e(x,38,9.5,9.5,'st',.6); c.e(x,38,7.4,7.4,'pap',1.1,3); c.l([(x,38),(x+4,33)],1.6,'crm',2); c.px(x,38,'coal',0)
    for k,x in enumerate((34,44,54)): c.f([(x-2,32),(x+2,32),(x+2,50),(x-2,50)],'coal',0,2,False); y=(34,46,38)[k]; c.l([(x,42),(x,y)],2,'st',4); c.e(x,y,3.2,3.2,('crm','au','lou')[k],.8)
    for s in(-1,1): c.f([(44,10),(44+s*17,5),(44+s*17,15),(44,20)],'pap',.8,4,False); c.l([(44+s*4,11.5),(44+s*14,8.6)],1.2,'lou',3); c.l([(44+s*4,14.5),(44+s*14,11.6)],1.2,'lou',3)
    return c.out()
def volante():
    """volante de valvula, 36x36"""
    c=S(36,36); c.e(18,18,16,16,'crm',.5); c.flat(c.ell(18,18,11,11),'coal',0)
    for a in range(4): c.l([(18,18),(18+13*math.cos(a*math.pi/2+.4),18+13*math.sin(a*math.pi/2+.4))],3.4,'crm',3)
    c.e(18,18,4.4,4.4,'st',.8); q=np.asarray(c.out()).copy(); yy,xx=np.mgrid[:36,:36]; r=np.hypot(xx-17.5,yy-17.5); fundo_=(q[...,:3].sum(-1)<75)&(r<10.6); q[fundo_]=0; return Image.fromarray(q)
def bigorna():
    """bigorna com ferramentas em brasa, 72x48; e onde se aprende no Poco"""
    c=S(72,48); c.f([(10,40),(62,40),(66,48),(6,48)],'wood',.4,3); c.f([(24,24),(48,24),(52,41),(20,41)],'st',-.4,4); c.f([(6,12),(20,10),(62,10),(62,24),(28,26),(16,20)],'st',.3,4)
    c.l([(24,9),(56,5)],3.4,'coral',3); c.l([(40,7),(56,5)],2.4,'au',4); c.l([(58,12),(66,2)],2.4,'wood',3); return c.out()
def carroca():
    """carroca meio enterrada na areia, com a lona rasgada, 104x72"""
    c=S(104,72); c.f([(14,40),(92,30),(94,54),(18,66)],'wood',.3,4,False)
    for k in range(4): c.l([(16+k*.8,45+k*5.4),(93,34.5+k*5.6)],1,'wood',1)
    for x,q in((22,14),(48,8),(74,4)): c.l([(x,40-(x-14)*.12),(x+3,q+6),(x+12,q)],2.2,'st',2)
    c.f([(20,38),(24,16),(36,8),(52,9),(50,22),(60,14),(78,4),(88,8),(90,31)],'pap',.1,6,False); c.l([(50,22),(46,35)],1.4,'pap',1)
    c.e(34,62,13,13,'wood',.6); c.flat(c.ell(34,62,8.6,8.6),'wood',0)
    for a in range(3): c.l([(34+10*math.cos(a*math.pi/3),62+10*math.sin(a*math.pi/3)),(34-10*math.cos(a*math.pi/3),62-10*math.sin(a*math.pi/3))],2.2,'wood',3)
    c.e(34,62,2.8,2.8,'st',.8); q=np.asarray(c.out()).copy(); yy,xx=np.mgrid[:72,:104]; q[yy>66+2*np.sin(xx*.15)]=0; return Image.fromarray(q)
def bau_viajante():
    """mala de viajante aberta com livros, fita e uma lanterna, 56x44"""
    c=S(56,44); c.f([(4,2),(52,2),(50,20),(6,20)],'wood',-.4,3,False); c.f([(7,5),(49,5),(48,19),(8,19)],'lou',.1,3,False); c.f([(2,20),(54,20),(52,44),(4,44)],'wood',.6,4,False)
    for x in(12,44): c.f([(x-2,20),(x+2,20),(x+2,44),(x-2,44)],'au',.2,2,False)
    c.f([(12,14),(26,12),(27,20),(12,20)],'crm',.6,3,False); c.f([(28,10),(38,10),(38,20),(28,20)],'pap',.8,3,False); c.e(43,15,3.6,4.6,'au',1.2); c.f([(25,26),(31,26),(31,32),(25,32)],'au',.8,2,False); return c.out()
R.update(arn=hexs('5a3a28 7c5236 a07246 bd905a d4aa72 e6c894'),rch=hexs('3a1c18 5e2e22 8a4630 b0623e cc8450 e2a872'),pal=hexs('4a3018 765024 a47c38 cca656 e6cc84'),fer=hexs('241c20 46302c 744430 a05e38 c8824c'))
def monte(c,x,y,w,h=5):
    """areia juntada no pe de quem esta enterrado"""
    c.f([(x-w,y+6),(x-w*.6,y-h*.35),(x-w*.1,y-h*.8),(x+w*.4,y-h*.5),(x+w,y+6)],'arn',.5,5)
def rocha(c,p,cor='rch'):
    """bloco de arenito com camadas: p vai do pe esquerdo ao direito, por cima"""
    m=c.f(p,cor,.1,7,False); ys=[y for _,y in p]; a,b=min(ys),max(ys)
    for k,y in enumerate(np.arange(a+6,b,7)):
        for x in range(96):
            if 0<=int(y+1.4*np.sin(x*.21+k*2))<c.h and m[int(y+1.4*np.sin(x*.21+k*2)),x] and (x*7+k*5)%11>2: c.px(x,int(y+1.4*np.sin(x*.21+k*2)),cor,1+(k%2))
GRANDES=8
def grande(i):
    """pecas soltas do deserto, 96x64, com o pe na borda de baixo"""
    c=S(96,64)
    if i==0:
        rocha(c,[(10,64),(14,38),(22,20),(34,10),(46,14),(52,30),(60,34),(64,64)]); rocha(c,[(50,64),(54,46),(64,36),(78,40),(86,64)]); monte(c,30,62,30); monte(c,74,63,20,4)
    elif i==1:
        rocha(c,[(6,64),(10,48),(24,40),(40,44),(46,64)]); rocha(c,[(38,64),(44,52),(60,46),(78,50),(88,64)]); rocha(c,[(28,64),(32,56),(42,54),(50,64)]); monte(c,48,63,42,4)
    elif i==2:
        c.limb((48,64),(44,40),5,4,'bo',.1); c.limb((44,40),(50,22),4,3,'bo',.2)
        for a,b,d,w in(((44,42),(26,28),(16,30),2.6),((26,28),(22,14),(14,8),1.8),((50,24),(64,14),(76,16),2.4),((64,14),(68,4),(74,2),1.6),((50,24),(44,10),(36,3),2),((47,34),(64,32),(78,38),1.8)): c.l([a,b,d],w,'bo',3); c.l([(a[0],a[1]+1),(b[0],b[1]+1)],1,'bo',1)
        monte(c,48,63,18,4)
    elif i==3:
        c.limb((14,54),(74,34),11,11,'fer',.3); c.e(75,33,7,12,'fer',.9,3); c.flat(c.ell(76,33,4.6,9),'coal',0)
        for k in(.25,.62): x,y=14+60*k,54-20*k; c.l([(x-4,y-12),(x+4,y+12)],3,'fer',4); c.l([(x-2.6,y-12),(x+5.4,y+12)],1,'fer',1)
        for x,y,h in((70,42,10),(74,44,14),(77,43,8)): c.l([(x,y),(x,y+h)],2,'coal',1)
        monte(c,26,62,28,9); monte(c,70,63,20,5)
    elif i==4:
        c.l([(36,38),(22,34),(12,24),(10,12)],5,'bone',3); c.l([(60,38),(74,34),(84,24),(86,12)],5,'bone',3); c.l([(36,40),(22,36),(13,26)],1.4,'bone',1); c.l([(60,40),(74,36),(83,26)],1.4,'bone',1)
        c.f([(34,32),(48,28),(62,32),(60,44),(55,60),(41,60),(36,44)],'bone',.5,6); c.flat(c.ell(41,42,3.6,4.2),'coal',0); c.flat(c.ell(55,42,3.6,4.2),'coal',0); c.l([(45,52),(46,56)],2,'coal',1); c.l([(51,52),(50,56)],2,'coal',1); c.l([(48,31),(47,38)],1,'bone',1)
        monte(c,48,64,26,4)
    elif i==5:
        rng=np.random.default_rng(5)
        for k in range(26): a=-math.pi*(.08+.84*k/25); q=18+rng.random()*18; c.l([(48+rng.integers(-7,8),62),(48+q*.6*math.cos(a),60+q*.75*math.sin(a)),(48+q*1.25*math.cos(a),62+q*math.sin(a)+3)],1.5,'pal',int(rng.integers(1,5)))
        monte(c,48,64,16,3)
    elif i==6:
        c.f([(26,24),(54,16),(64,54),(34,62)],'fer',.4,9,False); c.e(40,20,14.5,5.6,'fer',.9,3,-.28); c.flat(c.ell(40,20.4,11,3.6,-.28),'coal',0)
        for y in(32,44): c.l([(28+(y-24)*.23,y),(57+(y-24)*.26,y-8)],2.4,'fer',4); c.l([(28+(y-24)*.23,y+2),(57+(y-24)*.26,y-6)],1,'fer',0)
        c.l([(33,24),(35,40),(34,52)],3,'coal',1); monte(c,46,63,26,8)
    else:
        for k in range(4):
            x=18+k*21; c.l([(x,62),(x+(-1)**k*2,26+k%2*5)],3.4,'wood',2+k%2); c.l([(x-1,60),(x-1+(-1)**k*2,28+k%2*5)],1,'wood',4)
        c.l([(18,36),(39,40),(60,35),(81,42)],1,'coal',2); c.l([(18,46),(39,51),(58,54)],1,'coal',2); monte(c,18,64,9,3); monte(c,60,64,12,3); monte(c,82,64,9,3)
    return c.out()
MIUDAS=7
def miuda(i):
    """miudezas do chao, 24x16: duas pedrinhas, dois capins, osso, sucata e cacto pequeno"""
    c=S(24,16)
    if i==0: c.e(9,12.5,5,3.4,'rch',.3); c.e(16,13.6,3,2,'rch',0)
    elif i==1: c.e(7,13.6,2.6,1.8,'rch',.1); c.e(13,13,4,2.8,'arn',.2); c.e(19,14,1.8,1.4,'rch',0)
    elif i in(2,3):
        for k in range(7+i): a=-math.pi*(.14+.72*k/(6+i)); q=(8,11)[i-2]+(k*5)%4; c.l([(12,15),(12+q*.9*math.cos(a),15+q*math.sin(a)*.95)],1.2,'pal',1+(k*3)%4)
    elif i==4: c.l([(6,13),(17,10)],2,'bone',3); c.e(5,12,1.8,1.6,'bone',.8); c.e(6,14,1.6,1.4,'bone',.5); c.e(18,9,1.8,1.5,'bone',.8); c.e(18.6,11.4,1.6,1.4,'bone',.5)
    elif i==5: c.f([(5,14),(8,8),(17,9),(19,14)],'fer',.5,2,False); c.l([(12,9),(16,4)],1.8,'st',3); c.px(10,11,'fer',0); c.px(15,12,'fer',0)
    else: c.e(12,10,4.6,5,'mus',.3); [c.px(x,y,'bone',3) for x,y in((10,8),(13,7),(11,11),(15,10))]; c.e(17,13,2.4,2.4,'mus',.2); c.px(12,4,'rose',3)
    return c.out()
def rolante():
    """mato seco que o vento empurra, 32x32, redondo para poder girar"""
    c=S(32,32); rng=np.random.default_rng(8)
    for k in range(34):
        a,b=rng.random(2)*2*math.pi; q=13-rng.random()*4; c.l([(16+q*math.cos(a),16+q*math.sin(a)),(16+5*math.cos((a+b)/2),16+5*math.sin((a+b)/2)),(16+q*math.cos(b),16+q*math.sin(b))],1.2,'pal',int(rng.integers(0,5)))
    return c.out()
if __name__=='__main__':
    A=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    os.makedirs(f'{A}/texturas',exist_ok=True)
    for n,k in CHAOS.items(): areia(**k).save(f'{A}/texturas/chao_{n}.png')
    grade_piso().save(f'{A}/texturas/chao_3h.png')
    T=dict(poca_de_oleo=poca(),chapa=chapa(),cacto=fila([cacto(i) for i in(0,1)]),ossada=ossada(),aviso_fogo=aviso(),manometro=manometro(),planta_oleodutos=planta(),)
    T.update(porta_ferro=fila([porta_ferro(i) for i in(0,1)]),cerca_poco=fila([cerca(i) for i in(0,1)]),cortina_areia=fila([cortina(i) for i in(0,1)]),painel_valvulas=painel(),volante=volante(),bigorna=bigorna(),carroca=carroca(),bau_viajante=bau_viajante())
    T.update(deserto_grandes=fila([grande(i) for i in range(GRANDES)]),deserto_miudezas=fila([miuda(i) for i in range(MIUDAS)]),mato_rolante=rolante())
    for n,q in T.items(): q.save(f'{A}/texturas/{n}.png')
