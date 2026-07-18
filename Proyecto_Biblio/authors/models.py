from django.db import models

class Author(models.Model):
    # como es tabla de db hereda de models.Model para ser representado como modelo de django
    # aqui el autor/a tendra los siguientes campos: nombre completo - biografia - nacionaldad - fecha de nacimiento - fecha de fallecimiento - imagen del autor - genero literario - sitio web
    full_name = models.CharField(max_length=200)
    biography = models.TextField(blank=True, null=True)
    nationality = models.CharField(max_length=150)
    birth_date = models.DateField(blank=True, null=True)
    death_date = models.DateField(blank=True, null=True)
    photo = models.ImageField(upload_to='authors/' ,blank=True, null=True)
    literary_genre = models.CharField(max_length=150)
    website = models.URLField(blank=True)

    # el objeto se representara como texto, en este caso por el full_name, en caso de realizar una busqueda del objeto en si, en el admin o consola/shell
    def __str__(self):
        return self.full_name