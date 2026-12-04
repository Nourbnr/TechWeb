from django.urls import path
from . import views

urlpatterns = [
    # path(route, methode, name)
    path('home/', views.home, name='appAccount_home'),
    path('doctors/', views.doctorList, name='appAccount_doctors'),
]
