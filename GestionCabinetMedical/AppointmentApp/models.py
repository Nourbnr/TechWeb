from django.db import models
from django.core.validators import FileExtensionValidator
from django.core.exceptions import ValidationError
from django.utils import timezone
from AccountApp.models import Doctor, Patient


class Appointment(models.Model):
    reason = models.TextField(max_length=50, blank=True)
    prescription = models.FileField(
        blank=True,
        upload_to='prescription/',
        validators=[
            FileExtensionValidator(
                allowed_extensions=['pdf'],
                message="Accepte uniquement des fichiers .pdf",
            )
        ],
    )

    class Status(models.TextChoices):
        PENDING = "PENDING", "En attente"
        CONFIRMED = "CONFIRMED", "Confirmé"
        CANCELED = "CANCELED", "Annulé"

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING,
    )
    duration_minutes = models.PositiveIntegerField(default=30)
    doctor = models.ForeignKey(Doctor, related_name="appointments", on_delete=models.CASCADE)
    patient = models.ForeignKey(Patient, related_name="appointments", on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    appointment_date = models.DateTimeField(blank=False)

    def __str__(self):
        return f'{self.patient} - {self.doctor} ({self.appointment_date})'

    def clean(self):
        modified_date = self._state.adding or not (
            Appointment.objects.filter(
                pk=self.pk,
                appointment_date=self.appointment_date,
            ).exists()
        )
        if modified_date and self.appointment_date and self.appointment_date <= timezone.now():
            raise ValidationError("La date du rendez-vous doit être postérieure à la date actuelle.")

    class Meta:
        ordering = ["appointment_date"]
        constraints = [
            models.UniqueConstraint(
                fields=["doctor", "appointment_date"],
                name="unicity_doctor_patient_date",
                violation_error_message="Le docteur a déjà un rendez-vous à cette date.",
            )
        ]
