from django.test import TestCase
from unittest.mock import patch, Mock
from rest_framework.test import APIClient

class OpenLibraryIntegracaoTest(TestCase):
    @patch("livros.views.requests.get")
    def test_client_app3_api_externa_para_api_interna(self, mock_get):
        # resposta “fake” da Open Library
        mock_resp = Mock()
        mock_resp.json.return_value = {
            "docs": [
                {"title": "Dom Casmurro", "first_publish_year": 1899}
            ]
        }
        mock_resp.raise_for_status.return_value = None
        mock_get.return_value = mock_resp

        client = APIClient()
        resp = client.get("/livros/externo/isbn/9780143105954/")

        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.data["titulo"], "Dom Casmurro")
        self.assertEqual(resp.data["ano_pub"], 1899)

'''from django.test import TestCase
from .models import Autor, Livro

class LivroModelTest(TestCase):
    def setUp(self):
        self.autor = Autor.objects.create(nome="Machado de Assis", idade=69)
        self.livro = Livro.objects.create(
            autor=self.autor,
            titulo="Dom Casmurro",
            resumo="Um romance famoso.",
            ano_pub=1899
        )
        
    def test_str_retorna_titulo(self):
        self.assertEqual(str(self.livro), "Dom Casmurro")
        
    def test_ano_pub_e_inteiro(self):
        self.assertIsInstance(self.livro.ano_pub, int)
        self.assertEqual(self.livro.ano_pub, 1899)'''
