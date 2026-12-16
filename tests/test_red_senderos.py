import unittest

from cursodeportes.red_senderos import RedSenderos
from cursodeportes.tramo import Tramo
from cursodeportes.parada import Parada
from cursodeportes.posicion_lv95 import PosicionLV95
from cursodeportes.recorrido import Recorrido


class TestRedSenderos(unittest.TestCase):

    def setUp(self):
        self.inicio = PosicionLV95(0, 0, 500)
        self.tramo1 = Tramo((
            PosicionLV95(0, 0, 500),
            PosicionLV95(3, 4, 500)
        ))
        self.tramo2 = Tramo((
            PosicionLV95(3, 4, 500),
            PosicionLV95(6, 8, 520)
        ))
        self.tramo3 = Tramo((
            PosicionLV95(6, 8, 520),
            PosicionLV95(9, 12, 510)
        ))

        self.parada1 = Parada("Massongex", PosicionLV95(0, 0, 500))
        self.parada2 = Parada("Châtelat", PosicionLV95(9, 12, 510))

        self.red = RedSenderos(
            frozenset({self.parada1, self.parada2}),
            frozenset({self.tramo1, self.tramo2, self.tramo3})
        )

    def test_distance(self):
        recorrido = Recorrido((self.tramo1, self.tramo2, self.tramo3),
                              self.inicio)
        self.assertAlmostEqual(self.red.distance_recorrido(recorrido), 15)

    def test_elevation_gain(self):
        recorrido = Recorrido((self.tramo1, self.tramo2, self.tramo3),
                              self.inicio)
        self.assertAlmostEqual(self.red.desnivel_recorrido(recorrido), 20)

    def test_flat_route(self):
        recorrido = Recorrido((self.tramo1,), self.inicio)
        self.assertAlmostEqual(self.red.desnivel_recorrido(recorrido), 0)

    def test_elevation_gain_direction(self):
        recorrido = Recorrido((self.tramo3, self.tramo2, self.tramo1),
                              PosicionLV95(9, 12, 510))
        self.assertAlmostEqual(self.red.desnivel_recorrido(recorrido), 10)

    def test_one_tramo_uphill(self):
        recorrido = Recorrido((self.tramo2,), PosicionLV95(3, 4, 500))
        self.assertAlmostEqual(self.red.desnivel_recorrido(recorrido), 20)

    def test_one_tramo_downhill(self):
        recorrido = Recorrido((self.tramo2,), PosicionLV95(6, 8, 520))
        self.assertAlmostEqual(self.red.desnivel_recorrido(recorrido), 0)

    def test_start_not_at_an_end_of_the_first_tramo(self):
        recorrido = Recorrido((self.tramo1,), PosicionLV95(9, 12, 510))
        with self.assertRaises(ValueError):
            self.red.distance_recorrido(recorrido)

    def test_empty_route(self):
        recorrido = Recorrido((), self.inicio)
        with self.assertRaises(ValueError):
            self.red.distance_recorrido(recorrido)

    def test_connected_tramos(self):
        recorrido = Recorrido((self.tramo1, self.tramo2), self.inicio)
        self.assertAlmostEqual(self.red.distance_recorrido(recorrido), 10)

    def test_disconnected_tramos(self):
        recorrido = Recorrido((self.tramo1, self.tramo3), self.inicio)
        with self.assertRaises(ValueError):
            self.red.distance_recorrido(recorrido)

    def test_tramo_with_only_one_point(self):
        tramo = Tramo((PosicionLV95(0, 0, 500),))
        with self.assertRaises(ValueError):
            RedSenderos(frozenset(), frozenset({tramo}))

    def test_point_without_altitude(self):
        tramo = Tramo((
            PosicionLV95(9, 12, 510),
            PosicionLV95(12, 16)
        ))
        with self.assertRaises(ValueError):
            RedSenderos(frozenset(), frozenset({tramo}))

    def test_tramo_which_is_not_in_the_network(self):
        tramo_not_in_network = Tramo((
            PosicionLV95(3, 4, 500),
            PosicionLV95(10, 4, 505)
        ))
        recorrido = Recorrido((self.tramo1, tramo_not_in_network),
                              self.inicio)
        with self.assertRaises(ValueError):
            self.red.distance_recorrido(recorrido)

    def test_real_route_de_massongex(self):
        tramo_187402 = Tramo((
            PosicionLV95(2565469.71, 1121417.56, 399.86),
            PosicionLV95(2565483.6, 1121428.7, 399.35)
        ))
        tramo_187401 = Tramo((
            PosicionLV95(2565483.6, 1121428.7, 399.35),
            PosicionLV95(2565491.88, 1121435.38, 399.26),
            PosicionLV95(2565506.37, 1121447.05, 399.2),
            PosicionLV95(2565526.69, 1121463.79, 399.1),
            PosicionLV95(2565545.51, 1121479.41, 399.04)
        ))
        tramo_376520 = Tramo((
            PosicionLV95(2565545.51, 1121479.41, 399.04),
            PosicionLV95(2565561.5, 1121492.21, 398.99),
            PosicionLV95(2565569.6, 1121498.98, 399.05),
            PosicionLV95(2565575.05, 1121503.12, 399.09),
            PosicionLV95(2565580.32, 1121506.13, 399.13),
            PosicionLV95(2565590.3, 1121511.02, 399.3),
            PosicionLV95(2565605.16, 1121517.05, 399.6),
            PosicionLV95(2565612.84, 1121519.84, 399.73)
        ))
        red = RedSenderos(
            frozenset(),
            frozenset({tramo_187402, tramo_187401, tramo_376520})
        )
        recorrido = Recorrido((tramo_187402, tramo_187401, tramo_376520),
                              PosicionLV95(2565469.71, 1121417.56, 399.86))
        self.assertAlmostEqual(red.distance_recorrido(recorrido), 173.20,
                               delta=5)