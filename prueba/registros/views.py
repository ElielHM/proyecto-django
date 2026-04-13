from django.shortcuts import render
from .models import Alumnos, ComentarioContacto
from .forms import ComentarioContactoForm
from django.shortcuts import get_object_or_404
import datetime

# Create your views here.
def registros(request):
    alumnos=Alumnos.objects.all()
    return render(request, "registros/principal.html", {'alumnos':alumnos})

def registrar(request):
    if request.method == 'POST':
        form = ComentarioContactoForm(request.POST)
        if form.is_valid():
            form.save()
            comentarios=ComentarioContacto.objects.all()
            return render (request,"registros/consultaContactos.html",
                    {'comentarios':comentarios})

    form = ComentarioContactoForm()
    return render (request,'inicio/contacto.html',{'form':form})

def consultaComentarioContacto(request):
    comentarios=ComentarioContacto.objects.all()
#all recupera 
    return render(request, "registros/consultaContactos.html", {'comentarios': comentarios})

def eliminarComentarioContacto (request, id, 
        confirmacion='registros/confirmarEliminacion.html'):
        comentario = get_object_or_404(ComentarioContacto, id=id)
        if request.method== 'POST':
            comentario.delete()
            comentarios= ComentarioContacto.objects.all()
            return render(request,"registros/consultaContactos.html",{'comentarios': comentarios})
        return render(request, confirmacion, {'object':comentario})  

def consultarComentarioIndividual (request, id):
    comentario = ComentarioContacto.objects.get(id=id)
    return render(request,"registros/formEditarComentario.html",{'comentario':comentario})

def editarComentarioContacto (request, id):
    comentario = get_object_or_404(ComentarioContacto, id=id)
    form = ComentarioContactoForm(request.POST, instance=comentario)

    if form.is_valid():
        form.save()
        comentarios=ComentarioContacto.objects.all()
        return render (request, "registros/consultaContactos.html",{'comentarios':comentarios})

    return render (request,"registros/formEditarComentario.html",{'comentarios': comentarios})

def seguridad(request, nombre=None):
    nombre = request.GET.get('nombre')
    return render (request, "registros/seguridad.html",
    {'nombre':nombre})
#Indicamos el lugar donde se renderizara el resultado de esta vista

def consultar1(request):
    #con una sola condicion
    alumnos=Alumnos.objects.filter(carrera="Ti")
    return render(request,"registros/consultas.html",{'alumnos':alumnos})

def consultar2(request):
    alumnos=Alumnos.objects.filter(carrera="Ti").filter(turno="Matutino")
    return render(request,"registros/consultas.html",{'alumnos':alumnos})

def consultar3(request):
    #Si solo deseamos recuperar ciertos datos agregamos la 
    #función only listando los campos que queremos obtener de 
    #la consulta emplearfilter() o #en el ejemplo all()
    alumnos=Alumnos.objects.all().only("matricula", "nombre", "carrera",
    "turno", "imagen")
    return render(request,"registros/consultas.html",{'alumnos':alumnos})
def consultar4(request):
    alumnos=Alumnos.objects.filter(turno__contains="Vesp")
    return render(request,"registros/consultas.html",{'alumnos':alumnos})

def consultar5(request):
    alumnos=Alumnos.objects.filter(nombre__in=["Juan", "Ana"])
    return render(request,"registros/consultas.html",{'alumnos':alumnos})

def consultar6(request):
    fechaInicio = datetime.date(2026, 1, 1)
    fechaFin = datetime.date(2026, 4, 13)
    alumnos=Alumnos.objects.filter(created__range=(fechaInicio,fechaFin))
    return render(request,"registros/consultas.html",{'alumnos':alumnos})

def consultar7(request):
    #Consultando entre modelos
    alumnos=Alumnos.objects.filter(comentario__coment__contains='No inscrito')
    return render(request,"registros/consultas.html",{'alumnos':alumnos})

def consultarSQL(request):
    alumnos = Alumnos.objects.raw("""
        SELECT id, matricula, nombre, carrera, turno, imagen
        FROM registros_alumnos
        WHERE carrera = "Ti"
        ORDER BY turno DESC
    """)
    return render(request, "registros/consultas.html", {'alumnos': alumnos})