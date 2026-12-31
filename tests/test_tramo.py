import unittest

from cursodeportes.posicion_lv95 import PosicionLV95
from cursodeportes.tramo import Tramo


class TestTramo(unittest.TestCase):

    def setUp(self):
        self.a = PosicionLV95(0, 0, 500)
        self.b = PosicionLV95(3, 4, 510)
        self.c = PosicionLV95(6, 8, 520)
        self.tramo = Tramo((self.a, self.b, self.c))

    def test_points_in_order_from_the_first_point(self):
        self.assertEqual(self.tramo.points_from(self.a),
                         [self.a, self.b, self.c])

    def test_points_reversed_from_the_last_point(self):
        self.assertEqual(self.tramo.points_from(self.c),
                         [self.c, self.b, self.a])

    def test_refuses_to_start_from_the_middle_point(self):
        with self.assertRaises(ValueError):
            self.tramo.points_from(self.b)

    def test_refuses_to_start_from_a_point_outside(self):
        with self.assertRaises(ValueError):
            self.tramo.points_from(PosicionLV95(100, 100, 500))

    def test_usable_tramo(self):
        self.assertTrue(self.tramo.is_usable())

    def test_tramo_with_only_one_point_is_not_usable(self):
        self.assertFalse(Tramo((self.a,)).is_usable())

    def test_tramo_with_a_point_without_altitude_is_not_usable(self):
        tramo = Tramo((self.a, PosicionLV95(3, 4)))
        self.assertFalse(tramo.is_usable())