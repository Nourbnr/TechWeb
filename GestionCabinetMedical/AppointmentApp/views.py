from django.shortcuts import render
from django.views.generic import ListView, CreateView
from .models import Appointment
from .forms import rdvFormModel
from django.urls import reverse_lazy


# Create your views here.
def listRdvs(request):
    rdvs = Appointment.objects.all().order_by('-appointment_date')
    context = {'rdvs': rdvs}
    return render(request, 'rdv/rdv_list.html', context)


class rdvsListView(ListView):
    model = Appointment
    template_name = 'rdv/rdv_list.html'
    context_object_name = 'rdvs'

    def get_queryset(self):
        return Appointment.objects.filter(status=Appointment.Status.CONFIRMED).order_by('appointment_date')


class addRdv(CreateView):
    model = Appointment
    form_class = rdvFormModel
    template_name = 'rdv/rdv_form.html'
    success_url = reverse_lazy('listRDV')
