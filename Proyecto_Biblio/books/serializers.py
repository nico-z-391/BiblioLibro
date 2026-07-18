from rest_framework import serializers
from .models import Book
from authors.serializers import AuthorSerializer
from authors.models import Author

class BookSerializer(serializers.ModelSerializer):
    # para leer: autor completo anidado, esto es solo lectura
    # este campo extra es de solo lectura, usa el source='author' para apuntar al mimo objeto relacionado
    # pero lo serializa completo con AuthorSerializer
    # esto sirve para mostrar el objeto sin tener que hacer mas de un request a una id
    author_detail = AuthorSerializer(source='author', read_only=True)
    # para escribir: solo se utilizara el idd el autor
    # author es el campo normal, cuando se haga post/put se envia author:id y drf valida que exista
    # esto sirve para enviarlo al frontend en formuarios
    author = serializers.PrimaryKeyRelatedField(queryset=Author.objects.all())

    class Meta:
        model = Book
        fields = ['id', 'title', 'isbn', 'published_year', 'description', 'author', 'author_detail']
