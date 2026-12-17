import unittest

from cursodeportes.posicion_lv95 import PosicionLV95
from cursodeportes.recorrido import Recorrido
from cursodeportes.tramo import Tramo


class TestRecorrido(unittest.TestCase):

    def setUp(self):
        self.a = PosicionLV95(0, 0, 500)
        self.b = PosicionLV95(3, 4, 500)
        self.c = PosicionLV95(6, 8, 520)
        self.tramo1 = Tramo((self.a, self.b))
        self.tramo2 = Tramo((self.b, self.c))
        self.tramo3 = Tramo((self.c, PosicionLV95(9, 12, 510)))

    def test_points_in_order_from_the_start(self):
        recorrido = Recorrido((self.tramo1, self.tramo2), self.a)
        self.assertEqual(recorrido.points(), [self.a, self.b, self.c])

    def test_points_reversed_from_the_end(self):
        recorrido = Recorrido((self.tramo2, self.tramo1), self.c)
        self.assertEqual(recorrido.points(), [self.c, self.b, self.a])

    def test_refuses_empty_recorrido(self):
        recorrido = Recorrido((), self.a)
        with self.assertRaises(ValueError):
            recorrido.points()

    def test_uses_only_tramos_of_the_list(self):
        recorrido = Recorrido((self.tramo1, self.tramo2), self.a)
        self.assertTrue(recorrido.uses_only(
            frozenset({self.tramo1, self.tramo2})))

    def test_uses_a_tramo_outside_the_list(self):
        recorrido = Recorrido((self.tramo1, self.tramo2), self.a)
        self.assertFalse(recorrido.uses_only(frozenset({self.tramo1})))

    def test_refuses_disconnected_tramos(self):
        recorrido = Recorrido((self.tramo1, self.tramo3), self.a)
        with self.assertRaises(ValueError):
            recorrido.points()

    def test_refuses_start_not_at_an_end_of_the_first_tramo(self):
        recorrido = Recorrido((self.tramo1,), self.c)
        with self.assertRaises(ValueError):
            recorrido.points()