# 📚 BiblioLibro API
 
API REST para la gestión de una librería digital, con soporte para autores, libros y reseñas de usuarios. El proyecto está diseñado como ejercicio de modelado relacional (relaciones 1:N y restricciones de integridad), autenticación basada en JWT y control de permisos a nivel de objeto.
  
## Características
 
- CRUD completo de autores y libros mediante `ModelViewSet` (DRF)
- CRUD de reseñas implementado manualmente con `APIView`, para practicar el ciclo `request → validación → serializer → response` sin abstracciones automáticas
- Autenticación JWT con `djangorestframework-simplejwt` (registro, login, refresh)
- Relaciones entre tablas con foreign keys (`Author → Book → Review ← User`)
- Restricción de integridad: un usuario no puede reseñar el mismo libro más de una vez (`UniqueConstraint`)
- Permisos a nivel de objeto: solo el autor de una reseña puede editarla o eliminarla
- Serialización anidada: los libros muestran tanto el `id` del autor (para escritura) como el objeto completo (para lectura)
- Manejo de errores de integridad de base de datos con respuestas HTTP claras (400 en vez de 500)

## Modelo de datos
 
```
Author (1) ──< Book (N)
User (1) ──< Review (N) >── Book (1)
```
 
| Tabla | Campos principales |
|-------|---------------------|
| `Author` | nombre completo, biografía, nacionalidad, fechas de nacimiento/fallecimiento, foto, género literario, sitio web |
| `Book` | título, ISBN, año de publicación, descripción, `author` (FK) |
| `User` | usuario custom (`AbstractUser`) + biografía, género favorito |
| `Review` | rating (1-5), comentario, fecha de creación, `book` (FK), `user` (FK) |
 
## Tecnologías
 
- **Django** + **Django REST Framework**
- **djangorestframework-simplejwt** — autenticación JWT
- **Pillow** — manejo de imágenes (`ImageField`)
- **SQLite** — base de datos (desarrollo)
## Endpoints principales
 
| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `POST` | `/api/auth/register/` | Registro de usuario |
| `POST` | `/api/auth/login/` | Obtener tokens JWT |
| `POST` | `/api/auth/login/refresh/` | Renovar access token |
| `GET/POST` | `/api/authors/` | Listar / crear autores |
| `GET/PUT/DELETE` | `/api/authors/{id}/` | Detalle / editar / eliminar autor |
| `GET/POST` | `/api/books/` | Listar / crear libros |
| `GET/PUT/DELETE` | `/api/books/{id}/` | Detalle / editar / eliminar libro |
| `GET/POST` | `/api/reviews/` | Listar / crear reseñas (requiere autenticación) |
| `GET/PATCH/DELETE` | `/api/reviews/{id}/` | Detalle / editar / eliminar reseña (solo el dueño) |
 
## Instalación
 
```bash
# Clonar el repositorio
git clone https://github.com/nico-z-391/BiblioLibro.git
cd BiblioLibro/Proyecto_Biblio
 
# Crear y activar entorno virtual
python -m venv env
source env/bin/activate  # Linux/Mac
# env\Scripts\activate   # Windows
 
# Instalar dependencias
pip install -r requirements.txt
 
# Migrar la base de datos
python manage.py migrate
 
# Crear superusuario (opcional, para acceder al admin)
python manage.py createsuperuser
 
# Levantar el servidor
python manage.py runserver
```
 
## Aprendizajes del proyecto
 
Este proyecto fue construido como ejercicio deliberado de refuerzo en:
- Diseño de relaciones (FK, `related_name`, `on_delete`, `UniqueConstraint`)
- Diferencia entre usar `ModelViewSet` (automático) vs. `APIView` (manual), y cuándo conviene cada uno
- Inyección de usuario autenticado en `perform_create`/`save()` en vez de confiar en datos del cliente
- Manejo explícito de errores de integridad de base de datos (`IntegrityError`) con respuestas HTTP apropiadas
- Permisos a nivel de objeto más allá de la autenticación básica
## Autor
 
Nicolás — [GitHub](https://github.com/nico-z-391)
