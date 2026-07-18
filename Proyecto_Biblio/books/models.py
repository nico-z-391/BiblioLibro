from django.db import models
from authors.models import Author

class Book(models.Model):
    # libro ocntendra titulo - codigo de libro - año de publicacion - descripcion - relacion de libros con autor
    title = models.CharField(max_length=200)
    isbn = models.CharField(max_length=13, unique=True, blank=True, null=True)
    published_year = models.PositiveIntegerField(blank=True, null=True)
    description = models.TextField(blank=True)
    # hacemos la relacon de libro con autor
    # modelo Author - modelo en cascada para si se borra un autor, tambien todos los libros de el
    # y por ultimo related_name='books' para poder buscar todos los libros con author.books.all()
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')

    def __str__(self):
        return self.title
