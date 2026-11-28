from django.db import models
from core.models import BaseModel


class Veiculo(BaseModel):
    placa = models.CharField(max_length=10, unique=True)
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    ano_fabricacao = models.PositiveSmallIntegerField(
        null=True,
        blank=True
    )

    cliente = models.ForeignKey(
        'cliente.Cliente',
        on_delete=models.PROTECT,
        related_name='veiculos'
    )

    def __str__(self):
        return f'{self.marca} {self.modelo} - {self.placa}'