from rest_framework.serializers import ModelSerializer
from .models import Maktab, Oquvchi, Oqituvchi, Gurux

class MaktabSerializer(ModelSerializer):
    class Meta:
        fields = ['__all__']
        model = Maktab


class OquvchiSerializer(ModelSerializer):
    class Meta:
        fields = ['__all__']
        model = Oquvchi


class OqituvchiSerializer(ModelSerializer):
    class Meta:
        fields = ['__all__']
        model = Oqituvchi


class GuruxSerializer(ModelSerializer):
    class Meta:
        fields = ['__all__']
        model = Gurux