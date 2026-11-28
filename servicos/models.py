from django.db import models
from core.models import BaseModel


class Servico(BaseModel):
    descricao = models.CharField(max_length=150)
    valor = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.descricao