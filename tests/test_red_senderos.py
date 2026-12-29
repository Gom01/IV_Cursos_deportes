import logging
import unittest

from cursodeportes.red_senderos import RedSenderos
from cursodeportes.tramo import Tramo
from cursodeportes.parada import Parada
from cursodeportes.posicion_lv95 import PosicionLV95
from cursodeportes.recorrido import Recorrido


class TestRedSenderos(unittest.TestCase):
    logger = logging.getLogger("test_red_senderos")
    logger.addHandler(logging.NullHandler())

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
            frozenset({self.tramo1, self.tramo2, self.tramo3}),
            self.logger
        )

    def test_value_of_distance_of_recorrido(self):
        recorrido = Recorrido((self.tramo1, self.tramo2, self.tramo3),
                              self.inicio)
        self.assertAlmostEqual(self.red.distance_recorrido(recorrido), 15)

    def test_value_of_elevation_gain_of_recorrido(self):
        recorrido = Recorrido((self.tramo1, self.tramo2, self.tramo3),
                              self.inicio)
        self.assertAlmostEqual(self.red.desnivel_recorrido(recorrido), 20)

    def test_value_of_elevation_gain_of_recorrido_in_reverse(self):
        recorrido = Recorrido((self.tramo3, self.tramo2, self.tramo1),
                              PosicionLV95(9, 12, 510))
        self.assertAlmostEqual(self.red.desnivel_recorrido(recorrido), 10)

    def test_value_of_elevation_gain_of_flat_recorrido(self):
        recorrido = Recorrido((self.tramo1,), self.inicio)
        self.assertAlmostEqual(self.red.desnivel_recorrido(recorrido), 0)

    def test_elevation_gain_of_one_tramo_from_the_bottom(self):
        recorrido = Recorrido((self.tramo2,), PosicionLV95(3, 4, 500))
        self.assertAlmostEqual(self.red.desnivel_recorrido(recorrido), 20)

    def test_elevation_gain_of_one_tramo_from_the_top(self):
        recorrido = Recorrido((self.tramo2,), PosicionLV95(6, 8, 520))
        self.assertAlmostEqual(self.red.desnivel_recorrido(recorrido), 0)

    def test_network_refuses_tramo_with_only_one_point(self):
        tramo = Tramo((PosicionLV95(0, 0, 500),))
        with self.assertRaises(ValueError):
            RedSenderos(frozenset(), frozenset({tramo}), self.logger)

    def test_network_refuses_tramo_with_a_point_without_altitude(self):
        tramo = Tramo((
            PosicionLV95(9, 12, 510),
            PosicionLV95(12, 16)
        ))
        with self.assertRaises(ValueError):
            RedSenderos(frozenset(), frozenset({tramo}), self.logger)

    def test_network_refuses_tramo_which_is_not_in_the_network(self):
        tramo_not_in_network = Tramo((
            PosicionLV95(3, 4, 500),
            PosicionLV95(10, 4, 505)
        ))
        recorrido = Recorrido((self.tramo1, tramo_not_in_network),
                              self.inicio)
        with self.assertRaises(ValueError):
            self.red.distance_recorrido(recorrido)

    def _real_path_with_two_tramos_swisstopo(self):
        tramo_200638 = Tramo((
            PosicionLV95(2564494.69, 1121017.63, 590.99),
            PosicionLV95(2564487.91, 1121025.43, 589.0),
            PosicionLV95(2564479.5, 1121036.3, 587.2),
            PosicionLV95(2564472.14, 1121047.41, 584.8),
            PosicionLV95(2564465.93, 1121058.82, 582.61),
            PosicionLV95(2564454.43, 1121076.95, 579.44),
            PosicionLV95(2564444.44, 1121090.14, 575.81),
            PosicionLV95(2564434.41, 1121104.51, 573.8),
            PosicionLV95(2564429.33, 1121109.28, 573.29),
            PosicionLV95(2564425.04, 1121111.5, 572.84)
        ))
        tramo_374256 = Tramo((
            PosicionLV95(2564367.63, 1120909.82, 643.06),
            PosicionLV95(2564370.55, 1120916.45, 642.65),
            PosicionLV95(2564371.66, 1120921.21, 642.74),
            PosicionLV95(2564371.82, 1120926.13, 643.27),
            PosicionLV95(2564370.31, 1120934.71, 644.42),
            PosicionLV95(2564368.16, 1120945.34, 645.54),
            PosicionLV95(2564367.21, 1120949.71, 646.12),
            PosicionLV95(2564367.45, 1120952.72, 646.71),
            PosicionLV95(2564368.48, 1120956.69, 647.24),
            PosicionLV95(2564369.28, 1120961.69, 646.15),
            PosicionLV95(2564369.12, 1120974.95, 643.43),
            PosicionLV95(2564369.04, 1120979.47, 642.77),
            PosicionLV95(2564370.07, 1120982.65, 641.7),
            PosicionLV95(2564371.5, 1120983.6, 640.62),
            PosicionLV95(2564373.16, 1120982.65, 640.36),
            PosicionLV95(2564378.17, 1120979.0, 639.82),
            PosicionLV95(2564382.21, 1120975.27, 639.13),
            PosicionLV95(2564388.56, 1120972.73, 638.01),
            PosicionLV95(2564391.82, 1120970.35, 637.79),
            PosicionLV95(2564394.83, 1120967.73, 637.05),
            PosicionLV95(2564400.47, 1120966.85, 635.1),
            PosicionLV95(2564405.71, 1120963.76, 634.03),
            PosicionLV95(2564410.87, 1120961.77, 632.47),
            PosicionLV95(2564420.55, 1120960.34, 630.15),
            PosicionLV95(2564428.89, 1120962.25, 628.83),
            PosicionLV95(2564437.38, 1120966.77, 627.15),
            PosicionLV95(2564441.43, 1120969.0, 626.71),
            PosicionLV95(2564446.43, 1120969.08, 626.33),
            PosicionLV95(2564454.29, 1120967.01, 624.92),
            PosicionLV95(2564461.43, 1120965.82, 622.87),
            PosicionLV95(2564471.68, 1120960.91, 619.75),
            PosicionLV95(2564474.02, 1120958.46, 619.73),
            PosicionLV95(2564478.37, 1120956.59, 619.13),
            PosicionLV95(2564482.74, 1120953.9, 618.34),
            PosicionLV95(2564486.11, 1120952.09, 616.94),
            PosicionLV95(2564490.17, 1120947.69, 615.94),
            PosicionLV95(2564497.73, 1120942.23, 614.94),
            PosicionLV95(2564504.98, 1120939.66, 613.15),
            PosicionLV95(2564505.91, 1120939.97, 612.55),
            PosicionLV95(2564504.93, 1120948.41, 609.09),
            PosicionLV95(2564502.81, 1120958.34, 606.3),
            PosicionLV95(2564501.22, 1120969.58, 603.19),
            PosicionLV95(2564500.56, 1120980.03, 600.42),
            PosicionLV95(2564497.52, 1120989.82, 598.41),
            PosicionLV95(2564496.86, 1120999.21, 596.7),
            PosicionLV95(2564497.78, 1121003.05, 595.43),
            PosicionLV95(2564494.21, 1121009.14, 593.83),
            PosicionLV95(2564493.42, 1121013.1, 592.47),
            PosicionLV95(2564493.29, 1121016.68, 590.85),
            PosicionLV95(2564494.69, 1121017.63, 590.99)
        ))
        red = RedSenderos(
            frozenset(),
            frozenset({tramo_200638, tramo_374256}),
            self.logger
        )
        recorrido = Recorrido((tramo_200638, tramo_374256),
                              PosicionLV95(2564425.04, 1121111.5, 572.84))
        return red, recorrido

    def test_real_distance_is_matching_with_map_geo_admin(self):
        red, recorrido = self._real_path_with_two_tramos_swisstopo()
        self.assertAlmostEqual(red.distance_recorrido(recorrido),
                               421.60, delta=5)

    def test_real_desnivel_is_matching_with_map_geo_admin(self):
        red, recorrido = self._real_path_with_two_tramos_swisstopo()
        self.assertAlmostEqual(red.desnivel_recorrido(recorrido),
                               78.90, delta=5)

    def test_refused_tramo_is_logged_as_error(self):
        tramo = Tramo((self.inicio,))
        with (self.assertLogs(self.logger) as logs,
              self.assertRaises(ValueError)):
            RedSenderos(frozenset(), frozenset({tramo}), self.logger)
        self.assertEqual(logs.output, [
            f"ERROR:test_red_senderos:Refused tramo: {tramo}"])

    def test_refused_recorrido_is_logged_as_error(self):
        other_tramo = Tramo((self.inicio, PosicionLV95(10, 4, 505)))
        recorrido = Recorrido((other_tramo,), self.inicio)
        with (self.assertLogs(self.logger) as logs,
              self.assertRaises(ValueError)):
            self.red.distance_recorrido(recorrido)
        self.assertEqual(logs.output, [
            f"ERROR:test_red_senderos:Refused recorrido: {recorrido}"])

    def test_created_network_is_logged_with_its_number_of_tramos(self):
        with self.assertLogs(self.logger) as logs:
            RedSenderos(frozenset(), frozenset({self.tramo1, self.tramo2}),
                        self.logger)
        self.assertEqual(logs.output, [
            "INFO:test_red_senderos:Red created with 2 tramos"])

    def test_distance_and_desnivel_are_logged_as_debug(self):
        recorrido = Recorrido((self.tramo1, self.tramo2), self.inicio)
        with self.assertLogs(self.logger, level="DEBUG") as logs:
            self.red.distance_recorrido(recorrido)
            self.red.desnivel_recorrido(recorrido)
        self.assertEqual(logs.output, [
            "DEBUG:test_red_senderos:Distance: 10.0 m",
            "DEBUG:test_red_senderos:Desnivel: 20.0 m"])