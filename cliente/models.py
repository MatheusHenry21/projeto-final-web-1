from django.db import models
from core.models import BaseModel

class Cliente(BaseModel):
    nome = models.CharField(max_length=150)
    cpf = models.CharField(max_length=14, unique=True)
    telefone = models.CharField(max_length=20)
    email = models.EmailField(blank=True, null=True)
    endereco = models.CharField(max_length=255)

    def __str__(self):
        return self.nome