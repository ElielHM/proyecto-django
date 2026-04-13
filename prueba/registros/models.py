from django.db import models
from ckeditor.fields  import RichTextField


# Create your models here.
class Alumnos(models.Model):#define la estructura de nuestra tabla
    matricula = models.CharField(max_length=12, verbose_name="Mat")#texto corto
    nombre = models.TextField()
    carrera = models.CharField() #texto largo
    turno = models.TextField(max_length=10)
    imagen = models.ImageField(null=True,upload_to="fotos",verbose_name="Fotografia")
    created = models.DateTimeField (auto_now_add=True, verbose_name="Fecha de creaciòn") #feha y tiempo
    updated = models.DateTimeField (auto_now_add=True, verbose_name="Fecha de actualizacion")

    class Meta:
        verbose_name = "Alumno"
        verbose_name_plural = "Alumnos"
        ordering = ["-created"]
        #el menos indica que los registros se mostraran del menos reciente a el mas reciente

    def __str__ (self):
        return self.nombre


class Comentario(models.Model):
    id= models.AutoField(primary_key=True,verbose_name="Clave")
    alumno = models.ForeignKey(Alumnos,
             on_delete=models.CASCADE,verbose_name="Alumnos")
    created = models.DateTimeField(auto_now_add=True,verbose_name="Registrado")
    coment = RichTextField(verbose_name ="Comentario")
  


    class Meta:
        verbose_name = "Comenttario"
        verbose_name_plural = "Comentarios"
        ordering = ["-created"]
    
    def __str__ (self):
        return self.coment

class ComentarioContacto(models.Model):#define la estructura de nuestra tabla
    id= models.AutoField(primary_key=True,verbose_name="Clave")
    usuario = models.TextField(verbose_name="Usuario")
    mensaje = models.TextField(verbose_name="Comentario")
    created = models.DateTimeField(auto_now_add=True, verbose_name= "Registrado")

    class Meta:
        verbose_name = "Comentario Contacto"
        verbose_name_plural = "Comentarios Contactos"
        ordering = ["-created"]
        #el menos indica que los registros se mostraran del menos reciente a el mas reciente

    def __str__ (self):
        return self.mensaje