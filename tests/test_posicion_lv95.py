import unittest

from cursodeportes.posicion_lv95 import PosicionLV95


class TestPosicionLV95(unittest.TestCase):

    def test_distance_to(self):
        point = PosicionLV95(0, 0, 500)
        other = PosicionLV95(3, 4, 500)
        self.assertAlmostEqual(point.distance_to(other), 5)

    def test_climb_uphill(self):
        point = PosicionLV95(0, 0, 500)
        other = PosicionLV95(0, 0, 520)
        self.assertAlmostEqual(point.climb_to(other), 20)

    def test_climb_downhill(self):
        point = PosicionLV95(0, 0, 520)
        other = PosicionLV95(0, 0, 500)
        self.assertAlmostEqual(point.climb_to(other), 0)

    def test_has_altitude(self):
        self.assertTrue(PosicionLV95(0, 0, 500).has_altitude())

    def test_has_no_altitude(self):
        self.assertFalse(PosicionLV95(0, 0).has_altitude())