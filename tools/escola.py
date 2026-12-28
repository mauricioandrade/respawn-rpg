"""Vila do Recreio e Academia Abandonada (regiao 2): chaos das salas, placas, armarios, quadros e o retrato da Diretora.
Uso: python3 tools/escola.py [pasta de saida, padrao assets/]"""
import sys
from impressora_e_academia import *
from regiao1 import chao, H as CH, W as CW
import diretora_retrato as dr
CHAOS={
 '2a':dict(seed=41,trilha=lambda x:1.6+.8*np.sin(x*.22),pedra=[(9,-1,6,3.6)],amarelinha=(-11,3.4)),
 '2b':dict(seed=42,trilha=lambda x:1.4+.3*np.sin(x*.3),pedra=[(0,.4,12.4,6)],amarelinha=(-9,3.2),margem=-9)}
DENTRO={'2c':('taco',43,-7.0,.9),'2d':('taco',44,-8.0,1.1),'2e':('taco',45,-7.0,1.5),'2f':('azulejo',46,-8.0,.9),'2g':('taco',47,-8.0,1.9),'2h':('taco',48,-8.0,1.3),'2i':('azulejo',49,-8.0,1.2),'2j':('taco',50,-8.0,1.6)}
def piso(tex,seed,fundo_z,mato):
    """piso de sala por dentro, com buracos por onde o mato voltou; mato maior = menos buracos"""
    from scenes import grass,dirt
    t=np.asarray(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','texturas',tex+'.png')).convert('RGB')); b=np.tile(t,(CH//32+1,CW//32+1,1))[:CH,:CW].astype(float)
    rng=np.random.default_rng(seed); u=nd.gaussian_filter(rng.random((CH,CW)),22); u=(u-u.mean())/u.std(); f=nd.gaussian_filter(rng.random((CH,CW)),4); f=(f-f.mean())/f.std()
    b*=(1+np.round(u*2)/2*.09)[...,None]; Z=np.mgrid[:CH,:CW][0]/16-12
    G=np.tile(np.asarray(grass(1).convert('RGB')),(CH//32+1,CW//32+1,1))[:CH,:CW]; D=np.tile(np.asarray(dirt(1).convert('RGB')),(CH//32+1,CW//32+1,1))[:CH,:CW]
    for m,q in((u+f*.16>mato+.35,D),(u+f*.16>mato+.6,G)):
        b[m]=q[m]; e=m&~nd.binary_erosion(m,iterations=2,border_value=1); b[e]*=.62
    return Image.fromarray(b.clip(0,255).astype(np.uint8))
def letras_altas(t):
    """como letras, com 2 px a mais em cima para o acento nao ser cortado; uma por vez, senao "fi" vira um simbolo so"""
    im=Image.new('1',(len(t)*8,10)); d=ImageDraw.Draw(im)
    for i,l in enumerate(t): d.text((i*8,2),l,font=F,fill=1)
    return np.asarray(im).astype(bool)
def placa(texto,r='wood',cor='au',w=None):
    """placa de porta com o nome da sala"""
    w=w or len(texto)*8+14; a=fundo(w,20,r,1); d=moldura(a,r,0); d.rectangle([1,1,w-2,18],outline=esc(r,3)); q=np.asarray(a).copy(); m=letras_altas(texto); x=(w-len(texto)*8)//2; cola3(q,m,x+1,5,esc(r,0)); cola3(q,m,x,4,R[cor][4]); return Image.fromarray(q)
def faixa():
    """faixa de boas-vindas que ninguem tirou, 176x24, rasgada numa ponta"""
    a=fundo(176,24,'lin',3).convert('RGBA'); d=ImageDraw.Draw(a); d.rectangle([0,0,175,2],fill=esc('refA',2)); d.rectangle([0,21,175,23],fill=esc('refA',2)); d.fontmode='1'; d.text((9,8),'Bem-vindo, aluno novo',font=F,fill=esc('dn',1))
    q=np.asarray(a).copy()
    for x in range(168,176): q[max(0,20-(x-168)*3+(x%3)*2):,x]=0
    return Image.fromarray(q)
def armario(i):
    """armario de corredor, 40x56: 0 fechado, 1 com adesivos, 2 arrombado"""
    c=S(40,56); r='esc2'; c.f([(1,1),(39,1),(39,55),(1,55)],r,.1,3,False); c.f([(4,4),(36,4),(36,52),(4,52)],r,.6,3,False)
    for y in(9,12,15): c.l([(12,y),(28,y)],1.4,r,1)
    c.f([(28,28),(32,28),(32,34),(28,34)],'st',.8,2,False)
    if i==1: c.e(13,25,4,4,'au',.8); c.f([(17,36),(26,34),(27,41),(18,43)],'coral',.5,2,False); c.l([(10,46),(15,42),(19,46)],1.4,'lima',4)
    if i==2: c.flat(c.poly([(8,6),(30,8),(28,50),(8,51)],False),'coal',0); c.f([(30,7),(38,3),(38,54),(29,50)],r,-.8,3,False); c.f([(10,40),(24,38),(25,49),(10,50)],'mol2',.2,2,False); c.l([(10,32),(27,32)],1.6,r,0)
    return c.out()
def porta(i):
    """porta dupla de escola, 64x72: 0 inteira com corrente, 1 aberta para o escuro"""
    c=S(64,72); c.f([(0,0),(64,0),(64,72),(0,72)],'wood',-.6,3,False)
    if i: c.flat(c.poly([(5,5),(59,5),(59,72),(5,72)],False),'coal',0); return c.out()
    for x in(5,33):
        c.f([(x,5),(x+26,5),(x+26,72),(x,72)],'wood',.7,3,False); c.f([(x+5,10),(x+21,10),(x+21,30),(x+5,30)],'coal',.4,2,False); c.l([(x+7,28),(x+17,12)],1.6,'coal',3); c.f([(x+5,38),(x+21,38),(x+21,64),(x+5,64)],'wood',0,2,False)
    for x in(29,35): c.e(x,40,1.8,1.8,'au',.8)
    for k in range(9): c.e(16+k*4,46+3*math.sin(k*.42),2.6,1.8,'st',.5 if k%2 else 1.1,2)
    c.f([(28,48),(37,48),(37,56),(28,56)],'au',.4,3,False); c.px(32,52,'coal',0); c.px(32,53,'coal',0); return c.out()
def quadro_diretora():
    """retrato oficial, 48x56"""
    a=fundo(48,56,'au',1); d=moldura(a,'au',0); d.rectangle([2,2,45,53],outline=esc('au',4)); d.rectangle([4,4,43,51],fill=esc('rox',1)); b=dr.diretora(0).crop((33,3,71,48)); a=a.convert('RGBA'); a.alpha_composite(b,(5,6)); return a
def cardapio():
    """72x56, giz sobre lousa"""
    a=fundo(72,56,'lou',1); d=moldura(a,'wood',2); d.rectangle([1,1,70,54],outline=esc('wood',3)); k=esc('giz',2)
    for y,t in((7,'Seg sopa'),(18,'Ter sopa'),(29,'Qua sopa'),(40,'Sex ????')): txt(d,4,y,t,k)
    return a
def trofeus():
    """estante com tres trofeus e um lugar vazio, 80x48"""
    c=S(80,48); c.f([(0,40),(80,40),(80,47),(0,47)],'wood',.6,2,False)
    for x,k in((12,1.),(32,.75),(68,.85)):
        c.f([(x-6*k,40),(x-6*k,36),(x+6*k,36),(x+6*k,40)],'wood',-.4,2,False); c.limb((x,36),(x,28),1.6,1.6,'au',.2); c.f([(x-8*k,40-30*k),(x+8*k,40-30*k),(x+6*k,40-17*k),(x,29),(x-6*k,40-17*k)],'au',.5,5)
        for s in(-1,1): c.l([(x+s*7*k,40-28*k),(x+s*11*k,40-26*k),(x+s*7*k,40-18*k)],1.6,'au',2)
    return c.out()
def mapa():
    """mapa-mundi do outro mundo, 96x56"""
    a=fundo(96,56,'pap',3); d=moldura(a,'wood',1); rng=np.random.default_rng(5); n=nd.gaussian_filter(rng.random((52,92)),6); n=(n-n.mean())/n.std(); q=np.asarray(a).copy(); m=np.zeros((56,96),bool); m[2:54,2:94]=n>.2; q[m]=esc('lou',3); e=m&~nd.binary_erosion(m); q[e]=esc('lou',1); a=Image.fromarray(q); d=ImageDraw.Draw(a); d.line([(20,40),(34,33),(47,36),(60,24),(78,16)],fill=esc('refA',2)); d.line([(75,13),(81,19)],fill=esc('refA',1)); d.line([(81,13),(75,19)],fill=esc('refA',1)); return a
def estante_livros(i):
    """estante alta com livros, 48x72: 0 cheia, 1 com falhas e um livro deitado"""
    c=S(48,72); c.f([(0,0),(48,0),(48,72),(0,72)],'wood',.5,3); c.f([(3,3),(45,3),(45,69),(3,69)],'coal',-.3,2,False); rng=np.random.default_rng(60+i)
    for y in(20,37,54,69):
        x=4
        while x<42:
            w=int(rng.integers(3,6)); h=int(rng.integers(9,14))
            if i and rng.random()<.35: x+=w+2; continue
            c.f([(x,y-h),(x+w-1,y-h),(x+w-1,y),(x,y)],('crm','lou','esc2','au','lin')[int(rng.integers(0,5))],.5,3,False); x+=w
        c.f([(2,y),(46,y),(46,y+2),(2,y+2)],'wood',.8,3,False)
    if i: c.f([(10,51),(24,51),(24,54),(10,54)],'crm',.9,3,False)
    return c.out()
def livro_voador(i):
    """livro aberto batendo as capas como asas, 32x24"""
    c=S(32,24); a=(-6,-2,4,-2)[i]
    for s in(-1,1): c.f([(16,12),(16+s*13,12+a),(16+s*13,18+a),(16,18)],'crm',.5,3); c.f([(16,10),(16+s*11,10+a),(16+s*11,16+a),(16,16)],'pap',.7,4,False)
    c.l([(16,10),(16,18)],1,'wood',2); return c.out()
def livro_aberto():
    """livro enorme num pedestal, com letras que brilham, 56x64"""
    c=S(56,64); c.f([(22,30),(34,30),(37,60),(19,60)],'wood',.5,3); c.f([(14,58),(42,58),(42,63),(14,63)],'wood',.8,3)
    for s in(-1,1): c.f([(28,16),(28+s*25,10),(28+s*25,28),(28,34)],'crm',.4,3); c.f([(28,13),(28+s*23,8),(28+s*23,25),(28,31)],'pap',.8,4,False)
    for s in(-1,1):
        for k in range(4): c.l([(28+s*4,15.5+k*4),(28+s*20,12+k*4)],1.2,'lou',3)
    return c.out()
def esqueleto_aula():
    """esqueleto de anatomia num suporte com rodinhas, de jaleco e sem cara de inimigo, 40x80"""
    c=S(40,80); c.l([(31,4),(31,74)],1.8,'st',2); c.l([(20,5),(31,4)],1.6,'st',2); c.l([(12,76),(36,76)],2.2,'st',2)
    for x in(13,35): c.e(x,78,2,1.6,'coal',1)
    c.e(20,14,6.4,7,'pap',.8); c.f([(16,18),(24,18),(23,23),(17,23)],'pap',.6,3,False)
    for x in(17,23): c.e(x,14,1.7,2,'coal',0)
    for x in(18,20,22): c.px(x,20,'coal',0)
    c.l([(20,24),(20,46)],2.2,'pap',3)
    for k in range(4): c.l([(13+k*.6,28+k*4),(20,27+k*4),(27-k*.6,28+k*4)],1.7,'pap',3)
    c.f([(14,45),(26,45),(23,50),(17,50)],'pap',.6,3)
    for s in(-1,1): c.l([(20+s*7,27),(20+s*9,38),(20+s*8,49)],1.9,'pap',2); c.l([(20+s*4,49),(20+s*4,61),(20+s*4,72)],2.2,'pap',2); c.l([(20+s*4,72),(20+s*7,73)],2,'pap',2)
    return c.out()
def bancada_quimica():
    """bico aceso, erlenmeyer e tubos de ensaio num suporte, 72x48"""
    c=S(72,48); c.f([(8,40),(20,40),(20,44),(8,44)],'st',.5,3); c.l([(14,40),(14,30)],2.6,'st',3); c.f([(11,29),(14,18),(17,29)],'au',1,4,False); c.f([(12.6,29),(14,23),(15.4,29)],'lou',.9,3,False)
    c.f([(33,10),(39,10),(39,22),(48,42),(24,42),(33,22)],'st',.7,3); c.f([(31,30),(41,30),(46,41),(26,41)],'esc2',.9,4,False); c.f([(32,8),(40,8),(40,11),(32,11)],'st',1,3)
    for k,r in enumerate(('crm','au','lou')): c.f([(54+k*5,18),(57+k*5,18),(57+k*5,38),(54+k*5,38)],'st',.8,3); c.f([(54+k*5,26+k*2),(57+k*5,26+k*2),(57+k*5,38),(54+k*5,38)],r,.8,3,False)
    c.f([(51,30),(70,30),(70,33),(51,33)],'wood',.7,3); c.f([(51,40),(70,40),(70,44),(51,44)],'wood',.7,3); return c.out()
def placar():
    """placar da quadra parado no empate, 96x48"""
    a=fundo(96,48,'coal',1); d=moldura(a,'wood',2); txt(d,8,5,'CASA',esc('giz',2)); txt(d,58,5,'FORA',esc('giz',2))
    for x,n in((14,'7'),(68,'7')): d.rectangle([x-6,18,x+14,40],fill=esc('coal',0),outline=esc('st',1)); txt(d,x+1,24,n,esc('crm',3))
    d.rectangle([45,22,50,26],fill=esc('au',3)); d.rectangle([45,32,50,36],fill=esc('au',3)); return a
def prancheta():
    """quadro de jogadas com setas de giz e um boneco sorrindo, 80x64"""
    c=S(80,64)
    for x in(12,66): c.l([(x,50),(x-4 if x<40 else x+4,63)],3,'wood',2)
    c.f([(2,2),(78,2),(78,52),(2,52)],'wood',.7,3); c.f([(6,6),(74,6),(74,48),(6,48)],'lou',.1,2,False)
    c.l([(40,6),(40,48)],1,'giz',1); c.l([(12,38),(22,26),(34,30)],1.4,'au',3); c.l([(34,30),(30,26)],1.4,'au',3); c.l([(34,30),(29,33)],1.4,'au',3); c.l([(48,14),(58,24),(68,20)],1.4,'crm',3)
    for x,y in((14,14),(26,40),(60,38)): c.l([(x-3,y-3),(x+3,y+3)],1.4,'giz',2); c.l([(x-3,y+3),(x+3,y-3)],1.4,'giz',2)
    for x,y in((22,16),(52,30),(66,30)): c.e(x,y,3.4,3.4,'giz',1); c.e(x,y,2,2,'lou',.1)
    return c.out()
def bola():
    """bola de queimada gasta, 16x16"""
    c=S(16,16); c.e(8,8,7,7,'crm',.8); c.l([(2,6),(8,9),(14,6)],1,'pap',2); c.l([(8,1),(8,15)],1,'pap',2); return c.out()
def cesta():
    """tabela de basquete com a rede rasgada, 56x56"""
    c=S(56,56); c.f([(2,2),(54,2),(54,36),(2,36)],'pap',.7,3); c.f([(19,14),(37,14),(37,29),(19,29)],'crm',.6,3,False); c.f([(21,16),(35,16),(35,27),(21,27)],'pap',.7,3,False)
    c.l([(17,33),(39,33)],2.4,'crm',3)
    for a,b in((18,22),(23,24),(28,29),(33,32)): c.l([(a,34),(b,48-(a%4)*3)],1,'giz',2)
    return c.out()
def silencio():
    """cartaz de silencio da biblioteca"""
    a=fundo(88,40,'pap',3); d=moldura(a,'crm',1); txt(d,8,9,'Silêncio!',esc('crm',1)); txt(d,20,23,'agora!',esc('coal',2)); return a
R.update(esc2=hexs('10302f 1d5350 2f7f74 4fa898 86cfba c2ecd8'),mol2=hexs('4a1410 8a2418 c4401f e8702f ffb05a'))
if 'giz' not in R: R['giz']=hexs('8fa89c c8dccc f4fff4')
if 'pap' not in R: R['pap']=hexs('7a6a58 b09c80 d8c8a6 f1e6cb fffbee')
if __name__=='__main__':
    A=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    for d in('retratos','texturas'): os.makedirs(f'{A}/{d}',exist_ok=True)
    for n,k in CHAOS.items(): chao(**k).save(f'{A}/texturas/chao_{n}.png')
    for n,k in DENTRO.items(): piso(*k).save(f'{A}/texturas/chao_{n}.png')
    T=dict(placa_vila=placa('Vila do Recreio'),placa_escola=placa('Academia do Saber',cor='crm'),placa_biblioteca=placa('Biblioteca',w=96),placa_laboratorio=placa('Laboratório',w=102),placa_quadra=placa('Quadra',w=96),placa_diretoria=placa('Diretoria','coal','crm',96),faixa_escola=faixa(),
     armario=fila([armario(i) for i in range(3)]),porta_escola=fila([porta(i) for i in(0,1)]),retrato_oficial=quadro_diretora(),cardapio=cardapio(),trofeus=trofeus(),mapa=mapa(),
     estante_livros=fila([estante_livros(i) for i in(0,1)]),livro_voador=fila([livro_voador(i) for i in range(4)]),livro_aberto=livro_aberto(),esqueleto_aula=esqueleto_aula(),bancada_quimica=bancada_quimica(),placar=placar(),prancheta=prancheta(),bola=bola(),cesta=cesta(),cartaz_silencio=silencio())
    for n,q in T.items(): q.save(f'{A}/texturas/{n}.png')
    k=2.3; dr.diretora(0,(96,96),(46-54*k,46-26*k,k)).save(f'{A}/retratos/diretora.png')
