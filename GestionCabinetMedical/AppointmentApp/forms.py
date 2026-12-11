from django import forms
from .models import Appointment


class rdvFormModel(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['reason', 'appointment_date', 'doctor', 'patient']
        widgets = {
            'appointment_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'reason': forms.Textarea(attrs={'rows': 3}),
        }
