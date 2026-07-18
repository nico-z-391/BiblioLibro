from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model() # referenciamos a un usuario sin acoplarse a un import especifico

class RegisterSerializer(serializers.ModelSerializer):
    # write_only=True permite post pero no devuelve la respuesta
    # no devolveremos el password en la respuesta
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password', 'bio', 'favorite_genre']

    def create(self, validated_data):
        # create_user es el metodo que Django provee para hashear el password automaticamente
        # **validated_data es "desempaquetar" un diccionario en argumentos nombrados
        # el ** toma cada par clave: valor del diccionario y lo convierte en clave=valor como argumento de la funcion
        # en este caso se adapta solo a lo que venga definido en fields del serializer
        user = User.objects.create_user(**validated_data)
        return user