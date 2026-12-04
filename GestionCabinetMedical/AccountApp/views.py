from django.shortcuts import render
from django.http import HttpResponse
from .models import Doctor

# Create your views here.


def home(request):
    return HttpResponse('<h1>Bienvenue dans notre application de gestion Cabinet Medical</h1>')


def doctorList(request):
    # fetch doctor list from the DB
    doctors = Doctor.objects.all()
    # return render(request, template, context)
    return render(request, 'Account/doctor_list.html', {'doctors': doctors})
