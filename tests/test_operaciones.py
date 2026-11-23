"""Pruebas de las funciones de cálculo (operaciones.py)."""

import unittest

from operaciones import calcular_promedio, estado, mejor_estudiante, nota_valida


class PruebasOperaciones(unittest.TestCase):
    def test_promedio_de_tres_notas(self):
        self.assertEqual(calcular_promedio([4.5, 3.8, 4.2]), 4.17)

    def test_promedio_lista_vacia(self):
        self.assertEqual(calcular_promedio([]), 0.0)

    def test_estado_aprobado_en_el_limite(self):
        self.assertEqual(estado(3.0), "Aprobado")

    def test_estado_reprobado(self):
        self.assertEqual(estado(2.99), "Reprobado")

    def test_nota_valida(self):
        self.assertTrue(nota_valida(0.0))
        self.assertTrue(nota_valida(5.0))
        self.assertFalse(nota_valida(-0.1))
        self.assertFalse(nota_valida(5.1))

    def test_mejor_estudiante(self):
        estudiantes = [
            {"nombre": "Ana", "notas": [4.0, 4.0, 4.0]},
            {"nombre": "Laura", "notas": [5.0, 4.7, 4.9]},
        ]
        self.assertEqual(mejor_estudiante(estudiantes)["nombre"], "Laura")
        self.assertIsNone(mejor_estudiante([]))


if __name__ == "__main__":
    unittest.main()
