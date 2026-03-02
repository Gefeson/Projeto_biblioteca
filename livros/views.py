from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
import requests
from .serializers import LivrosSerializer, AutorSerializer
from .models import Livro, Autor

class LivroViewSet(viewsets.ModelViewSet):
    queryset = Livro.objects.all()
    serializer_class = LivrosSerializer

class AutorViewSet(viewsets.ModelViewSet):
    queryset = Autor.objects.all()
    serializer_class = AutorSerializer
    
@api_view(["GET"])
def livro_por_isbn(request, isbn: str):
    url = "https://openlibrary.org/search.json"
    r = requests.get(url, params={"isbn": isbn}, timeout=10)
    r.raise_for_status()
    data = r.json()

    docs = data.get("docs", [])
    if not docs:
        return Response({"detail": "ISBN não encontrado na Open Library"}, status=404)

    doc0 = docs[0]
    titulo = doc0.get("title")
    ano = doc0.get("first_publish_year") 

    return Response({"isbn": isbn, "titulo": titulo, "ano_pub": ano})