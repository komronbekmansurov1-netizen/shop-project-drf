from django.contrib import admin
from .models import Market, Phone, Laptop
# Register your models here.
class MarketAdmin(admin.ModelAdmin):
    list_display = ['name', 'address', 'created_at']
    search_fields = ['name']
    list_filter = ['name', 'address']

admin.site.register(Market, MarketAdmin)

class PhoneAdmin(admin.ModelAdmin):
    list_display = ['name', 'info', 'price', 'market', 'created_at']
    search_fields = ['name', 'market']
    list_filter = ['name', 'price', 'market']

admin.site.register(Phone, PhoneAdmin)

class laptopAdmin(admin.ModelAdmin):
    list_display = ['name', 'info', 'price', 'market', 'created_at']
    search_fields = ['name', 'market']
    list_filter = ['name', 'price', 'market']

admin.site.register(Laptop, laptopAdmin)