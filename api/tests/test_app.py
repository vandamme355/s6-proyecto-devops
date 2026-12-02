import unittest
from src.app import app


class TestAPI(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    # Verificar disponibilidad de la API
    def test_health(self):
        respuesta = self.client.get("/health")

        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(respuesta.get_json()["status"], "ok")

    # Verificar el catalogo de documentos
    def test_documentos(self):
        respuesta = self.client.get("/api/documentos")
        documentos = respuesta.get_json()

        self.assertEqual(respuesta.status_code, 200)
        self.assertIsInstance(documentos, list)
        self.assertEqual(len(documentos), 6)

        for documento in documentos:
            self.assertIn("id", documento)
            self.assertIn("nombre", documento)
            self.assertIn("categoria", documento)
            self.assertIn("version", documento)
            self.assertIn("estado", documento)

    # Verificar las categorias del catalogo
    def test_categorias(self):
        respuesta = self.client.get("/api/documentos")
        documentos = respuesta.get_json()

        categorias = {d["categoria"] for d in documentos}

        self.assertEqual(
            categorias,
            {"Procedimientos", "Protocolos", "Circulares"}
        )


if __name__ == "__main__":
    unittest.main()
