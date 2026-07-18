from django.contrib import admin
from .models import Author

# decorador para registrar el modelo
@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    # columnas que se veran en la lista de admin de django
    list_display = ('id', 'full_name', 'nationality', 'birth_date')
    # agrega una barra de busqueda arriba de la lista filtrando por esos campos
    search_fields = ('full_name', 'nationality')
    # agrega filtros laterales (se puede filtrar por nacionalidad o genero literario)
    list_filter = ('nationality', 'literary_genre')
