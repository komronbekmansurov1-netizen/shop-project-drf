from django.contrib import admin
from .models import CocaCola
# Register your models here.
class CocaColaAdmin(admin.ModelAdmin):
    list_display = ['came_from', 'amount', 'litr', 'type']
    search_fields = ['came_from', 'litr', 'type']
    list_filter = ['litr', 'came_from', 'type']

admin.site.register(CocaCola, CocaColaAdmin)