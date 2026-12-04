from django.contrib import admin
from AppointmentApp.models import Appointment


# Register your models here.
@admin.action(description='Confirm selected Appointment')
def confirm_appointment(model, request, querySet):
    querySet.update(status=Appointment.Status.CONFIRMED)


@admin.action(description='Cancel selected Appointment')
def cancel_appointment(model, request, querySet):
    querySet.update(status=Appointment.Status.CANCELED)


@admin.register(Appointment)
class AppointmentAdminPersonaliser(admin.ModelAdmin):
    actions = (confirm_appointment, cancel_appointment)

    list_display = ('reason', 'status', 'appointment_date', 'patient', 'doctor')
    list_filter = ('reason', 'status')
    search_fields = ('reason', 'status', 'doctor__first_name', 'doctor__last_name')
    ordering = ('appointment_date',)
    list_per_page = 2
    list_editable = ('status', 'appointment_date')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ("rdv info", {"fields": ("reason", "status")}),
        ("rdv date", {"fields": ('appointment_date', 'duration_minutes')}),
        ("doctor/patient", {"fields": ('doctor', 'patient')}),
    )
