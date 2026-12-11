from django.urls import path
from . import views

urlpatterns = [
    path('rdvs/', views.listRdvs, name='listRDV'),
    path('rdvsLV/', views.rdvsListView.as_view(), name='rdvsLV'),
    path('add/', views.addRdv.as_view(), name='addRdv'),
]
