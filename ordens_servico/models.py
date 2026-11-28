from django.db import models
from core.models import BaseModel

class OrdemServico(BaseModel):

    data_abertura = models.DateField()
    descricao_problema = models.TextField()
    status = models.CharField(max_length=30)

    veiculo = models.ForeignKey(
        'veiculos.Veiculo',
        on_delete=models.PROTECT,
        related_name='ordens_servico'
    )

    funcionario = models.ForeignKey(
        'funcionarios.Funcionario',
        on_delete=models.PROTECT,
        related_name='ordens_servico'
    )

    servicos = models.ManyToManyField(
        'servicos.Servico',
        through='OrdemServicoServico',
        related_name='ordens_servico'
    )

    pecas = models.ManyToManyField(
        'pecas.Peca',
        through='OrdemServicoPeca',
        related_name='ordens_servico'
    )

    def __str__(self):
        return f'Ordem de Serviço #{self.pk}'


class OrdemServicoServico(models.Model):

    ordem_servico = models.ForeignKey(
        OrdemServico,
        on_delete=models.CASCADE
    )

    servico = models.ForeignKey(
        'servicos.Servico',
        on_delete=models.PROTECT
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['ordem_servico', 'servico'],
                name='unique_ordem_servico_servico'
            )
        ]

    def __str__(self):
        return f'{self.ordem_servico} - {self.servico}'


class OrdemServicoPeca(models.Model):

    ordem_servico = models.ForeignKey(
        OrdemServico,
        on_delete=models.CASCADE
    )

    peca = models.ForeignKey(
        'pecas.Peca',
        on_delete=models.PROTECT
    )

    quantidade_utilizada = models.PositiveIntegerField()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['ordem_servico', 'peca'],
                name='unique_ordem_servico_peca'
            )
        ]

    def __str__(self):
        return f'{self.ordem_servico} - {self.peca}'