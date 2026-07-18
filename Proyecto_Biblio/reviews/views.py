from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from django.shortcuts import get_object_or_404
from django.db import IntegrityError
from .models import Review
from .serializers import ReviewSerializer

class ReviewListCreateView(APIView):
    # cualquiera puede ver GET, pero solo ususarios autenticados pueen hacer POST
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get(self, request):
        reviews = Review.objects.all()
        serializer = ReviewSerializer(reviews, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = ReviewSerializer(data=request.data)
        if serializer.is_valid():
            try:
                serializer.save(user=request.user) # guardamos el usuario autenticado
            except IntegrityError: # esta es la excepcion que django lanza cuando una constraint de la db falla (ene ste caso UniqueConstraint)
                return Response({'detail': 'Ya has creado una reseña para este libro'}, status=status.HTTP_400_BAD_REQUEST)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ReviewDetailView(APIView):
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_object(self, pk):
        return get_object_or_404(Review, pk=pk)
    
    def get(self, request, pk):
        review = self.get_object(pk)
        serializer = ReviewSerializer(review)
        return Response(serializer.data)
    
    def patch(self, request, pk):
        review = self.get_object(pk)
        if review.user != request.user:
            return Response({'detail': 'No tienes permiso para editar esta reseña'}, status=status.HTTP_403_FORBIDDEN)
        # partial=True permite actualizar solo algunos campos
        serializer = ReviewSerializer(review, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, pk):
        review = self.get_object(pk)
        if review.user != request.user:
            return Response({'detail': 'No tienes periso para eliminar esta reseña'}, status=status.HTTP_403_FORBIDDEN)
        review.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)