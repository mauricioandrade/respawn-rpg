"""Desenhos das conquistas, 24x24 cada, em assets/conquistas/.
Uso: python3 tools/conquistas.py [pasta de saida]"""
import os,sys
from inimigos_castelo import *
def coracao(c,r,b=0): return c.f([(12,21),(4,13),(3,8),(6,4),(10,5),(12,8),(14,5),(18,4),(21,8),(20,13)],r,b,7)
def bem_vindo(c):
    c.f([(17,3),(21,3),(21,7),(11,17),(8,14)],'st',.4,3,False); c.l([(5,12),(12,19)],3,'au',3); c.l([(8,16),(4,20)],3,'lea',2); c.e(4,20.5,2,2,'au',.8,2)
def diploma(c):
    c.f([(3,8),(19,4),(21,13),(5,18)],'pap',.4,5,False); c.l([(7,9.5),(16,7.4)],1.2,'lea',2); c.l([(8,13),(15,11.4)],1.2,'lea',2); c.f([(14,14),(20,14),(21,22),(17,19.4),(13,22)],'san',.3,3,False); c.e(17,14,3.6,3.6,'au',.6,3)
def refinaria(c):
    c.f([(4,6),(20,6),(20,21),(4,21)],'dem',.1,8,False); c.e(12,6,8,2.6,'dem',.9,3); [c.l([(4,y),(20,y)],1.2,'dem',0) for y in(11,16)]; c.f([(12,9),(16,15),(12,19),(8,15)],'coal',.4,4)
def espelho(c):
    c.e(12,9.5,8,8.4,'au',.3,4); c.flat(c.ell(12,9.5,5.6,6),'st',3); c.l([(9,11),(13,6)],1.4,'st',5); c.l([(12,13),(15,9)],1.2,'st',5); c.f([(10,18),(14,18),(15,23),(9,23)],'au',.2,3,False)
def problema_pessoal(c):
    c.f([(4,8),(19,7),(21,12),(19,18),(8,19),(4,15)],'dem',.4,7); [c.f([(x,5),(x+4,5),(x+4,13),(x,13)],'dem',.6,3) for x in(5,9.4,13.8)]; c.f([(4,13),(12,12),(13,16),(5,17)],'dem',1,3); c.f([(7,19),(18,18),(18,23),(7,23)],'ter',.6,3,False)
def pode_ir(c):
    c.f([(4,14),(5,7),(11,4),(17,7),(18,14)],'dem',.4,7); c.f([(12,12),(22,13),(23,17),(12,16)],'dem',.9,3); c.f([(4,13),(18,13),(17,17),(5,17)],'dem',-.5,3,False); c.f([(9,7),(14,7),(14,11),(9,11)],'cam',.6,2,False)
def ultima_conducao(c):
    c.f([(2,5),(22,5),(22,18),(2,18)],'cob',.3,7,False); [c.f([(x,7),(x+4,7),(x+4,12),(x,12)],'ama',.7,2,False) for x in(4,9.4,15)]; c.l([(2,14.6),(22,14.6)],1.6,'cam',4); [(c.e(x,19,2.8,2.8,'coal',.4,3),c.px(x,19,'st',5)) for x in(7,17)]
def fico_mais(c):
    c.l(curva4([(16,9),(22,10),(21,16),(16,17)]),2.4,'cam',2); c.f([(4,8),(17,8),(16,20),(5,20)],'cam',.4,6,False); c.flat(c.ell(10.5,8,6.4,2),'cafe',2); [c.l([(x,5),(x+1,3),(x,1)],1.2,'cam',4) for x in(8,12)]; c.f([(10.5,17.6),(7,14),(8.6,12),(10.5,13.4),(12.4,12),(14,14)],'san',.7,2,False)
def escala_completa(c):
    c.f([(3,5),(21,5),(21,21),(3,21)],'pap',.4,6,False); c.f([(3,4),(21,4),(21,9),(3,9)],'dem',.4,3,False); [c.l([(7+x*5,2),(7+x*5,6)],1.6,'st',3) for x in range(3)]; [c.flat(c.ell(7+x*5,11.6+y*3.4,1.5,1.3),'cob',3) for x in range(3) for y in range(3)]
def hora_extra(c):
    c.e(12,12,10,10,'ter',.6,6); c.flat(c.ell(12,12,7.6,7.6),'cam',4); c.l([(12,12),(12,6)],1.7,'coal',0); c.l([(12,12),(16.4,14)],1.7,'san',2); [c.px(x,y,'coal',1) for x,y in((12,5),(18.4,12),(5.4,12),(12,18.4))]
def nao_cutuque(c):
    c.f([(3,15),(5,8),(12,6),(19,9),(23,13),(21,18),(11,19)],'dem',.3,7); c.f([(6,9),(1,2),(11,6)],'bone',.6,3); c.f([(10,7),(9,1),(15,7)],'bone',.4,3); c.flat(c.ell(12,11,3,2),'ama',3); c.l([(12,9.6),(12,12.6)],1.2,'coal',0); c.px(21,13,'coal',0); [c.f([(x-1.4,16),(x+1.4,16),(x,20)],'bone',.8,1,False) for x in(13,17)]
def tres_contra_um(c):
    for p,h in(([(12,23),(8,17),(4,14),(5,8)],(6,7)),([(12,23),(16,17),(20,14),(18,8)],(19,7)),([(12,23),(12,16),(11,10),(12,5)],(13,5))): c.l(curva4(p),4,'esc',2); c.f([(h[0]-3.4,h[1]-2.4),(h[0]+1,h[1]-3.4),(h[0]+4.4,h[1]),(h[0]+3,h[1]+2.4),(h[0]-3,h[1]+2.4)],'esc',.8,3); c.px(h[0]+1,h[1]-1,'ama',4)
def fora_do_expediente(c):
    c.f([(3,20),(2,11),(6,4),(15,2),(21,8),(22,20)],'cza',.4,9); c.f([(4,6),(12,1),(20,5),(15,8),(11,6),(8,9)],'esc',.5,4); c.flat(c.poly([(6,11),(11,12),(10,14),(6,13)],False),'ama',4); c.flat(c.poly([(18,11),(13,12),(14,14),(18,13)],False),'ama',4); c.l([(7,18),(17,18)],1.8,'coal',0)
def peso_pesado(c):
    c.l([(5,12),(19,12)],3,'st',3); [c.f([(x,y),(x+3.6,y),(x+3.6,24-y),(x,24-y)],'coal',.8,3,False) for x,y in((3.4,4),(17,4),(.6,8),(19.8,8))]
def sem_farmacia(c):
    c.f([(9,3),(15,3),(15,9),(20,16),(18,21),(6,21),(4,16),(9,9)],'st',.4,6,False); c.f([(6,15),(18,15),(17,20),(7,20)],'dem',.5,4,False); c.f([(9,1),(15,1),(15,4),(9,4)],'lea',.3,2,False); c.l([(2,3),(22,21)],4,'coal',0); c.l([(2,3),(22,21)],2.2,'san',4)
def por_um_fio(c):
    coracao(c,'coal',.9); c.flat(c.poly([(8.6,17.4),(15.4,17.4),(12,20.4)],False),'san',3); c.l([(12,6),(9,10),(14,13),(11,17)],1.5,'coal',0)
def nem_encostou(c):
    c.f([(12,1),(21,4),(20,14),(12,23),(4,14),(3,4)],'cob',.4,7); c.l([(7,11),(11,15),(18,7)],2.6,'cam',4)
def piromaniaco(c): fogo(c,12,22,21,8,1,'brs')
def fujao(c):
    c.f([(8,4),(15,4),(15,13),(22,16),(22,20),(8,20)],'lea',.6,6,False); c.l([(8,20.6),(22,20.6)],2,'coal',2); c.l([(8,6),(15,6)],2,'ama',3); [c.f([(8,8+y*3.4),(1+y*1.6,6+y*3.6),(8,11+y*3)],'cam',.7,2,False) for y in range(3)]
def demitido(c):
    c.f([(4,2),(20,2),(20,22),(4,22)],'pap',.5,5,False); [c.l([(7,y),(17,y)],1.2,'coal',3) for y in(6,9,12)]; c.l([(6,19),(18,15)],4.4,'san',2); c.l([(8,18.4),(16,15.7)],1.3,'cam',4)
def conta_alheia(c):
    c.f([(2,3),(13,3),(13,17),(2,17)],'pap',-.1,4,False); c.f([(10,7),(22,7),(22,22),(10,22)],'pap',.6,5,False); [c.l([(12.6,y),(19.4,y)],1.2,'coal',3) for y in(15.4,18.6)]; c.e(16,11.2,2.4,2.4,'san',.6,3); [c.l([(4,y),(8,y)],1.2,'coal',3) for y in(7,10.4)]
def oito_riscados(c):
    c.f([(3,2),(21,2),(21,22),(3,22)],'pap',.5,6,False); [c.l([(5.4+x*7.6,6+y*4.2),(10.4+x*7.6,6+y*4.2)],1.5,'coal',3) for x in range(2) for y in range(4)]; c.l([(4.6,19.6),(19.4,4.4)],2,'san',3); c.l([(4.6,4.4),(19.4,19.6)],2,'san',3)
def fim_da_fila(c):
    [c.l([(3+x*3.6,21-x*3.2),(3+x*3.6,22)],3.2,'coal',4-x%3) for x in range(6)]; c.f([(5,12),(3,3),(8,7),(12,1),(16,7),(21,3),(19,12)],'au',.7,4,False); c.flat(c.ell(12,9,1.6,1.6),'san',3)
TODAS=[bem_vindo,diploma,refinaria,espelho,problema_pessoal,pode_ir,ultima_conducao,fico_mais,escala_completa,hora_extra,nao_cutuque,tres_contra_um,fora_do_expediente,peso_pesado,sem_farmacia,por_um_fio,nem_encostou,piromaniaco,fujao,demitido,conta_alheia,oito_riscados,fim_da_fila]
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','conquistas')
    os.makedirs(saida,exist_ok=True)
    for f in TODAS: c=S(24,24); c.g=(0,0,1); f(c); c.out().save(f'{saida}/{f.__name__}.png')
