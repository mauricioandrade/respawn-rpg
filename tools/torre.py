"""Torre dos Espiritos (regiao 4): pisos das salas, tijolo, guiches, senha, cordao da fila, cadeiras, placares, espelho e portas.
Uso: python3 tools/torre.py [pasta de saida, padrao assets/]"""
import sys
from deserto import *
R.update(ped=hexs('1c1a30 2c2a48 403e62 585680 75749e 9a9bc0'),tap=hexs('2a0c20 561830 8a2440 b83c50 e07468'),
 lat2=hexs('3a2016 6e4420 a8742c d8a848 f4d884 fff6cc'),alm=hexs('1a2c58 2f5590 4f8cc4 86c4e2 c2ecf2 f4ffff'),mad=hexs('22162a 3c2438 5e3a44 845850 ac7c62 d0a480'))
PISOS={'4b':(81,2.6,None),'4c':(82,1.7,None),'4d':(83,1.8,(0,-1.2,5.2)),'4e':(84,1.6,None),'4f':(85,1.7,None),'4g':(86,1.5,(4,.4,5.6))}
def piso_torre(seed,meia,roda=None):
    """lajes de pedra com um tapete comprido e, em algumas salas, um circulo gravado"""
    rng=np.random.default_rng(seed); yy,xx=np.mgrid[:CH,:CW]; X=xx/16-28; Z=yy/16-12; g=ruido(rng,26); n=ruido(rng,5); f=ruido(rng,1.2); C=np.array(R['ped'],float)
    fila_=yy//20; dx=(xx+(fila_%2)*16)//32; tom=np.random.default_rng(seed+1).random((60,60))[fila_%60,dx%60]
    v=1.5+tom*1.2+g*.25+f*.16; junta=(yy%20<1)|((xx+(fila_%2)*16)%32<1); luz=(yy%20==1)&~junta; v=np.where(luz,v+.7,v); v=np.where(junta,0,v); v=np.where((np.abs(n)<.035)&(g>.5),0,v)
    b=C[np.clip(np.round(v),0,4).astype(int)]
    if roda:
        x,z,a=roda; r=np.hypot(X-x,(Z-z)*1.0); an=np.arctan2(Z-z,X-x)
        for k in(a,a-.5): b[(np.abs(r-k)<.055)]=C[5]
        b[(r<a-.12)&(r>a-.38)&(np.sin(an*24)>.55)]=C[4]; b[(np.abs(r-a*.45)<.05)]=C[4]
        for k in range(6): t=an-k*math.pi/3; b[(np.abs(np.sin(t)*r)<.045)&(np.cos(t)>0)&(r<a-.5)&(r>a*.45)]=C[4]
    T=np.array(R['tap'],float); A=np.array(R['lat2'],float); d=np.abs(Z-1.7); m=(d<meia)&(n*.4+g*.5<1.5)
    trama=((xx+yy)%4==0); tv=np.where(trama,2,1); los=(np.abs(((X+1.5)%3)-1.5)*.9+d)<.62; tv=np.where(los,3,tv); b[m]=T[tv[m]]
    for k,l in((meia-.12,2),(meia-.36,3)): b[m&(np.abs(d-k)<.05)]=A[l]
    e=m&~nd.binary_erosion(m,iterations=1); b[e]=T[0]
    return Image.fromarray(np.clip(b*(1+np.round(g)*.04)[...,None],0,255).astype(np.uint8))
def patio():
    """fora da torre: terra roxa da noite com um caminho de laje gasto"""
    rng=np.random.default_rng(80); yy,xx=np.mgrid[:CH,:CW]; X=xx/16-28; Z=yy/16-12; g=ruido(rng,26); n=ruido(rng,5); f=ruido(rng,1.2); T=hx('1e1a30 2c2742 3b3554 4d4768 66608a'); C=np.array(R['ped'],float)
    b=T[np.clip(np.round(1.7+g*.45+f*.35),0,4).astype(int)].astype(float); G=hx('24404a 356068 4e8480'); m=(g*.8+n*.45>1.1); b[m]=G[np.clip(np.round(1+f*.6),0,2).astype(int)][m]
    t=np.abs(Z-1.7-.25*np.sin(X*.4))<1.9+n*.2; fila_=yy//18; k=np.random.default_rng(7).random((60,60))[fila_%60,((xx+(fila_%2)*14)//28)%60]; q=np.where((yy%18<1)|((xx+(fila_%2)*14)%28<1),0,np.clip(np.round(2+k*1.4+f*.2),1,4)).astype(int); t&=~(k>.93); b[t]=C[q][t]
    e=t&~nd.binary_erosion(t,iterations=2,border_value=1); b[e]*=.65; return Image.fromarray(np.clip(b,0,255).astype(np.uint8))
def tijolo():
    """tijolo da torre, 32x32, repete"""
    rng=np.random.default_rng(87); yy,xx=np.mgrid[:32,:32]; l=yy//8; k=rng.random((4,2))[l%4,((xx+(l%2)*8)//16)%2]; f=rng.random((32,32)); v=np.round(1.4+k*1.3+(f>.93)*1-(f<.05)*1); v=np.where(yy%8==1,v+1,v); v=np.where((yy%8<1)|((xx+(l%2)*8)%16<1),0,v); return Image.fromarray(np.array(R['ped'],np.uint8)[np.clip(v,0,4).astype(int)])
def guiche(i):
    """guiche de atendimento, 80x72: 0 fechado, 1 volto ja, 2 com luz e ninguem dentro"""
    c=S(80,72); c.f([(4,6),(76,6),(76,44),(4,44)],'mad',.4,4,False); c.f([(0,0),(80,0),(77,8),(3,8)],'mad',1.2,3,False); c.f([(12,12),(68,12),(68,40),(12,40)],'alm',(-1.6,-1.6,1.2)[i],3,False)
    if i<2:
        for y in range(13,40,4): c.l([(12,y),(68,y)],2.6,'st',2 if (y//4)%2 else 1)
    else: c.l([(18,36),(34,16)],2,'alm',5); c.l([(24,37),(37,20)],1.4,'alm',5)
    c.f([(0,42),(80,42),(80,49),(0,49)],'mad',1.6,3,False); c.f([(3,49),(77,49),(77,72),(3,72)],'mad',-.1,3,False)
    for x in(8,32,56): c.f([(x,53),(x+16,53),(x+16,68),(x,68)],'mad',.7,3,False)
    c.f([(36,34),(44,34),(44,42),(36,42)],'coal',0,2,False); c.e(66,41,3.4,2.4,'lat2',1,2)
    q=np.asarray(c.out()).copy(); T=('FECHADO','VOLTO JÁ','')[i]
    if T: w=len(T)*8+4; x=40-w//2; q[19:32,x:x+w]=(*R['pap'][4],255); q[19,x:x+w]=q[31,x:x+w]=(*R['crm'][2],255); q[19:32,x]=q[19:32,x+w-1]=(*R['crm'][2],255); m=letras_altas(T); o=q[...,:3].astype(int); cola3(o,m,x+2,20,R['crm'][1]); q[...,:3]=o
    return Image.fromarray(q)
def maquina():
    """maquina de senha com o papel saindo, 32x56"""
    c=S(32,56); c.f([(12,30),(20,30),(21,52),(11,52)],'st',.2,4); c.e(16,53,10,3,'st',.2,2); c.e(16,16,14,14,'crm',.6,10); c.e(16,15,8,8,'lin',.6,4); c.f([(11,24),(21,24),(21,28),(11,28)],'coal',0,2,False); c.f([(12,27),(20,27),(21,38),(13,39)],'pap',1.2,3,False)
    for y in(30,33): c.l([(14,y),(19,y)],1,'coal',1)
    c.l([(12,15),(15,12),(18,15)],1.5,'crm',2); c.l([(15,12),(15,19)],1.5,'crm',2); return c.out()
def cordao():
    """dois pedestais com o cordao vermelho da fila, 72x36"""
    c=S(72,36); c.l([(8,9),(22,17),(36,19),(50,17),(64,9)],3.6,'tap',3); c.l([(8,8),(22,16),(36,18),(50,16),(64,8)],1.2,'tap',4)
    for x in(7,65): c.f([(x-1.8,8),(x+1.8,8),(x+1.8,32),(x-1.8,32)],'lat2',.6,2,False); c.e(x,6,3.6,3.6,'lat2',.9,3); c.e(x,33,6.4,2.6,'lat2',.4,2)
    return c.out()
def painel_senha():
    """painel luminoso que nunca anda, 96x44"""
    a=fundo(96,44,'coal',1); d=moldura(a,'st',2); d.rectangle([2,2,93,41],outline=esc('st',1)); txt(d,28,5,'SENHA',esc('alm',4)); d.rectangle([20,17,75,38],fill=(24,6,14)); D={'0':'1111110','3':'1111001'}
    for k,ch in enumerate('0003'):
        x=25+k*12
        for s,on in zip(((x+1,19,x+6,20),(x+7,21,x+8,26),(x+7,29,x+8,34),(x+1,35,x+6,36),(x-1,29,x,34),(x-1,21,x,26),(x+1,27,x+6,28)),D[ch]): d.rectangle(s,fill=esc('crm',3) if on=='1' else (52,12,22))
    return a
def cadeiras(i):
    """cadeiras de espera, 96x56: 0 vazias, 1 com quem esperou demais"""
    c=S(96,56)
    for k in range(3):
        x=6+k*30; c.f([(x,14),(x+24,14),(x+23,34),(x+1,34)],'tap',.5,4); c.f([(x-1,33),(x+25,33),(x+26,40),(x-2,40)],'tap',1,4); c.l([(x+5,41),(x+5,50)],2,'st',2); c.l([(x+19,41),(x+19,50)],2,'st',2)
    c.l([(2,49),(94,49)],2.6,'st',3)
    if i:
        c.e(48,9,7,7,'pap',.6,5)
        for a in(46,52): c.px(a,9,'coal',0); c.px(a,10,'coal',0); c.px(a+1,9,'coal',0); c.px(a+1,10,'coal',0)
        c.l([(48,16),(48,34)],2.4,'pap',2)
        for k in range(4): c.l([(42+k*.5,20+k*3.4),(48,19+k*3.4),(54-k*.5,20+k*3.4)],1.6,'pap',3)
        c.l([(43,36),(41,52)],2.2,'pap',2); c.l([(53,36),(55,52)],2.2,'pap',2); c.l([(43,20),(39,32),(46,35)],1.8,'pap',2); c.l([(54,20),(58,30),(52,34)],1.8,'pap',2); c.f([(43,31),(55,29),(56,37),(44,39)],'pap',1.4,2,False); c.l([(46,34),(53,33)],1,'crm',2)
    return c.out()
def placar_torre():
    """quem ja subiu a torre, 104x72; os nomes de verdade cada heroi le de um jeito"""
    a=fundo(104,72,'mad',1); d=moldura(a,'lat2',2); d.rectangle([2,2,101,69],outline=esc('lat2',1)); txt(d,16,6,'SUBIRAM:',esc('lat2',4)); r=np.random.default_rng(5)
    for k in range(5):
        y=21+k*10; txt(d,8,y,str(k+1),esc('lat2',3)); x=22
        while x<70: w=int(r.integers(4,10)); d.line([(x,y+5),(min(74,x+w),y+5)],fill=esc('pap',3 if k!=2 else 4),width=3 if k==2 else 2); x+=w+3
        d.line([(82,y+5),(94,y+5)],fill=esc('crm',3),width=2)
    d.rectangle([4,40,99,49],outline=esc('au',4)); return a
def janela_torre():
    """janela em arco com a lua, 40x72"""
    c=S(40,72); c.f([(2,72),(2,22),(8,8),(20,1),(32,8),(38,22),(38,72)],'ped',.7,4,False); m=c.f([(7,68),(7,24),(12,12),(20,6),(28,12),(33,24),(33,68)],'alm',-1.4,3,False); c.flat(m,'alm',0); c.flat(c.ell(23,25,7.4,7.4)&m,'alm',5); c.flat(c.ell(26,23,2,2)&m,'alm',4); c.flat(c.ell(20,28,1.5,1.5)&m,'alm',4)
    for x,y in((12,40),(28,46),(16,58),(11,22),(29,60)): c.px(x,y,'alm',4)
    c.l([(20,6),(20,68)],1.6,'ped',1,m); c.l([(7,40),(33,40)],1.6,'ped',1,m); c.f([(0,67),(40,67),(40,72),(0,72)],'ped',1.4,2,False); return c.out()
def velas():
    """tres velas derretidas num canto, 36x36; o fogo e da cena"""
    c=S(36,36)
    for x,h,w in((9,17,4.4),(19,8,5),(29,21,4)): c.f([(x-w,34),(x-w,h),(x+w,h),(x+w,34)],'pap',.6,5); c.l([(x-w+1,h+1),(x-w+1,h+8)],2,'pap',4); c.l([(x,h),(x,h-3)],1.2,'coal',0)
    c.e(18,34,17,2.4,'pap',-.2,2); return c.out()
def espelho():
    """o espelho de onde sai o Rival, 72x112"""
    c=S(72,112); c.f([(4,110),(4,36),(12,14),(36,2),(60,14),(68,36),(68,110)],'lat2',.4,6,False); m=c.f([(12,104),(12,38),(18,21),(36,11),(54,21),(60,38),(60,104)],'alm',-1,8,False); c.flat(m,'alm',1)
    c.flat(c.poly([(12,86),(12,60),(46,14),(56,24)],False)&m,'alm',2); c.flat(c.poly([(24,104),(60,52),(60,70),(38,104)],False)&m,'alm',2)
    c.flat((c.ell(36,48,8,9)|c.poly([(24,104),(25,68),(31,59),(41,59),(47,68),(48,104)]))&m,'alm',0); c.flat(c.ell(33,47,1.4,1.8),'alm',5); c.flat(c.ell(39,47,1.4,1.8),'alm',5)
    c.e(36,6,7,6,'lat2',1,4); c.e(36,6,3,3,'crm',1,2)
    for y in(40,60,80,100): c.e(8,y,2.6,2.6,'lat2',1,2); c.e(64,y,2.6,2.6,'lat2',1,2)
    c.f([(0,104),(72,104),(72,112),(0,112)],'lat2',.8,3,False); return c.out()
def portao_torre():
    """porta de entrada em arco, aberta para uma luz azul, 88x104"""
    c=S(88,104); c.f([(0,104),(0,38),(12,14),(44,0),(76,14),(88,38),(88,104)],'ped',1.1,6,False); m=c.f([(12,104),(12,42),(22,22),(44,11),(66,22),(76,42),(76,104)],'coal',0,3,False); c.flat(m,'alm',0); c.flat(c.poly([(28,104),(36,48),(44,40),(52,48),(60,104)])&m,'alm',1); c.flat(c.poly([(36,104),(41,62),(44,56),(47,62),(52,104)])&m,'alm',2)
    for s in(-1,1): c.f([(44+s*32,104),(44+s*32,40),(44+s*24,24),(44+s*20,24),(44+s*20,104)],'mad',.4,3,False); [c.l([(44+s*20,y),(44+s*32,y)],2,'lat2',2) for y in(44,70,94)]
    c.f([(38,2),(50,2),(48,13),(40,13)],'lat2',.8,3,False); return c.out()
def porta_arquivo(i):
    """Arquivo Morto: porta de madeira coberta de selos de papel, 56x72: 0 fechada, 1 aberta"""
    c=S(56,72); c.f([(0,0),(56,0),(56,72),(0,72)],'ped',1,4,False); c.f([(5,5),(51,5),(51,72),(5,72)],'coal' if i else 'mad',0 if i else .4,3,False)
    if i: c.flat(c.poly([(5,5),(51,5),(51,72),(5,72)],False),'coal',0); c.f([(43,5),(51,5),(51,72),(43,72)],'mad',.4,2,False); return c.out()
    for x in(16,28,40): c.l([(x,6),(x,72)],1,'mad',0)
    for x,y,a in((8,14,2),(30,10,-2),(18,30,3),(33,38,-3),(9,48,1)): c.f([(x,y+a),(x+14,y),(x+15,y+15),(x+1,y+15+a)],'pap',.8,3,False); c.e(x+7,y+8,3.6,3.6,'crm',.7,2); c.l([(x+3,y+3+a*.6),(x+11,y+3)],1,'coal',2)
    return c.out()
def porta_elevador(i):
    """Elevador de carga: grade sanfonada, 56x72: 0 parado, 1 aberto"""
    c=S(56,72); c.f([(0,0),(56,0),(56,72),(0,72)],'st',-.2,4,False); c.flat(c.poly([(5,9),(51,9),(51,72),(5,72)],False),'coal',0); c.f([(16,1),(40,1),(40,8),(16,8)],'lat2',.4,2,False); c.px(24,4,'crm',3); c.px(28,4,'lat2',0); c.px(32,4,'lat2',0)
    for x in(range(5,17,3) if i else range(5,52,5)): c.l([(x,9),(x,72)],1.6,'lat2',3)
    if not i:
        for y in range(9,72,10):
            for x in range(5,46,10): c.l([(x,y),(x+5,y+5),(x+10,y)],1.2,'lat2',2)
    return c.out()
def porta_portaria(i):
    """Portaria dos Espiritos: arco com uma cortina de alma, 56x72: 0 barrado, 1 livre"""
    c=S(56,72); c.f([(0,72),(0,22),(10,6),(28,0),(46,6),(56,22),(56,72)],'ped',1.1,5,False); m=c.f([(7,72),(7,25),(15,12),(28,7),(41,12),(49,25),(49,72)],'alm',-1,3,False); c.flat(m,'alm',0)
    if i: c.flat(c.ell(28,60,12,16)&m,'alm',1); return c.out()
    for k in range(5): x=12+k*8; c.l([(x,12),(x+2,28),(x-2,46),(x+2,72)],4.4,'alm',1+k%2,m); c.l([(x,12),(x+2,28),(x-2,46),(x+2,72)],1.2,'alm',4,m)
    for a in(23,33): c.flat(c.ell(a,34,3,4),'alm',0); c.px(a,33,'alm',5)
    c.flat(c.ell(28,44,4,3),'alm',0); return c.out()
def vela_acesa():
    c=S(8,12); c.flat(c.poly([(1,9),(1,6),(4,0),(7,6),(7,9),(4,12)]),'alm',2); c.flat(c.poly([(2.4,9),(2.6,7),(4,3),(5.6,7),(5.6,9),(4,11)]),'alm',5); return c.out()
def protecao(i):
    """lapide pequena que gira a frente de quem o Guarda protege, 40x44, 4 quadros com brilho passando"""
    c=S(40,44); m=c.f([(5,42),(5,16),(10,7),(20,3),(30,7),(35,16),(35,42)],'st',.7,5,False); c.f([(9,38),(9,17),(13,11),(20,8),(27,11),(31,17),(31,38)],'st',-.3,3,False)
    c.l([(20,14),(20,31)],3,'st',4); c.l([(14,20),(26,20)],3,'st',4)
    x=(-20,6,20,34)[i]; c.flat(c.poly([(x,44),(x+12,0),(x+18,0),(x+6,44)],False)&m,'alm',5); return c.out()
if __name__=='__main__':
    A=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    T={f'chao_{k}':piso_torre(*v) for k,v in PISOS.items()}
    T.update(chao_4a=patio(),tijolo_torre=tijolo(),guiche=fila([guiche(i) for i in range(3)]),maquina_senha=maquina(),cordao_fila=cordao(),painel_senha=painel_senha(),cadeiras_espera=fila([cadeiras(i) for i in(0,1)]),placar_torre=placar_torre(),janela_torre=janela_torre(),velas_torre=velas(),chama_azul=vela_acesa(),espelho_rival=espelho(),portao_torre=portao_torre(),
        porta_arquivo=fila([porta_arquivo(i) for i in(0,1)]),porta_elevador=fila([porta_elevador(i) for i in(0,1)]),porta_portaria=fila([porta_portaria(i) for i in(0,1)]),
        placa_fila=placa('Retire sua senha','esc','au'),placa_arquivo=placa('Arquivo Morto','mad','lat2'),placa_elevador=placa('Elevador','mad','lat2'),placa_portaria=placa('Portaria','mad','lat2'),placa_subida=placa('Subida: 3 andares','mad','lat2'))
    for n,q in T.items(): q.save(f'{A}/texturas/{n}.png')
    fila([protecao(i) for i in range(4)]).save(f'{A}/efeitos/protecao.png')
