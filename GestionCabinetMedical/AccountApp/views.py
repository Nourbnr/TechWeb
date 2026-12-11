from django.shortcuts import render
from django.http import HttpResponse, Http404
from .models import Doctor
from django.views.generic import ListView, DetailView
# Create your views here.


def home(request):
    return HttpResponse('<h1>Bienvenue dans notre application de gestion Cabinet Medical</h1>')


def doctorList(request):
    # fetch doctor list from the DB
    doctors = Doctor.objects.all()
    # return render(request, template, context)
    return render(request, 'Account/doctor_list.html', {
        'doctors': doctors,
        'titre': "Listes des docteurs",
    })


def doctorDetail(request, doctor_id):
    try:
        doctor = Doctor.objects.get(pk=doctor_id)
    except Doctor.DoesNotExist:
        raise Http404('docteur inexistant')
    context = {
        'doctor': doctor,
        'rdvs': doctor.appointments.all(),
    }
    return render(request, 'Account/doctor_details.html', context)


class doctorListView(ListView):
    model = Doctor
    template_name = 'Account/doctor_list.html'
    context_object_name = 'doctors'


class doctorDetailView(DetailView):
    model = Doctor
    template_name = 'Account/doctor_details.html'
    context_object_name = 'doctor'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rdvs'] = self.object.appointments.all()
        return context
