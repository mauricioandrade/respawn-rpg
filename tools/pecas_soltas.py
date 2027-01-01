"""Pecas soltas do cenario da Academia (regiao 2) e da Torre (regiao 4): grandes 96x64, com o pe na borda de baixo, miudezas 24x16 e folhas de papel que voam.
Uso: python3 tools/pecas_soltas.py [pasta de saida, padrao assets/]"""
import sys
from torre import *
def perna(c,a,b): c.l([a,b],2.6,'st',2); c.l([(a[0]-1,a[1]),(b[0]-1,b[1])],1,'st',4)
def livro(c,x,y,w,cor,h=5):
    """livro deitado, com as folhas aparecendo na ponta"""
    c.f([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],cor,.5,2,False); c.l([(x+w-5,y+h/2),(x+w-1,y+h/2)],max(1,h-3),'pap',3)
ESCOLA=7
def escola(i):
    c=S(96,64)
    if i==0:   # carteira tombada
        c.f([(20,34),(32,16),(38,18),(28,62),(20,62)],'wood',.5,4,False); c.l([(33,18),(25,60)],1.4,'wood',4)
        perna(c,(32,26),(66,20)); perna(c,(28,54),(64,58)); perna(c,(66,20),(70,30)); perna(c,(64,58),(72,62)); c.l([(50,23),(48,56)],2,'st',1)
        c.f([(72,56),(86,52),(90,60),(76,63)],'pap',.5,2,False); c.l([(76,57),(85,55)],1,'dn',2); c.l([(77,60),(86,57)],1,'dn',2)
    elif i==1: # pilha de livros
        for k,(x,w,cor) in enumerate(((24,46,'refA'),(28,38,'dn'),(22,42,'mus'),(30,36,'rox'),(27,34,'wood'))): livro(c,x,57-k*7,w,cor,7)
        c.f([(70,62),(80,44),(86,47),(77,63)],'refA',.6,2,False)
    elif i==2: # cadeiras empilhadas
        for k in(0,1):
            y=k*-12; c.f([(30,42+y),(60,42+y),(64,47+y),(34,47+y)],'wood',.9,3,False); c.f([(28,18+y+6),(33,18+y+6),(35,42+y),(30,42+y)],'wood',.4,3,False)
        for a,b in(((33,46),(28,62)),((60,46),(66,62)),((38,46),(38,60)),((55,46),(56,60))): perna(c,a,b)
    elif i==3: # lixeira cheia de prova amassada
        c.f([(32,30),(62,30),(58,62),(36,62)],'st',.2,6,False)
        for y in(38,48): c.l([(34,y),(60,y)],1.4,'st',1)
        for x,y,r in((38,27,6),(48,23,7),(57,27,5.5),(70,58,5),(25,59,4.4)): c.e(x,y,r,r*.85,'pap',.6); c.l([(x-2,y),(x+1,y-2),(x+2,y+1)],1,'pap',1)
    elif i==4: # vaso com samambaia
        c.f([(34,42),(62,42),(57,62),(39,62)],'coral',.2,5,False); c.f([(32,39),(64,39),(64,45),(32,45)],'coral',.8,3,False)
        for k in range(15): a=-math.pi*(.03+.94*k/14); q=24+(k*7)%9; c.l([(48,40),(48+q*.7*math.cos(a),38+q*.95*math.sin(a)),(48+q*1.3*math.cos(a),40+q*.7*math.sin(a))],2.2,'mus',1+(k*3)%4)
    elif i==5: # mochila esquecida
        c.f([(30,34),(36,20),(58,20),(64,34),(66,62),(28,62)],'dn',.3,8); c.l([(40,20),(47,13),(54,20)],3,'dn',1); c.f([(35,42),(59,42),(61,58),(33,58)],'dn',.9,4); c.l([(36,45),(58,45)],1.4,'au',3); c.l([(34,31),(60,31)],1,'dn',0); livro(c,68,57,22,'refA',6)
    else:      # globo caido
        c.l([(30,60),(60,60)],4,'wood',2); c.l([(45,60),(45,54)],3,'wood',3); c.e(46,36,19,18,'esc2',.3); c.f([(34,26),(46,22),(50,32),(42,40),(33,36)],'mus',.5,4); c.f([(50,40),(60,36),(60,46),(53,50)],'mus',.2,3); c.l([(30,22),(25,38),(34,54),(50,57)],2,'au',3)
    return c.out()
TORRE=8
def chama(c,x,y,k=1): c.e(x,y,3*k,5*k,'alm',1.4,2); c.l([(x,y+3*k),(x,y-6*k)],1.4*k,'alm',5)
def torre_(i):
    c=S(96,64)
    if i==0:   # castical de pe baixo
        c.l([(48,62),(48,34)],4,'lat2',2); c.l([(30,30),(34,42),(48,44),(62,42),(66,30)],3,'lat2',3); c.f([(36,62),(40,57),(56,57),(60,62)],'lat2',.6,3)
        for x,y in((30,22),(48,24),(66,22)): c.f([(x-3,y),(x+3,y),(x+3,y+11),(x-3,y+11)],'bone',.5,2,False); chama(c,x,y-7)
    elif i==1: # pilha de processos
        for k in range(8): x=26+(k*5)%7; c.f([(x,57-k*5),(x+38,57-k*5),(x+38,62-k*5),(x,62-k*5)],('pap','pap','tap','pap','dn')[k%5],.3,2,False); c.l([(x+2,60-k*5),(x+36,60-k*5)],1,'pap',1)
        c.f([(66,60),(84,56),(88,62),(70,64)],'pap',.4,2,False)
    elif i==2: # coluna quebrada
        c.f([(14,62),(14,54),(44,54),(44,62)],'ped',.8,3,False); c.f([(18,54),(18,26),(26,20),(33,27),(40,22),(40,54)],'ped',.4,7,False)
        for x in(24,30,36): c.l([(x,30),(x,53)],1.2,'ped',1)
        c.f([(52,62),(54,48),(66,44),(78,50),(80,62)],'ped',.3,5); c.f([(82,62),(84,56),(91,57),(93,62)],'ped',.2,3)
    elif i==3: # vaso rachado
        c.f([(36,30),(60,30),(66,46),(56,62),(40,62),(30,46)],'rox',.3,8); c.f([(37,24),(59,24),(57,31),(39,31)],'rox',.9,3); c.l([(33,42),(63,42)],2,'lat2',3); c.l([(52,26),(47,36),(53,44),(49,54)],1.4,'coal',1)
    elif i==4: # caveira em cima de livros
        for k,(x,w,cor) in enumerate(((26,44,'tap'),(30,36,'dn'),(27,40,'mad'))): livro(c,x,56-k*7,w,cor,7)
        c.e(48,27,12,11,'bone',.5); c.f([(41,34),(55,34),(54,42),(42,42)],'bone',.3,3); c.flat(c.ell(44,28,3,3.4),'coal',0); c.flat(c.ell(53,28,3,3.4),'coal',0); c.l([(48,32),(48,34)],2,'coal',1); [c.l([(x,37),(x,41)],1,'coal',1) for x in(45,48,51)]
    elif i==5: # arquivo de aco com gaveta aberta
        c.f([(28,8),(62,8),(62,62),(28,62)],'st',.1,4,False)
        for y in(12,45): c.f([(31,y),(59,y),(59,y+14),(31,y+14)],'st',.7,3,False); c.l([(41,y+7),(49,y+7)],2,'st',0)
        c.f([(24,30),(56,30),(56,42),(24,42)],'st',1,3,False); c.f([(27,23),(52,21),(53,30),(27,30)],'pap',.4,2,False); c.l([(36,37),(44,37)],2,'st',0)
    elif i==6: # lapide
        c.f([(30,62),(30,30),(36,20),(48,16),(60,20),(66,30),(66,62)],'ped',.5,7,False); c.l([(48,26),(48,42)],2.4,'ped',1); c.l([(42,31),(54,31)],2.4,'ped',1)
        for y in(48,53): c.l([(38,y),(58,y)],1.2,'ped',1)
        c.e(28,60,7,4,'mus',.2); c.e(67,61,6,3,'mus',.1)
    else:      # velas derretidas no chao
        for x,h in((34,20),(44,30),(54,24),(63,14)): c.f([(x-4,62-h),(x+4,62-h),(x+5,62),(x-5,62)],'bone',.5,3); chama(c,x,62-h-7,.9)
        c.f([(24,63),(30,58),(66,58),(74,63)],'bone',.2,3)
    return c.out()
MIUDAS=5
def folha(c,x,y,r): c.f([(x-6,y+2),(x+3,y-2),(x+7,y+1),(x-2,y+5)],'pap',r,2,False); c.l([(x-2,y+2),(x+3,y)],1,'dn',2)
def miuda_escola(i):
    """folha, prova amassada, lapis, livro, folhas secas"""
    c=S(24,16)
    if i==0: folha(c,11,10,.4)
    elif i==1: c.e(12,11.4,4.4,3.8,'pap',.4); c.l([(9,11),(12,9),(14,12)],1,'pap',1)
    elif i==2: c.l([(5,14),(17,10)],2,'au',3); c.l([(17,10),(19,9.4)],1.6,'coal',1); c.l([(4,14.4),(5,14)],2,'rose',3)
    elif i==3: livro(c,6,11,11,'wood',4)
    else: c.e(8,13,3,1.6,'mus',.3); c.e(15,12,3,1.6,'wood',.8); c.e(19,14,2,1.2,'mus',.1)
    return c.out()
def miuda_torre(i):
    """folha, lascas de pedra, caveira pequena, toco de vela, teia rasgada de pergaminho"""
    c=S(24,16)
    if i==0: folha(c,11,10,.3)
    elif i==1: c.e(8,13,4,2.6,'ped',.6); c.e(15,13.6,3,2,'ped',.3); c.e(19.5,14,1.6,1.2,'ped',.2)
    elif i==2: c.e(11,10,4.2,3.8,'bone',.3); c.f([(8,12),(14,12),(13,15),(9,15)],'bone',.1,2); c.px(9,10,'coal',0); c.px(10,10,'coal',0); c.px(13,10,'coal',0); c.px(12,10,'coal',0)
    elif i==3: c.e(12,14,7,1.8,'bone',.1); c.f([(10,10),(14,10),(14,14),(10,14)],'bone',.5,2,False); c.e(12,6.5,1.5,2.6,'alm',1.4,2)
    else: c.f([(4,13),(15,9),(19,11),(9,15)],'tap',.4,2,False); c.l([(8,12.4),(15,10.4)],1,'lat2',3)
    return c.out()
def papel_voando():
    c=S(16,16); c.f([(2,5),(11,2),(14,11),(5,14)],'pap',.5,2,False); [c.l([(4.5+k,6.5+k*2.4),(10.5+k,4.5+k*2.4)],1,'dn',2) for k in(0,1,2)]; return c.out()
if __name__=='__main__':
    A=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets'); os.makedirs(f'{A}/texturas',exist_ok=True)
    for n,q in dict(escola_grandes=fila([escola(i) for i in range(ESCOLA)]),escola_miudezas=fila([miuda_escola(i) for i in range(MIUDAS)]),torre_grandes=fila([torre_(i) for i in range(TORRE)]),torre_miudezas=fila([miuda_torre(i) for i in range(MIUDAS)]),papel_voando=papel_voando()).items(): q.save(f'{A}/texturas/{n}.png')
