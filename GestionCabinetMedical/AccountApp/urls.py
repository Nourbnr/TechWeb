from django.urls import path
from . import views

urlpatterns = [
    # path(route, methode, name)
    path('home/', views.home, name='appAccount_home'),
    path('doctors/', views.doctorList, name='appAccount_doctors'),
    path('doctorsLV/', views.doctorListView.as_view(), name='doctorsLV'),
    path('doctors/<int:doctor_id>/', views.doctorDetail, name='doctor_details'),
    path('doctorsDV/<int:pk>/', views.doctorDetailView.as_view(), name='doctor_detail_view'),
]
