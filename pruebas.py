# pruebas.py - pruebas unitarias separadas para crud.py
import unittest
from crud import crear_producto, leer_producto, actualizar_producto, eliminar_producto, _guardar

class PruebasCRUD(unittest.TestCase):
    def setUp(self):
        # limpiar datos antes de cada prueba
        _guardar([])

    def test_crear_y_leer(self):
        crear_producto(1, "Mouse", "Óptico", 25.0, 10)
        p = leer_producto(1)
        self.assertEqual(p["nombre"], "Mouse")

    def test_id_duplicado(self):
        crear_producto(1, "A", "d", 1.0, 1)
        with self.assertRaises(ValueError):
            crear_producto(1, "B", "d", 2.0, 2)

    def test_actualizar(self):
        crear_producto(2, "X", "d", 1.0, 2)
        actualizar_producto(2, nombre="X2", precio=2.0)
        p = leer_producto(2)
        self.assertEqual(p["nombre"], "X2")
        self.assertEqual(p["precio"], 2.0)

    def test_eliminar(self):
        crear_producto(3, "Y", "d", 1.0, 2)
        self.assertTrue(eliminar_producto(3))
        with self.assertRaises(ValueError):
            leer_producto(3)

if __name__ == "__main__":
    unittest.main()
