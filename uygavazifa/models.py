from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Maktab(models.Model):
    name = models.CharField(max_length=100)
    started_at = models.DateField()
    image = models.ImageField(upload_to='rasm/', blank=True, null=True)
    direktor = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    

class Oquvchi(models.Model):
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    age = models.IntegerField(default=0)
    born_at = models.DateField()
    maktab = models.ForeignKey(Maktab, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    
    
class Oqituvchi(models.Model):
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    age = models.IntegerField(default=0)
    born_at = models.DateField()
    maktab = models.ForeignKey(Maktab, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    

class Gurux(models.Model):
    name = models.CharField(max_length=100)
    ustoz = models.ForeignKey(Oqituvchi, on_delete=models.CASCADE)
    oquvchilar = models.ForeignKey(Oquvchi, on_delete=models.SET_NULL, null=True)
    starts_at = models.DateField()
    ends_at = models.DateField()
    lesson_time = models.DateField()

    def __str__(self):
        return self.name