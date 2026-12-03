"""
test_charfun.py
Suite de pruebas unitarias para validar la función esPalindromo del módulo charfun.

Incluye pruebas parametrizadas para casos válidos, tildes/diéresis, signos de
puntuación, casos límite y entradas de tipos inválidos ("preparada para lo peor").

Autor: Jorge Peña Sobrado
Curso: CETI - Puesta en Producción Segura (PPS)
"""

import unittest
from src.charfun.charfun import esPalindromo


class TestEsPalindromo(unittest.TestCase):
    """Clase de pruebas unitarias para la función esPalindromo(cadena)."""

    def _comprobar_casos_parametrizados(self, casos):
        """
        Método auxiliar para ejecutar baterías de pruebas parametrizadas.
        Cada elemento de 'casos' es una tupla (entrada, resultado_esperado).
        Permite añadir nuevos casos de prueba simplemente ampliando las listas.
        """
        for entrada, esperado in casos:
            with self.subTest(entrada=entrada, esperado=esperado):
                self.assertEqual(esPalindromo(entrada), esperado)

    def test_palindromos_simples(self):
        """Prueba unitaria de palabras y números palíndromos sencillos."""
        casos = [
            ("oso", True),
            ("reconocer", True),
            ("anilina", True),
            ("radar", True),
            ("12321", True),
            ("0", True),
        ]
        self._comprobar_casos_parametrizados(casos)

    def test_palindromos_con_mayusculas_y_espacios(self):
        """Prueba unitaria ignorando diferencias entre mayúsculas, minúsculas y espacios."""
        casos = [
            ("Oso", True),
            ("RECONOCER", True),
            ("Anita lava la tina", True),
            ("La ruta natural", True),
            ("Yo hago yoga hoy", True),
            ("   radar   ", True),
        ]
        self._comprobar_casos_parametrizados(casos)

    def test_palindromos_con_tildes_dieresis_y_puntuacion(self):
        """Prueba unitaria con tildes, diéresis y signos de puntuación."""
        casos = [
            ("Dábale arroz a la zorra el abad", True),
            ("¿Acaso hubo búhos acá?", True),
            ("Sé verlas al revés", True),
            ("A man, a plan, a canal: Panama!", True),
            ("Ángel, ¿légná?", True),
            ("Güegüe", False),
            ("Ünü", True),
            ("¡Ojo! Rojo, ¿o no?", False),
            ("No deseo ese don.", True),
        ]
        self._comprobar_casos_parametrizados(casos)

    def test_cadenas_no_palindromas(self):
        """Prueba unitaria de palabras y frases que NO son palíndromas."""
        casos = [
            ("python", False),
            ("hola mundo", False),
            ("12345", False),
            ("Esto no es un palíndromo", False),
            ("palindromo", False),
        ]
        self._comprobar_casos_parametrizados(casos)

    def test_casos_limite_cadenas(self):
        """Prueba unitaria de casos límite con cadenas vacías, símbolos o muy largas."""
        casos = [
            ("", False),
            ("     ", False),
            ("¡!¿?.,;:-_", False),
            ("a", True),
            ("Á", True),
            ("a" * 10000, True),
            ("a" * 5000 + "b" + "a" * 5000, True),
            ("a" * 5000 + "bc" + "a" * 5000, False),
        ]
        self._comprobar_casos_parametrizados(casos)

    def test_entradas_invalidas_no_str(self):
        """Prueba unitaria de robustez ante tipos de datos incorrectos (no str)."""
        entradas_invalidas = [
            None,
            12321,
            12.21,
            True,
            False,
            ["o", "s", "o"],
            ("r", "a", "d", "a", "r"),
            {"cadena": "oso"},
        ]
        for entrada in entradas_invalidas:
            with self.subTest(entrada=entrada, tipo=type(entrada).__name__):
                with self.assertRaises(TypeError):
                    esPalindromo(entrada)


if __name__ == "__main__":
    unittest.main(verbosity=2)
