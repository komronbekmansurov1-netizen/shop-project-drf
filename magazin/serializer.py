from rest_framework.serializers import ModelSerializer
from .models import Market, Phone, Laptop

class MarketSerializer(ModelSerializer):
    class Meta:
        fields = '__all__'
        model = Market

class PhoneSerializer(ModelSerializer):
    class Meta:
        fields = '__all__'
        model = Phone

class LaptopSerializer(ModelSerializer):
    class Meta:
        fields = '__all__'
        model = Laptop