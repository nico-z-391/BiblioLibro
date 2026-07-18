from rest_framework.routers import DefaultRouter
from .views import AuthorViewset

# registrando las rutas ya creadas con ViewSet
router = DefaultRouter()
router.register('authors', AuthorViewset, basename='author')

urlpatterns = router.urls