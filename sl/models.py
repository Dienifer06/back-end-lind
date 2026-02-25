from django.db import models

class Usuario(models.Model):
    TIPO_CHOICES = [
        ('LOCADOR', 'locador'),
        ('LOCATARIO', 'locatário')
    ]
    nome = models.CharField(max_length=100)
    email = models.EmailField(max_length=120)
    telefone = models.CharField(max_length=20, blank=True, null=True)
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)

    def __str__(self):
        return self.nome


class Imovel(models.Model):
    STATUS_CHOICES = [
        ('DISPONIVEL', 'disponivel'),
        ('ALUGADO', 'alugado')
    ]

    titulo = models.CharField(max_length=100)
    tipo = models.CharField(max_length=50)
    valor_aluguel = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='imoveis')

    def __str__(self):
        return self.titulo


class Contrato(models.Model):
    data_inicio = models.DateTimeField()
    data_fim = models.DateTimeField()
    valor = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    imovel = models.ForeignKey(Imovel, on_delete=models.CASCADE)
    locador = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='locador_contrato')
    locatario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='locatario_contrato')

    def __str__(self):
        return f"Contrato {self.id}"


class Pagamento(models.Model):
    data_pagamento = models.DateTimeField()
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    contrato = models.ForeignKey(Contrato, on_delete=models.CASCADE, related_name='pagamentos')

    def __str__(self):
        return f"Pagamento {self.id} - R${self.valor}"
