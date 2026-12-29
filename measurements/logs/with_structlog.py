import structlog

from cursodeportes.posicion_lv95 import PosicionLV95
from cursodeportes.recorrido import Recorrido
from cursodeportes.red_senderos import RedSenderos
from cursodeportes.tramo import Tramo

logger = structlog.wrap_logger(
    structlog.PrintLogger(),
    processors=[
        structlog.processors.add_log_level,
        structlog.processors.TimeStamper(fmt="%Y-%m-%d %H:%M:%S", utc=False),
        structlog.dev.ConsoleRenderer(colors=False),
    ],
    wrapper_class=structlog.make_filtering_bound_logger("debug"),
).bind()

inicio = PosicionLV95(0, 0, 500)
tramo1 = Tramo((inicio, PosicionLV95(3, 4, 500)))
tramo2 = Tramo((PosicionLV95(3, 4, 500), PosicionLV95(6, 8, 520)))
tramo3 = Tramo((PosicionLV95(6, 8, 520), PosicionLV95(9, 12, 510)))

red = RedSenderos(frozenset(), frozenset({tramo1, tramo2, tramo3}))
logger.info("Network created")

for _ in range(1000):
    recorrido = Recorrido((tramo1, tramo2, tramo3), inicio)
    distance = red.distance_recorrido(recorrido)
    logger.debug(f"Distance of recorrido: {distance}")
    desnivel = red.desnivel_recorrido(recorrido)
    logger.debug(f"Elevation gain of recorrido: {desnivel}")