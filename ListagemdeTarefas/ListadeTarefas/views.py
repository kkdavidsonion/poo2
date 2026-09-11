from django.http import HttpResponse
from django.shortcuts import render

from ListadeTarefas.models import tarefa

# Create your views here.

def home(request):
    return render (request, "ListadeTarefas/home.html")

def tarefa_listar(request):
    tarefas = tarefa.objects.all()
    return render(request, "listadeTarefas/tarefas_listar.html", {"tarefas" : tarefas})


