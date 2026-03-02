from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import LivroViewSet, AutorViewSet, livro_por_isbn

router = DefaultRouter()
router.register('livros', LivroViewSet)
router.register('autor', AutorViewSet)

urlpatterns = [
    path("", include(router.urls)),
    path("externo/isbn/<str:isbn>/", livro_por_isbn, name="livro-por-isbn"),
]