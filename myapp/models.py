from django.db import models

# Create your models here.
class CocaCola(models.Model):
    Litr = [
        (0.5, '0.5'),
        (1, '1'), 
        (1.5, '1.5'),
        (2, '2'),
        (2.5, '2.5'),
    ]

    class Type(models.TextChoices):
        SHAKAR = 'shakar', 'shakarli'
        SHAKARSIZ = 'shakarsiz', 'shakarsiz'

    came_from = models.CharField(max_length=100)
    amount = models.IntegerField(default=0)
    litr = models.CharField(max_length=100, choices=Litr)
    type = models.CharField(max_length=100, choices=Type) 