from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

# UserAdmin es la clase que Django ya construyó específicamente para modelos de usuario 
# trae el formulario correcto para cambiar password (hasheado, con confirmación)
# manejo de is_staff/is_superuser/grupos/permisos, todo listo
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('id', 'username', 'email', 'favorite_genre', 'is_staff')
    search_fields = ('username', 'email')
    # fields = UserAdmin ya organiza sus campos en secciones, con esto se agrega los campos que no existian por defecto y fueron agregados
    fieldsets = UserAdmin.fieldsets + (('Información adicional', {'fields': ('bio', 'favorite_genre')}),)
