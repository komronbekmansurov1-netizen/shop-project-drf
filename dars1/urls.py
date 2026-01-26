from django.urls import path
from .views import SchoolApiVIew, StudentApiView, TestApiView

urlpatterns = [
    path('school/', SchoolApiVIew.as_view()),
    path('student/', StudentApiView.as_view()),
    path('student/<int:pk>/', StudentApiView.as_view()),
    path('school/<int:pk>/', SchoolApiVIew.as_view()),
    path('test/test-view/', TestApiView.as_view())
]   