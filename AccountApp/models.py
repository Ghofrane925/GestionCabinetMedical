from django.utils import timezone

from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator

# Create your models here.

def validate_license_number(value):
    if (len(value) != 6):
        raise ValidationError("License number must be 6 characters long")

def validate_date(value):
    if (value >= timezone.localdate()):
        raise ValidationError("Birth date must be in the past")

class User(AbstractUser):
    pass

class Doctor(User):
    license_number = models.CharField(max_length=6, unique=True, validators=[validate_license_number])
    phone = models.CharField(max_length=8, validators=[RegexValidator(regex=r'^\d{8}$', message="Phone number must be 8 digits long")])

    specialities = models.ManyToManyField('Speciality', related_name='doctors')

    def __str__(self):
        return f"{self.last_name} {self.first_name} - {self.email}"
    
    class Meta:
        verbose_name = 'Doctor'
        verbose_name_plural = 'Doctors'

class Speciality(models.Model):
    name = models.CharField(max_length=30)

    def __str__(self):
        return self.name
    class Meta:
        verbose_name = 'Speciality'
        verbose_name_plural = 'Specialities'

class Patient(User):
    national_id = models.CharField(max_length=8, unique=True, validators=[RegexValidator(regex=r'^\d{8}$', message="The national ID must be 8 digits long")], primary_key=True)
    phone = models.CharField(max_length=8, validators=[RegexValidator(regex=r'^\d{8}$', message="Phone number must be 8 digits long")])
    birth_date = models.DateField(validators=[validate_date])

    def __str__(self):
        return f"{self.last_name} {self.first_name} - {self.email}"
    
    class Meta:
        verbose_name = 'Patient'
        verbose_name_plural = 'Patients'
