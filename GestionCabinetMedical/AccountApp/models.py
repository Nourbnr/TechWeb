from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, MaxLengthValidator, RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError
# Create your models here.

number_validator = RegexValidator(regex=r'^\d{8}$', message="doit contenir exactement 8 chiffres")


class User (AbstractUser):
    pass


class Doctor(User):
    license_number = models.CharField(max_length=6, unique=True, blank=False, validators=[
                                      MinLengthValidator(6), MaxLengthValidator(6)])

    phone = models.CharField(max_length=8, unique=True, validators=[RegexValidator(
        regex=r'^\d{8}$', message="doit contenir exactement 8 chiffres")])
    specialities = models.ManyToManyField('AccountApp.Specialty', related_name="doctors")


def birth_date_validator(date):
    if date >= timezone.localdate():
        raise ValidationError("la date doit être antérieure que la date d'aujourd'hui.")


class Patient(User):
    national_id = models.CharField(max_length=8, unique=True)
    phone = models.CharField(max_length=8, unique=True)
    birth_date = models.DateField(validators=[birth_date_validator])


class Specialty(models.Model):
    name = models.CharField(max_length=50, blank=False)
