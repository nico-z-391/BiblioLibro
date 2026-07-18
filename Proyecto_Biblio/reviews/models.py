from django.db import models
from django.conf import settings
from books.models import Book

class Review(models.Model):
    # Review contendra: clasificacion de libros - comentarios - fecha de creacion del comentario - relacion entre review con book y user
    rating = models.PositiveSmallIntegerField()
    comment = models.CharField(max_length=400)
    created_at = models.DateTimeField(auto_now_add=True)
    # relaciones
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='reviews')
    # referenciamos de forma indirecta al usuario
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reviews')

    class Meta:
        # la clase Meta es la seccion en donde le decimos a Django como comportare con una tabla o modelo
        # no crea ni elimina columnas, solo cambia algunas reglas de la misma
        # le daremos una restriccion a la db
        # usuario no puede reseñar el libro dos veces
        constraints = [
            models.UniqueConstraint(fields=['user', 'book'], name='unique_review')
        ]
    
    def __str__(self):
        return f'{self.user} → {self.book} ({self.rating}/5)'