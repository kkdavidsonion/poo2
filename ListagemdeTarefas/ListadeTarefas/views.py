from django.http import HttpResponse
from django.shortcuts import render

from ListadeTarefas.models import tarefa

# Create your views here.

class TarefaListView(ListView):
    model = Tarefa

class TarefaCreateView (CreateView):
    model = tarefa
    fields = ["titulo", "criado_em", "prazoLimite",
              "terminado_em", "pesssoa_responsavel"]
    success_url = reverse_lazy("tarefa_list")


