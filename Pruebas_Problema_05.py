"""Pruebas reproducibles del cálculo de jornadas del problema 5."""

import contextlib
import copy
import io
import unittest

from Problema_05_NicolasOyola import (
    HORAS_TRABAJADAS,
    calcular_jornada,
    main,
)


class PruebasJornada(unittest.TestCase):
    def test_01_exactamente_40_horas(self):
        self.assertEqual(
            calcular_jornada([8, 8, 8, 8, 8]), (40, "Horario estándar")
        )

    def test_02_sobretiempo_45_horas(self):
        self.assertEqual(
            calcular_jornada([9, 9, 9, 9, 9]), (45, "Sobretiempo")
        )

    def test_03_menos_de_40_horas(self):
        self.assertEqual(
            calcular_jornada([7, 7, 7, 7, 7]), (35, "Horario estándar")
        )

    def test_04_una_hora_sobre_el_limite(self):
        self.assertEqual(
            calcular_jornada([8, 8, 8, 8, 9]), (41, "Sobretiempo")
        )

    def test_05_cero_horas(self):
        self.assertEqual(
            calcular_jornada([0, 0, 0, 0, 0]), (0, "Horario estándar")
        )

    def test_06_decimales_bajo_el_limite(self):
        self.assertEqual(
            calcular_jornada([8, 8, 8, 8, 7.5]), (39.5, "Horario estándar")
        )

    def test_07_decimales_sobre_el_limite(self):
        self.assertEqual(
            calcular_jornada([8, 8, 8, 8, 8.5]), (40.5, "Sobretiempo")
        )

    def test_08_decimales_en_el_limite(self):
        self.assertEqual(
            calcular_jornada([7.5, 8.5, 8, 8, 8]), (40.0, "Horario estándar")
        )

    def test_09_conservacion_de_los_datos(self):
        original = copy.deepcopy(HORAS_TRABAJADAS)
        horas = [8, 8, 8, 8, 8]
        copia_horas = horas.copy()
        calcular_jornada(horas)
        with contextlib.redirect_stdout(io.StringIO()):
            main()
        self.assertEqual(horas, copia_horas)
        self.assertEqual(HORAS_TRABAJADAS, original)

    def test_10_informe_completo(self):
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            main()
        self.assertEqual(
            salida.getvalue().splitlines(),
            [
                "INFORME DE HORAS SEMANALES",
                "Nicolás: 40 horas - Horario estándar",
                "Ana: 45 horas - Sobretiempo",
                "Luis: 35 horas - Horario estándar",
                "Marta: 41 horas - Sobretiempo",
            ],
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
