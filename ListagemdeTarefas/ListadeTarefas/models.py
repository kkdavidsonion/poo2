from django.db import models

# Create your models here.
class tarefa(models.Model) :
    tirulo = models.CharField(max_length= 100, null=False, blank=False)
    criasdo_em = models.DateTimeField(auto_now_add=True, null= False, blank=False)
    prazoLimite = models.DateTimeField(null = False, blank=False)
    terminado_em = models.DateTimeField(null=True)