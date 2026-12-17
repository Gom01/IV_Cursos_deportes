import unittest

from cursodeportes.posicion_lv95 import PosicionLV95


class TestPosicionLV95(unittest.TestCase):

    def test_distance_between_two_points(self):
        point = PosicionLV95(0, 0, 500)
        other = PosicionLV95(3, 4, 500)
        self.assertAlmostEqual(point.distance_to(other), 5)

    def test_elevation_gain_to_a_higher_point(self):
        point = PosicionLV95(0, 0, 500)
        other = PosicionLV95(0, 0, 520)
        self.assertAlmostEqual(point.elevation_gain_to(other), 20)

    def test_elevation_gain_to_a_lower_point(self):
        point = PosicionLV95(0, 0, 520)
        other = PosicionLV95(0, 0, 500)
        self.assertAlmostEqual(point.elevation_gain_to(other), 0)

    def test_point_with_altitude(self):
        self.assertTrue(PosicionLV95(0, 0, 500).has_altitude())

    def test_point_without_altitude(self):
        self.assertFalse(PosicionLV95(0, 0).has_altitude())