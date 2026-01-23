from django.contrib import admin
from dars1.models import School
# Register your models here.
class SchoolAdmin(admin.ModelAdmin):
    list_display = ['name', 'students_count', 'school_type', 'direktor_name', 'created_at']
    search_fields = ['name', 'school_type']
    list_filter = ['name', 'school_type']

admin.site.register(School, SchoolAdmin)