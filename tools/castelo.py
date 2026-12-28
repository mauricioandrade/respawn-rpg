"""Castelo do Rei Demonio (regiao 5): pisos, parede de basalto, fachada, entradas e a mobilia da firma.
Uso: python3 tools/castelo.py [pasta de saida, padrao assets/]"""
import sys
from torre import *
R.update(bas=hexs('180e18 2c1a28 443040 5e4858 7c6472 a08a94'),lava=hexs('4a0c14 98200f e4581a ffa030 ffe48a fffbe0'),
 carp=hexs('1c2036 2a304c 3a4264 4e587e 68749c 8e9ac0'),aco=hexs('12142a 262c44 3c4864 566684 7a8caa a8b8cc'),bras=hexs('3c0a1c 6e1228 a42038 d43c4c f4787a'))
def base(seed):
    rng=np.random.default_rng(seed); yy,xx=np.mgrid[:CH,:CW]; return rng,yy,xx,xx/16-28,yy/16-12,ruido(rng,26),ruido(rng,5),ruido(rng,1.2)
def lajes(yy,xx,g,n,f,seed,alt=24,larg=40):
    """lajes grandes de basalto com rachaduras"""
    C=np.array(R['bas'],float); l=yy//alt; d=(xx+(l%2)*(larg//2))//larg; tom=np.random.default_rng(seed+1).random((60,60))[l%60,d%60]; v=1.6+tom*1.1+g*.25+f*.16; jx=(xx+(l%2)*(larg//2))%larg
    v=np.where((yy%alt==1)|(jx==1),v+.6,v); v=np.where((yy%alt<1)|(jx<1),0,v); v=np.where((np.abs(n)<.03)&(g>.3),0,v); return C[np.clip(np.round(v),0,4).astype(int)]
def passadeira(b,X,Z,n,g,xx,yy,z=1.7,meia=1.7,de=-99,ate=99):
    """tapete vermelho com friso de ouro e uma coroa a cada quatro passos"""
    T=np.array(R['bras'],float); A=np.array(R['lat2'],float); d=np.abs(Z-z); m=(d<meia)&(X>de)&(X<ate)&(n*.3+g*.4<1.7); tv=np.where((xx+yy)%4==0,2,1); u=((X+2)%4)-2
    cor=(np.abs(u)<.62)&(d<.42)&((Z-z)>-.42+np.abs(((u+.62)%.62)-.31)*1.1); b[m]=T[tv[m]]; b[m&cor]=T[3]
    for k,l in((meia-.12,2),(meia-.34,3)): b[m&(np.abs(d-k)<.05)]=A[l]
    e=m&~nd.binary_erosion(m,iterations=1); b[e]=T[0]; return b
def cafe(b,X,Z,n,L):
    """cafe derramado: brilha igual a oleo"""
    C=np.array(hexs('140a0c 24120f 38201a 6a4430'),float)
    for x,z,a,c in L:
        m=((X-x)/a)**2+((Z-z)/c)**2+n*.12; b=np.where((m<1.28)[...,None],b*.74,b); d=m<1; b[d]=C[1]; b[d&(m>.86)]=C[0]; b[d&(np.abs(np.sin(X*1.1+Z*3.2+n*.5))>.985)&(m<.7)]=C[3]
    return b
def imagem(b): return Image.fromarray(np.clip(b,0,255).astype(np.uint8))
def ponte():
    """5A: ponte de pedra sobre a lava e o patio das tres entradas"""
    rng,yy,xx,X,Z,g,n,f=base(101); V=np.array(R['lava'],float); r=np.abs(ruido(rng,9)); v=np.where(r<.16,3.3,np.where(r<.34,2.2,.7+f*.25)); v=np.where(r<.06,4,v); b=V[np.clip(np.round(v),0,5).astype(int)]
    crosta=(r>.7); b[crosta]=np.array(R['bas'],float)[np.clip(np.round(.6+f*.5),0,2).astype(int)][crosta]
    chao=(X>2.6+n*.14)|((Z>-3.6+n*.05)&(Z<6.9+n*.05)); p=lajes(yy,xx,g,n,f,101); b[chao]=p[chao]; b=np.where((chao&~nd.binary_erosion(chao,iterations=7,border_value=1))[...,None],b*.72+np.array([40,12,4]),b)
    t=chao.copy(); q=passadeira(b.copy(),X,Z,n,g,xx,yy,1.7,1.5); b[t]=q[t]; return imagem(b*(1+np.round(g)*.03)[...,None])
def escritorio():
    """5E: carpete em placas, com cafe por toda parte"""
    rng,yy,xx,X,Z,g,n,f=base(102); C=np.array(R['carp'],float); k=np.random.default_rng(8).random((60,60))[yy//24%60,xx//24%60]; v=1.4+k*1.2+f*.35+g*.2+np.where((xx//2+yy//24*1)%4==0,.35,0)
    v=np.where((yy%24<1)|(xx%24<1),.2,v); b=C[np.clip(np.round(v),0,4).astype(int)]; gasto=(np.abs(Z-1.7)<1.3+n*.2); b[gasto]=b[gasto]*.86+np.array([14,8,6])
    b=cafe(b,X,Z,n,[(-7.4,1.4,3.4,1.5),(-13,4.4,1.8,.8),(3.4,3.2,2.2,1.0),(9.6,1.2,3.4,1.5),(14.8,-2.4,1.6,.7),(-1.6,-2.2,1.6,.7)]); return imagem(b*(1+np.round(g)*.03)[...,None])
def salao(seed,meia,ate=99,brasao=None):
    rng,yy,xx,X,Z,g,n,f=base(seed); b=lajes(yy,xx,g,n,f,seed)
    if brasao:
        x,z,a=brasao; r=np.hypot(X-x,Z-z); an=np.arctan2(Z-z,X-x); A=np.array(R['lat2'],float)
        for k in(a,a-.45): b[np.abs(r-k)<.06]=A[2]
        for k in range(12): t=an-k*math.pi/6; b[(np.abs(np.sin(t)*r)<.06)&(np.cos(t)>0)&(r<a-.55)&(r>a-(1.3 if k%3==0 else .95))]=A[3]
        b[(np.abs(X-x)<.07)&(Z<z)&(Z>z-a*.6)]=A[3]; b[(np.abs(Z-z)<.07)&(X>x)&(X<x+a*.42)]=A[3]
    return imagem(passadeira(b,X,Z,n,g,xx,yy,1.7,meia,-99,ate)*(1+np.round(g)*.04)[...,None])
def basalto():
    """parede do castelo, 32x32, repete"""
    rng=np.random.default_rng(105); yy,xx=np.mgrid[:32,:32]; l=yy//16; k=rng.random((2,2))[l%2,((xx+(l%2)*8)//16)%2]; f=rng.random((32,32)); v=np.round(1.2+k*1.1+(f>.94)*1-(f<.06)*1); v=np.where(yy%16==1,v+1,v); v=np.where((yy%16<1)|((xx+(l%2)*8)%16<1),0,v); return Image.fromarray(np.array(R['bas'],np.uint8)[np.clip(v,0,5).astype(int)])
def castelo_longe():
    """o castelo ao fundo da ponte, com as janelas acesas de quem faz hora extra, 336x144"""
    c=S(336,144); rng=np.random.default_rng(106)
    def torre_(x,w,h,ponta=1):
        c.f([(x-w,144),(x-w,144-h),(x+w,144-h),(x+w,144)],'bas',-.6,6,False)
        if ponta: c.f([(x-w-4,144-h),(x,144-h-w*2.3),(x+w+4,144-h)],'bras',-.9,6,False); c.l([(x,144-h-w*2.3),(x,144-h-w*2.3-7)],1.6,'lat2',2)
        else:
            for k in range(int(w/4)): c.f([(x-w+k*8,144-h-5),(x-w+4+k*8,144-h-5),(x-w+4+k*8,144-h+2),(x-w+k*8,144-h+2)],'bas',-.4,2,False)
        for y in range(int(144-h+8),138,11):
            for a in range(int(-w+5),int(w-3),8):
                if rng.random()<.62: q=3 if rng.random()<.7 else 4; [c.px(x+a+i,y+j,'lava',q) for i in range(3) for j in range(5)]
    for a in((30,26,58,0),(92,32,74,0),(306,28,60,0),(246,32,72,0),(60,12,96,1),(276,12,92,1),(126,14,94,1),(212,14,98,1),(168,30,84,0),(168,13,104,1)): torre_(*a)
    return c.out()
def janela_castelo():
    """janela pontuda com o ceu vermelho, 40x80"""
    c=S(40,80); c.f([(1,80),(1,26),(20,0),(39,26),(39,80)],'bas',1.4,4,False); m=c.f([(6,74),(6,28),(20,8),(34,28),(34,74)],'lava',-1,3,False); c.flat(m,'lava',0); c.flat(c.poly([(0,74),(0,48),(40,40),(40,74)],False)&m,'lava',1); c.flat(c.poly([(0,74),(0,62),(40,56),(40,74)],False)&m,'lava',2)
    c.flat(c.poly([(4,74),(14,58),(20,60),(30,74)],False)&m,'coal',0); c.flat(c.ell(17,57,3.4,2)&m,'lava',4); c.l([(20,8),(20,74)],1.6,'bas',1,m); c.l([(6,34),(34,34)],1.6,'bas',1,m); c.l([(6,54),(34,54)],1.6,'bas',1,m); c.f([(0,74),(40,74),(40,80),(0,80)],'bas',1.8,2,False); return c.out()
def espelho_castelo():
    """o espelho da torre depois do Rival: do outro lado esta o castelo, 72x112"""
    c=S(72,112); c.f([(4,110),(4,36),(12,14),(36,2),(60,14),(68,36),(68,110)],'lat2',.4,6,False); m=c.f([(12,104),(12,38),(18,21),(36,11),(54,21),(60,38),(60,104)],'lava',-1,8,False); c.flat(m,'lava',0); c.flat(c.ell(36,66,30,34)&m,'lava',1); c.flat(c.ell(36,74,22,24)&m,'lava',2)
    for x,w,h in((22,5,40),(36,7,54),(50,5,38),(29,5,28),(43,5,30)): c.flat(c.poly([(x-w,96),(x-w,96-h),(x,86-h),(x+w,96-h),(x+w,96)],False)&m,'coal',0)
    for x,y in((21,66),(23,74),(35,52),(37,60),(35,70),(38,78),(50,68),(49,76),(29,78),(43,82)): c.px(x,y,'lava',4); c.px(x,y+1,'lava',4)
    c.flat(c.poly([(28,104),(33,84),(39,84),(44,104)],False)&m,'bras',2); c.e(36,6,7,6,'lat2',1,4); c.e(36,6,3,3,'crm',1,2)
    for y in(40,60,80,100): c.e(8,y,2.6,2.6,'lat2',1,2); c.e(64,y,2.6,2.6,'lat2',1,2)
    c.f([(0,104),(72,104),(72,112),(0,112)],'lat2',.8,3,False); return c.out()
# ---------- as tres entradas: 72x88, 0 fechada, 1 aberta ----------
def arco(c,r='bas'): c.f([(0,88),(0,28),(12,10),(36,1),(60,10),(72,28),(72,88)],r,1.4,6,False); return c.f([(9,88),(9,31),(18,18),(36,11),(54,18),(63,31),(63,88)],'coal',-1,3,False)
def entrada_portao(i):
    """Portao da Frente: folhas de ferro com crachas pendurados"""
    c=S(72,88); m=arco(c); c.flat(m,'coal',0)
    for s in((-1,1) if not i else ()): 
        c.f([(36+s*1,88),(36+s*1,13),(36+s*18,20),(36+s*26,32),(36+s*26,88)],'aco',-.2,4,False)
        for y in(34,54,74): c.l([(36+s*2,y),(36+s*26,y)],2.4,'aco',1); [c.px(36+s*k,y,'lat2',3) for k in(5,13,21)]
        c.e(36+s*6,58,3,3.6,'lat2',.8,2)
    if i:
        for s in(-1,1): c.f([(36+s*27,88),(36+s*27,31),(36+s*21,26),(36+s*21,88)],'aco',.2,3,False)
    c.e(36,8,6,5,'lat2',.8,3); c.l([(36,8),(36,5)],1,'coal',0); c.l([(36,8),(38,8)],1,'coal',0); return c.out()
def entrada_fornalha(i):
    """Fornalhas: chapa quente com valvula e fogo atras da grade"""
    c=S(72,88); m=arco(c); c.flat(m,'lava',1 if not i else 0); c.flat(c.ell(36,84,24,20)&m,'lava',2); c.flat(c.ell(36,88,16,13)&m,'lava',3)
    if not i:
        c.f([(9,50),(63,50),(63,88),(9,88)],'aco',-.3,4,False); c.f([(9,31),(18,18),(36,11),(54,18),(63,31),(63,38),(9,38)],'aco',-.1,4,False)
        for x in(18,30,42,54): c.l([(x,37),(x,51)],2.4,'aco',2)
        c.e(36,68,10,10,'crm',.4,3); c.e(36,68,6.4,6.4,'coal',.4,2); c.l([(27,68),(45,68)],2,'crm',3); c.l([(36,59),(36,77)],2,'crm',3); c.e(36,68,2.4,2.4,'lat2',1,1)
    return c.out()
def entrada_cripta(i):
    """Cripta: lapide que tapa a escada, com o nome de quem foi demitido"""
    c=S(72,88); m=arco(c); c.flat(m,'coal',0)
    if i:
        for k in range(5): c.f([(13+k*3,88-k*7),(59-k*3,88-k*7),(59-k*3,82-k*7),(13+k*3,82-k*7)],'bas',1.2-k*.5,2,False)
        c.flat(c.ell(36,46,7,9)&m,'alm',1); return c.out()
    c.f([(13,88),(13,40),(19,26),(36,18),(53,26),(59,40),(59,88)],'ped',1.4,6,False); c.e(36,38,8,8,'pap',.6,5); [c.px(a+i_,b,'coal',0) for a in(32,38) for b in(37,38) for i_ in(0,1)]; c.l([(33,43),(39,43)],1,'coal',1)
    for y,w in((54,14),(60,10),(66,13)): c.l([(36-w,y),(36+w,y)],1.4,'ped',1)
    c.l([(18,80),(26,72),(24,62)],1,'ped',0); return c.out()
def porta_general(i):
    """porta dupla da sala do general, com as nove fechaduras, 96x112"""
    c=S(96,112); c.f([(0,112),(0,20),(10,6),(48,0),(86,6),(96,20),(96,112)],'bas',1.5,6,False); m=c.f([(10,112),(10,24),(20,14),(48,9),(76,14),(86,24),(86,112)],'coal',-1,3,False); c.flat(m,'lava',0)
    for s in(-1,1):
        if i: c.f([(48+s*38,112),(48+s*38,24),(48+s*31,18),(48+s*31,112)],'bras',.2,3,False); continue
        c.f([(48+s*1,112),(48+s*1,10),(48+s*28,14),(48+s*38,24),(48+s*38,112)],'bras',.1,5,False); c.f([(48+s*6,60),(48+s*6,20),(48+s*32,26),(48+s*32,60)],'bras',-.7,3,False); c.f([(48+s*6,104),(48+s*6,68),(48+s*32,68),(48+s*32,104)],'bras',-.7,3,False); c.l([(48+s*38,40),(48+s*20,40)],2.4,'lat2',2); c.l([(48+s*38,88),(48+s*20,88)],2.4,'lat2',2)
    if not i:
        for k in range(9): x=48+(k%3-1)*9; y=48+k//3*10; c.e(x,y,3.4,3.4,'lat2',.8,2); c.px(x,y,'coal',0); c.px(x,y+1,'coal',0)
    c.f([(36,-1),(60,-1),(56,9),(40,9)],'lat2',.8,3,False); return c.out()
# ---------- mobilia ----------
def baia(i):
    """baia de trabalho, 96x64: 0 vazia com a tela ligada, 1 com quem nunca mais levantou"""
    c=S(96,64); c.f([(0,6),(96,6),(96,46),(0,46)],'carp',.8,3,False); c.f([(0,3),(96,3),(96,8),(0,8)],'st',.6,2,False); c.f([(6,14),(22,13),(22,25),(6,26)],'pap',.8,2,False); c.l([(8,22),(12,19),(15,20),(20,15)],1.2,'crm',2); c.f([(74,12),(84,12),(84,20),(74,20)],'ama',.6,2,False); c.f([(78,22),(88,22),(88,30),(78,30)],'mol' if 'mol' in R else 'crm',.6,2,False)
    c.f([(34,14),(62,14),(62,36),(34,36)],'coal',.6,3,False); m=c.f([(37,17),(59,17),(59,33),(37,33)],'alm',0,2,False); c.flat(m,'alm',1); [c.l([(39,y),(39+w,y)],1,'alm',4) for y,w in((20,14),(23,9),(26,16),(29,6))]; c.f([(45,36),(51,36),(53,41),(43,41)],'coal',.6,2,False)
    c.f([(0,41),(96,41),(96,47),(0,47)],'mad',1.8,3,False); c.f([(4,47),(26,47),(26,64),(4,64)],'st',.1,3,False); [c.l([(10,y),(20,y)],1.4,'st',4) for y in(52,59)]; c.l([(90,47),(90,64)],3,'st',2)
    for k in range(5): c.f([(66+k%2,38-k*2.6),(80+k%2,38-k*2.6),(80+k%2,40.6-k*2.6),(66+k%2,40.6-k*2.6)],'pap',.8-k%2*.6,1,False)
    if i:
        c.e(46,30,8,7.4,'pap',.6,5); [c.px(a+j,b,'coal',0) for a in(42,48) for b in(30,31) for j in(0,1)]; c.l([(43,35),(50,35)],1,'coal',1); c.f([(34,38),(58,38),(64,47),(28,47)],'lin',.2,5); c.f([(44,38),(48,38),(49,46),(43,46)],'bras',.8,2,False); c.l([(32,45),(24,42)],2.4,'pap',2)
    else: c.f([(24,34),(30,34),(29,41),(25,41)],'lin',.6,2,False); c.l([(26,31),(27,29)],1,'lin',2)
    return c.out()
def cafeteira():
    """a maquina de cafe que nao para de pingar, 56x72"""
    c=S(56,72); c.f([(2,46),(54,46),(54,72),(2,72)],'mad',.4,4,False); c.f([(0,42),(56,42),(56,48),(0,48)],'mad',1.6,2,False); c.f([(10,2),(46,2),(46,42),(10,42)],'st',-.1,6,False); c.f([(8,0),(48,0),(48,10),(8,10)],'crm',.6,3,False); c.f([(15,18),(41,18),(41,38),(15,38)],'coal',0,3,False); c.e(16,5,2,2,'lava',2,1); c.e(22,5,2,2,'coal',0,1)
    c.f([(20,26),(36,26),(38,38),(18,38)],'alm',-.4,4); c.flat(c.poly([(19,31),(37,31),(38,38),(18,38)],False),'coal',0); c.l([(28,18),(28,31)],1.6,'coal',2); c.l([(37,29),(41,30),(40,35),(37,36)],1.6,'coal',2)
    for x,y,h in((12,48,14),(24,48,20),(33,48,9)): c.l([(x,y),(x,y+h)],2.6,'coal',0); c.px(x,y+2,'coal',3)
    c.f([(47,32),(54,32),(53,42),(48,42)],'lin',.6,2,False); return c.out()
def relogio_ponto():
    """relogio de ponto parado as cinco e cinquenta e nove, 40x64"""
    c=S(40,64); c.f([(3,2),(37,2),(37,46),(3,46)],'mad',.6,4,False); c.e(20,17,13,13,'lat2',.6,4); c.e(20,17,10.4,10.4,'pap',1.2,4)
    for k in range(12): c.px(20+math.sin(k*math.pi/6)*8.4,17-math.cos(k*math.pi/6)*8.4,'coal',1)
    c.l([(20,17),(20,24)],1.6,'coal',0); c.l([(20,17),(19,8)],1.2,'crm',2); c.f([(9,35),(31,35),(31,39),(9,39)],'coal',0,2,False); c.f([(14,37),(26,37),(26,55),(14,55)],'pap',1,2,False); [c.l([(16,y),(24,y)],1,'coal' if y%2 else 'crm',2) for y in(42,45,48,51)]; return c.out()
def quadro_metas():
    """grafico de metas: a seta fura a moldura, 104x80"""
    a=Image.new('RGBA',(104,80)); q=fundo(104,64,'pap',4); d=moldura(q,'mad',2); txt(d,8,6,'METAS',esc('coal',1)); [d.line([(10,y),(94,y)],fill=esc('pap',2)) for y in(22,32,42,52)]; [d.rectangle([14+k*12,54-h,21+k*12,55],fill=esc('carp',3)) for k,h in enumerate((6,9,14,20,27,36))]; a.paste(q,(0,16))
    d=ImageDraw.Draw(a); P=[(12,64),(26,60),(38,52),(50,50),(64,34),(76,30),(92,6)]; d.line(P,fill=esc('coal',0),width=6); d.line(P,fill=esc('crm',3),width=3); d.polygon([(84,8),(97,0),(98,16)],fill=esc('crm',3),outline=esc('coal',0)); return a
def cartaz(i):
    """cartazes da firma, 64x72: 0 somos familia, 1 o funcionario do mes"""
    a=fundo(64,72,('carp','ama')[i],(2,3)[i]); moldura(a,('st','mad')[i],2); c=S(64,72)
    if i==0:
        for x,y,k in((19,38,.9),(45,38,.9),(32,46,.6)): c.f([(x-8*k,y+20*k),(x-6*k,y+8*k),(x+6*k,y+8*k),(x+8*k,y+20*k)],'bras',.6,3); c.e(x,y,8*k,7.4*k,'pap',.8,4); [c.px(x+b,y-1,'coal',0) for b in(-3,-2,2,3)]; c.l([(x-2,y+3),(x+2,y+3)],1,'coal',0)
    else: c.f([(17,66),(20,52),(44,52),(47,66)],'carp',.8,4); c.f([(29,52),(35,52),(36,65),(28,65)],'bras',.8,2,False); c.e(32,41,11,10.6,'pap',.8,5); [c.px(x+j,y,'coal',0) for x in(27,35) for y in(40,41,42) for j in(0,1)]; c.l([(28,47),(36,47)],1,'coal',0)
    im=c.out(); a.paste(im,(0,0),im); d=ImageDraw.Draw(a); [txt(d,x,y,s,esc('lin',4) if i==0 else esc('coal',1)) for x,y,s in (((13,4,'Somos'),(5,14,'família')) if i==0 else ((9,4,'O pior'),(9,14,'do mês')))]; return a
def mural():
    """os oito recados dos outros mundos, 112x72"""
    a=fundo(112,72,'mad',3); d=moldura(a,'mad',1); q=np.asarray(a).copy(); r=np.random.default_rng(110); q[4:-4,4:-4,:3]=np.clip(q[4:-4,4:-4,:3]+r.integers(-8,9,(64,104,1)),0,255); a=Image.fromarray(q); d=ImageDraw.Draw(a)
    for k,p in enumerate(('lin','ama','alm','pap','bras','slm','carp','lat2')):
        x=8+(k%4)*25+int(r.integers(-2,3)); y=8+(k//4)*30+int(r.integers(-2,3)); d.rectangle([x,y,x+20,y+24],fill=esc(p,4 if p in('lin','ama','alm','pap','lat2') else 3),outline=esc('coal',1)); [d.line([(x+3,y+6+j*4),(x+int(r.integers(9,18)),y+6+j*4)],fill=esc('coal',1)) for j in range(4)]; d.ellipse([x+8,y-1,x+11,y+2],fill=esc('crm',3))
    return a
def estandarte():
    """estandarte do Rei: coroa em cima de um relogio, 40x88"""
    c=S(40,88); c.l([(1,3),(39,3)],3,'lat2',3); m=c.f([(4,4),(36,4),(36,78),(20,88),(4,78)],'bras',.2,8,False); c.l([(6,5),(6,76)],1.4,'lat2',3,m); c.l([(34,5),(34,76)],1.4,'lat2',3,m); c.f([(11,32),(10,19),(15,25),(20,16),(25,25),(30,19),(29,32)],'lat2',.8,3,False); c.e(20,50,10,10,'lat2',.6,4); c.e(20,50,7.4,7.4,'coal',.2,3); c.l([(20,50),(20,44)],1.4,'lat2',4); c.l([(20,50),(25,52)],1.4,'lat2',4); return c.out()
def armadura():
    """armadura de enfeite, de gravata, 48x88"""
    c=S(48,88); c.f([(6,88),(8,80),(40,80),(42,88)],'bas',1.8,3,False)
    for x in(17,31): c.f([(x-5,80),(x-4,56),(x+4,56),(x+5,80)],'aco',.2,5,False)
    c.f([(9,34),(24,28),(39,34),(36,58),(12,58)],'aco',.4,10); c.e(9,36,7,6,'aco',.8,5); c.e(39,36,7,6,'aco',.8,5); c.limb((8,40),(12,56),4,4,'aco',.2); c.limb((40,40),(37,54),4,4,'aco',.2); c.f([(22,30),(26,30),(28,48),(24,53),(20,48)],'bras',.8,2,False)
    c.f([(15,26),(15,12),(24,5),(33,12),(33,26),(24,30)],'aco',.6,8); c.f([(17,16),(31,16),(30,19),(18,19)],'coal',0,1,False); c.f([(22,6),(26,6),(30,-1),(24,1),(14,0)],'bras',.8,3); c.l([(39,20),(39,80)],2.4,'mad',3); c.f([(39,4),(44,16),(39,24),(34,16)],'aco',1,3,False); return c.out()
def braseiro():
    """braseiro de ferro; o fogo e da cena, 32x44"""
    c=S(32,44); [c.l([(16,20),(16+a,43)],2.6,'st',1) for a in(-9,0,9)]; c.f([(2,8),(30,8),(24,22),(8,22)],'st',.2,5); c.e(16,8,14,3.4,'lava',1,2); c.l([(3,8),(29,8)],1.2,'lava',4); return c.out()
PECAS={'chao_5a':lambda:ponte(),
 'chao_5e':lambda:escritorio(),
 'chao_5f':lambda:salao(103,1.6),
 'chao_5g':lambda:salao(104,1.7,15.4,(11,.8,3.6)),
 'chao_5h':lambda:salao(105,1.7,14.6,(7,.8,4.2)),
 'basalto':lambda:basalto(),
 'castelo_longe':lambda:castelo_longe(),
 'janela_castelo':lambda:janela_castelo(),
 'espelho_castelo':lambda:espelho_castelo(),
 'entrada_portao':lambda:fila([entrada_portao(i) for i in(0,1)]),
 'entrada_fornalha':lambda:fila([entrada_fornalha(i) for i in(0,1)]),
 'entrada_cripta':lambda:fila([entrada_cripta(i) for i in(0,1)]),
 'porta_general':lambda:fila([porta_general(i) for i in(0,1)]),
 'baia':lambda:fila([baia(i) for i in(0,1)]),
 'cafeteira':lambda:cafeteira(),
 'relogio_ponto':lambda:relogio_ponto(),
 'quadro_metas':lambda:quadro_metas(),
 'cartaz_firma':lambda:fila([cartaz(i) for i in(0,1)]),
 'mural_recados':lambda:mural(),
 'estandarte':lambda:estandarte(),
 'armadura':lambda:armadura(),
 'braseiro':lambda:braseiro(),
 'placa_portao':lambda:placa('Portão','mad','lat2'),
 'placa_fornalhas':lambda:placa('Fornalhas','mad','lat2'),
 'placa_cripta':lambda:placa('Cripta','mad','lat2'),
 'placa_castelo':lambda:placa('Matriz do Rei Demônio','esc','au')}
def grava(a): A,n=a; PECAS[n]().save(f'{A}/texturas/{n}.png')
if __name__=='__main__':
    from multiprocessing import Pool
    A=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    # so as pecas pedidas depois da pasta; sem pedido, todas
    with Pool(6) as p: p.map(grava,[(A,n) for n in sys.argv[2:] or PECAS],1)
