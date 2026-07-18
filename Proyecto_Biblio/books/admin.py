from django.contrib import admin
from .models import Book

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    # lo que se ve en admin
    list_display = ('id', 'title', 'author', 'published_year', 'isbn')
    # con lo que se peude realizar los filtros de busqueda
    # en author__full_name, los dos __ son la sintaxis de django para poder atravesar una relacion FK
    # y asi buscar en un campo de la tabla relacionada, es decir, trae esa propiedad de la tabla con fk
    # tambien sirve para poder buscar utiliando filtros en django-admin sin tener que saber el id
    search_fields = ('title', 'isbn', 'author__full_name')
    # filtros de ordenar lista
    list_filter = ('published_year',)