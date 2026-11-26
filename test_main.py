import unittest
from main import app, calcular_compra, verificar_credenciales


class ExamenTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_calcular_compra_tramos_edad(self):
        self.assertEqual(calcular_compra(16, 10), (90000, 0, 90000))
        self.assertEqual(calcular_compra(17, 1), (9000, 0, 9000))
        self.assertEqual(calcular_compra(18, 10), (90000, 13500.0, 76500.0))
        self.assertEqual(calcular_compra(30, 10), (90000, 13500.0, 76500.0))
        self.assertEqual(calcular_compra(31, 10), (90000, 22500.0, 67500.0))
        self.assertEqual(calcular_compra(32, 10), (90000, 22500.0, 67500.0))

    def test_verificar_credenciales(self):
        self.assertEqual(
            verificar_credenciales("juan", "admin"),
            "Bienvenido Administrador juan",
        )
        self.assertEqual(
            verificar_credenciales("pepe", "user"),
            "Bienvenido Usuario pepe",
        )
        self.assertEqual(
            verificar_credenciales("felipe", "123"),
            "Usuario o contraseña incorrectos",
        )
        self.assertEqual(
            verificar_credenciales("juan", "user"),
            "Usuario o contraseña incorrectos",
        )

    def test_rutas_principales(self):
        res_index = self.client.get("/")
        self.assertEqual(res_index.status_code, 200)
        html_index = res_index.get_data(as_text=True)
        self.assertIn("Ejercicio 1", html_index)
        self.assertIn("Ejercicio 2", html_index)

        res_ej1 = self.client.post(
            "/ejercicio1",
            data={"nombre": "Felipe", "edad": "32", "tarros": "10"},
        )
        self.assertEqual(res_ej1.status_code, 200)
        html_ej1 = res_ej1.get_data(as_text=True)
        self.assertIn("Nombre del cliente: $Felipe", html_ej1)
        self.assertIn("Total sin descuento: $90000", html_ej1)
        self.assertIn("El descuento es : $22500.0", html_ej1)
        self.assertIn("El total a pagar es de : $67500.0", html_ej1)

        res_ej2 = self.client.post(
            "/ejercicio2",
            data={"nombre": "juan", "password": "admin"},
        )
        self.assertEqual(res_ej2.status_code, 200)
        self.assertIn("Bienvenido Administrador juan", res_ej2.get_data(as_text=True))


if __name__ == "__main__":
    unittest.main()
