from rest_framework import viewsets
from .models import Author
from .serializers import AuthorSerializer

#  Un ViewSet en DRF es una clase que agrupa múltiples acciones (listar, crear, actualizar, eliminar) en un solo lugar
# esto crea la siguientes rutas:
'''
GET /authors/ → lista todos
POST /authors/ → crea uno
GET /authors/{id}/ → detalle
PUT/PATCH /authors/{id}/ → actualiza
DELETE /authors/{id}/ → elimina
'''
class AuthorViewset(viewsets.ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
