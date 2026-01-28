from django.db import models

# Create your models here.

class Market(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    

class Phone(models.Model):
    name = models.CharField(max_length=100)
    info = models.TextField(max_length=500)
    price = models.PositiveIntegerField(default=0)
    market = models.ForeignKey(Market, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    

class Laptop(models.Model):
    name = models.CharField(max_length=100)
    info = models.TextField(max_length=500)
    price = models.PositiveIntegerField(default=0)
    market = models.ForeignKey(Market, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name