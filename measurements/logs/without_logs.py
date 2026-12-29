from cursodeportes.posicion_lv95 import PosicionLV95
from cursodeportes.recorrido import Recorrido
from cursodeportes.red_senderos import RedSenderos
from cursodeportes.tramo import Tramo

inicio = PosicionLV95(0, 0, 500)
tramo1 = Tramo((inicio, PosicionLV95(3, 4, 500)))
tramo2 = Tramo((PosicionLV95(3, 4, 500), PosicionLV95(6, 8, 520)))
tramo3 = Tramo((PosicionLV95(6, 8, 520), PosicionLV95(9, 12, 510)))

red = RedSenderos(frozenset(), frozenset({tramo1, tramo2, tramo3}))

for _ in range(1000):
    recorrido = Recorrido((tramo1, tramo2, tramo3), inicio)
    distance = red.distance_recorrido(recorrido)
    desnivel = red.desnivel_recorrido(recorrido)