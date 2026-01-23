from django.contrib import admin
from shop.models import Category, Product
# Register your models here.
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'is_active', 'created_at', 'updated_at']
    list_filter = ['name']
    search_fields = ['name']

admin.site.register(Category, CategoryAdmin)


class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'description', 'created_at', 'updated_at']
    list_filter = ['name', 'category']
    search_fields = ['name', 'category']

admin.site.register(Product, ProductAdmin)