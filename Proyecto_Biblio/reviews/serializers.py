from rest_framework import serializers
from django.core.validators import MinValueValidator, MaxValueValidator
from .models import Review

class ReviewSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.username')
    rating = serializers.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])

    class Meta:
        model = Review
        fields = ['id', 'rating', 'comment', 'created_at', 'book', 'user']
        read_only_fields = ['created_at']