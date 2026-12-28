"""Pecas dos finais: o dragao fregues, a placa do posto, a pagina OK, a lata torta, a muda e a mesa do posto.
Uso: python3 tools/finais.py [pasta de saida, padrao assets/]"""
import sys
from castelo import *
R.update(drg=hexs('0c2a2a 14504a 1f8068 3cb488 7ce0a8 d0fcd0'),brt=hexs('5a2c10 9a5418 d88a28 f8c050 ffe890'))
def dragao(i):
    """dragao gordo e educado esperando a vez, olhando para a esquerda, 128x96 com o pe em 91"""
    c=S(128,96); y=i; f=c.f
    f([(84,82),(100,80),(114,70),(120,56),(126,60),(122,78),(108,90),(86,92)],'drg',-.2,6); f([(119,57),(124,46),(128,58)],'brt',.8,2)
    f([(74,40+y),(88,20+y),(108,8+y*2),(104,20+y*2),(116,22+y*2),(107,32+y),(114,40+y),(98,44+y),(86,54+y)],'brt',-.3,6); [c.l([(78,44+y),(a,b+y*2)],1.6,'drg',2) for a,b in((108,9),(114,23),(112,39))]
    f([(44,62+y),(52,44+y),(68,38+y),(86,46+y),(94,64+y),(92,82),(80,91),(52,91),(42,80)],'drg',.2,16); f([(44,64+y),(50,54+y),(62,54+y),(68,70+y),(64,88),(48,88)],'brt',.5,8); [c.l([(46,k+y),(66,k+y)],1,'brt',1) for k in(64,71,78)]
    for a in(50,78): f([(a-8,84),(a+8,84),(a+9,91),(a-12,91)],'drg',.6,4); [c.l([(a-10+k*4,91),(a-11+k*4,88)],1.4,'bone' if 'bone' in R else 'pap',4) for k in range(3)]
    f([(52,56+y),(40,42+y),(42,26+y),(56,22+y),(66,34+y),(68,50+y)],'drg',.4,9)
    f([(60,30+y),(54,14+y),(38,10+y),(26,18+y),(12,24+y),(8,34+y),(16,40+y),(32,40+y),(48,40+y)],'drg',.7,11); f([(10,34+y),(30,36+y),(44,38+y),(36,43+y),(16,41+y)],'brt',.6,3); c.px(12,28+y,'coal',0); c.px(13,28+y,'coal',0); c.l([(12,35+y),(30,37+y),(40,34+y)],1.2,'coal',0)
    f([(46,12+y),(52,-1+y),(56,13+y)],'pap',.5,3); f([(54,15+y),(64,5+y),(63,20+y)],'pap',.1,3); c.e(33,22+y,5,5.4,'lin',1.2,3); c.flat(c.ell(31,23+y,2,3),'coal',0); c.px(30,21+y,'lin',5 if len(R['lin'])>5 else 4); c.l([(27,15+y),(38,14+y)],2,'drg',1)
    [f([(a,b+y),(a+7,b-7+y),(a+9,b+4+y)],'brt',.7,2) for a,b in((60,22),(66,34),(76,40))]
    c.l([(56,60+y),(42,68+y)],6,'drg',3); f([(30,60+y),(44,60+y),(44,74+y),(30,74+y)],'crm',.6,2,False); c.l([(33,64+y),(41,64+y)],1,'lin',4); c.l([(33,68+y),(39,68+y)],1,'lin',4); return c.out()
def placa_fogo():
    """a regra do posto, em pe, 124x72"""
    a=Image.new('RGBA',(124,72)); d=ImageDraw.Draw(a); [d.rectangle([x,40,x+4,71],fill=esc('st',2),outline=esc('coal',0)) for x in(20,100)]; q=fundo(124,46,'lin',4); e=moldura(q,'crm',2); [txt(e,x,y,s,esc('crm',k)) for x,y,s,k in((8,5,'Proibido',2),(8,16,'soltar fogo',1),(8,29,'perto da bomba',2))]; a.paste(q,(0,0)); return a
def pagina_ok():
    """a primeira pagina que saiu limpa, emoldurada, 48x56"""
    a=fundo(48,56,'pap',4); d=moldura(a,'lat2',2); m=Image.new('L',(16,12)); e=ImageDraw.Draw(m); txt(e,2,1,'OK',255); m=m.resize((32,24),0); d.bitmap((9,16),m,fill=esc('coal',0)); return a
def lata_torta():
    """a lata torta de proposito, num pedestal, 32x56"""
    c=S(32,56); c.f([(4,30),(28,30),(28,36),(4,36)],'lat2',.8,3,False); c.f([(7,36),(25,36),(25,55),(7,55)],'mad',.4,4,False); c.f([(12,8),(23,11),(18,30),(7,27)],'crm',.6,4,False); c.l([(11,14),(21,17)],3,'lin',4); c.l([(12,8),(23,11)],1.8,'st',4); c.l([(7,27),(18,30)],1.8,'st',3); return c.out()
def muda():
    """muda de arvore recem-plantada, 32x40"""
    c=S(32,40); c.f([(3,40),(7,33),(16,31),(25,33),(29,40)],'mad',.2,3); c.l([(16,33),(16,14)],2,'mad',3); c.l([(16,24),(9,18)],1.4,'mad',3); [c.e(x,y,r,r*.8,'drg',.5,3) for x,y,r in((16,9,7),(8,16,5),(23,16,5))]; c.l([(24,33),(24,12)],1,'pap',2); return c.out()
def mesa_posto():
    """a mesa comprida do posto, com o radio, dez copos e o que sobrou do lanche, 192x56"""
    c=S(192,56); c.f([(2,20),(190,20),(190,28),(2,28)],'lin',.8,3,False); c.l([(2,28),(190,28)],2.4,'crm',2)
    for x in(18,96,174): c.l([(x,28),(x,54)],4,'st',2); c.l([(x-9,54),(x+9,54)],3,'st',1)
    for k in range(10): x=10+k*18.6+(k>4)*4; c.f([(x,11),(x+6,11),(x+5.4,20),(x+.6,20)],('ama','lava','alm')[k%3],1,2,False); c.l([(x,11),(x+6,11)],1.4,'lin',4)
    for x in(22,60,132,168): c.e(x,19,7,2.4,'pap',.8,2); c.e(x,16.4,4.6,2.8,'mad',1.4,2)
    c.f([(84,5),(108,5),(108,20),(84,20)],'mad',.7,3,False); c.f([(86,7),(96,7),(96,18),(86,18)],'coal',.4,1,False); c.f([(98,7),(106,7),(106,11),(98,11)],'ama',1.6,1,False); c.e(102,15,2,2,'lat2',.8,1); c.l([(105,5),(111,-2)],1.2,'st',4); return c.out()
def relogio_1801():
    """o relogio do posto depois do expediente, 56x28"""
    a=fundo(56,28,'coal',0); d=moldura(a,'st',2); m=Image.new('L',(60,12)); txt(ImageDraw.Draw(m),0,0,'18:01',255); b=m.getbbox(); m=m.crop(b); d.bitmap(((56-m.width)//2,(28-m.height)//2),m,fill=(120,255,150,255)); return a
ONDE={'dragao':'npcs'}
PECAS={'dragao':lambda:fila([dragao(i) for i in(0,1)]),'placa_fogo':placa_fogo,'pagina_ok':pagina_ok,'lata_torta':lata_torta,'muda':muda,'mesa_posto':mesa_posto,'relogio_1801':relogio_1801}
if __name__=='__main__':
    A=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    for n in sys.argv[2:] or PECAS: PECAS[n]().save(f'{A}/{ONDE.get(n,"texturas")}/{n}.png')
