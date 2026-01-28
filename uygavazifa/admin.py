from django.contrib import admin
from .models import Oqituvchi, Oquvchi, Gurux, Maktab
# Register your models here.

class MaktabAdmin(admin.ModelAdmin):
    list_display = ['name', 'image', 'direktor', 'created_at', 'updated_at']
    search_fields = ['name', 'direktor']
    list_filter = ['name', 'direktor']

admin.site.register(Maktab, MaktabAdmin)

class OquvchiAdmin(admin.ModelAdmin):
    list_display = ['name', 'surname', 'age', 'born_at', 'maktab']
    search_fields = ['name', 'surname', 'age', 'born_at', 'maktab']
    list_filter = ['name', 'surname', 'age', 'maktab']

admin.site.register(Oquvchi, OquvchiAdmin)

class OqituvchiAdmin(admin.ModelAdmin):
    list_display = ['name', 'surname', 'age', 'born_at', 'maktab', 'created_at']
    search_fields = ['name', 'surname', 'age', 'maktab']
    list_filter = ['name', 'surname', 'age', 'maktab']

admin.site.register(Oqituvchi, OqituvchiAdmin)

class GuruxAdmin(admin.ModelAdmin):
    list_display = ['name', 'ustoz', 'oquvchilar', 'starts_at', 'ends_at', 'lesson_time']
    search_fields = ['name', 'ustoz', 'oquvchilar', 'starts_at', 'ends_at', 'lesson_time']
    list_filter = ['name', 'ustoz', 'starts_at', 'ends_at', 'lesson_time']

admin.site.register(Gurux, GuruxAdmin)  