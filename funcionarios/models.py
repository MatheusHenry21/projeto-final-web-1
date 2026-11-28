from django.db import models


class Funcionario(models.Model):
    nome = models.CharField(max_length=150)
    cargo = models.CharField(max_length=80)
    telefone = models.CharField(max_length=20)

    def __str__(self):
        return self.nome