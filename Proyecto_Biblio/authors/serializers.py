from rest_framework import serializers
from .models import Author

# el serializer es el traductor entre los objetos Python y el JSON que viaja por HTTP
# Python → JSON (serialización): objeto Python → JSON para enviar al frontend
# JSON → Python (deserialización): JSON del request → objeto Python validado para guardar en BD

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        # lo que se expondra sera lo siguiente (todo)
        fields = ['id', 'full_name', 'biography', 'nationality', 'birth_date', 'death_date', 'photo', 'literary_genre', 'website']
        