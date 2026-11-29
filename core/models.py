from django.db import models


class BaseModel(models.Model):
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)
    deletado = models.BooleanField(default=False)

    class Meta:
        abstract = True
