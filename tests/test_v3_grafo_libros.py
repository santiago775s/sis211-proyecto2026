import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.biblioteca import Biblioteca


class TestRecomendacionesPorGrafo(unittest.TestCase):
    def setUp(self):
        self.biblioteca = Biblioteca()
        self.biblioteca.registrar_libro("111", "Algoritmos", "Cormen")
        self.biblioteca.registrar_libro("222", "Estructuras", "Weiss")
        self.biblioteca.registrar_libro("333", "Redes", "Tanenbaum")

    def test_relacion_recomienda_en_ambos_sentidos(self):
        self.biblioteca.relacionar_libros("111", "222")

        self.assertEqual(
            [libro.isbn for libro in self.biblioteca.recomendar_libros("111")],
            ["222"],
        )
        self.assertEqual(
            [libro.isbn for libro in self.biblioteca.recomendar_libros("222")],
            ["111"],
        )

    def test_libro_aislado_no_tiene_recomendaciones(self):
        self.assertEqual(self.biblioteca.recomendar_libros("333"), [])

    def test_relacion_duplicada_no_duplica_recomendacion(self):
        self.biblioteca.relacionar_libros("111", "222")
        self.biblioteca.relacionar_libros("111", "222")

        self.assertEqual(
            [libro.isbn for libro in self.biblioteca.recomendar_libros("111")],
            ["222"],
        )

    def test_el_grafo_admite_ciclos(self):
        self.biblioteca.relacionar_libros("111", "222")
        self.biblioteca.relacionar_libros("222", "333")
        self.biblioteca.relacionar_libros("333", "111")

        self.assertEqual(
            [libro.isbn for libro in self.biblioteca.recomendar_libros("333")],
            ["222", "111"],
        )

    def test_no_se_puede_relacionar_un_libro_consigo_mismo(self):
        with self.assertRaises(ValueError):
            self.biblioteca.relacionar_libros("111", "111")


if __name__ == "__main__":
    unittest.main()
