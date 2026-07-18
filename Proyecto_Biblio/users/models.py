from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    # la clase user ya trae: username, email, password, is_staff, is_active, date_joined
    # asi que solo agregare biografia del usuario
    # cn el blank le decimos que no es obligatorio escribir algo ahi ene se campo
    bio = models.TextField(blank=True, null=True)
    favorite_genre = models.CharField(blank=True, max_length=150)
