from django.db import models

# Create your models here.
class tarefa(models.Model) :
    tirulo = models.CharField(max_length= 100, null=False, blank=False)
    criasdo_em = models.DateTimeField(auto_now_add=True, null= False, blank=False)
    prazoLimite = models.DateTimeField(null = False, blank=False)
    terminado_em = models.DateTimeField(null=True)

class Responsvel(models.Model):
    nome=models.CharField(max_length=100, null=False, blank = False)
    num_cpf=models.CharField(max_length=11, null=False, blank=False)

class tarefa(models.Model):
    titulo = models.CharField(max_length= 100, null=False, blank=False)
    criado_em = models.DateTimeField(auto_now_add=True, null=False, blank=False)
    prazoLimite = models.DateTimeField(null=False, blank=False)
    Terminado_em = models.DateTimeField(null=True)
    pessoa_responsavel = models.ForeignKey(Responsvel, on_delete=models.CASCADE)