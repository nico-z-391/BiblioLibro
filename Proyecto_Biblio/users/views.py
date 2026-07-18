from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from .serializers import RegisterSerializer

# login y refresh los da simplejwt ya construidos
# por ende solo se creara el de registro
class RegisterView(APIView):
    # para registrarse no se puede estar autenticado
    # esto permite el acceso a cualquier usuario autenticado o no
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'detail': 'Usuario creado correctamente'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)