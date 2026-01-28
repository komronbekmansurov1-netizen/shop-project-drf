from django.urls import path
from .views import MarketApiWiew, PhoneApiWiew, LaptopApiWiew

urlpatterns = [
    path('market/', MarketApiWiew.as_view()),
    path('market/<int:pk>/', MarketApiWiew.as_view()),
    path('phone/', PhoneApiWiew.as_view()),
    path('phone/<int:pk>/', PhoneApiWiew.as_view()),
    path('laptop/', LaptopApiWiew.as_view()),
    path('laptop/<int:pk>/', LaptopApiWiew.as_view())
]
    