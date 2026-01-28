from django.urls import path
from .views import MaktabApiVIew, OqituvchiApiVIew, OquvchiApiVIew, GuruxApiVIew

urlpatterns = [
    path('maktab/', MaktabApiVIew.as_view()),
    path('maktab/<int:pk>/', MaktabApiVIew.as_view()),
    path('oqituvchi/', OqituvchiApiVIew.as_view()),
    path('oqituvchi/<int:pk>/', OqituvchiApiVIew.as_view()),
    path('oquvchi/', OquvchiApiVIew.as_view()),
    path('oquvchi/<int:pk>/', OquvchiApiVIew.as_view()), 
    path('gurux/', GuruxApiVIew.as_view()),
    path('gurux/<int:pk>/', GuruxApiVIew.as_view()), 
]
    