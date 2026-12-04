from django.contrib import admin
from AccountApp.models import User, Doctor, Patient, Specialty
from AppointmentApp.models import Appointment


# ajouter le formulaire du rdv coome un tableau
# class appointmentDoctor(admin.TabularInline):
class appointmentDoctor(admin.StackedInline):
    model = Appointment
    extra = 1


class doctorAdmin(admin.ModelAdmin):
    inlines = [appointmentDoctor]


admin.site.register(User)
admin.site.register(Doctor, doctorAdmin)
admin.site.register(Patient)
admin.site.register(Specialty)
