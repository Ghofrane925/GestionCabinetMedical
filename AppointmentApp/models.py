from django.db import models
from django.utils import timezone
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator

# Create your models here.

class Appointment(models.Model):
    reason = models.TextField()
    prescription = models.FileField(upload_to='prescriptions/', blank=True, validators=[FileExtensionValidator(allowed_extensions=['pdf'])])
    # null=True : champ prend null à l'enregsitrement blank=True : Formualire accepte champs vide
    
    class Status(models.TextChoices):
        PENDING = "En attente"
        CONFIRMED = "Confirme"
        CANCELLED = "Annule"

    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    duration_minutes = models.PositiveIntegerField(default=30)
    appointment_date = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    # auto_now_add : remplir une seule fois auto_now : remplir temps actuel

    doctor = models.ForeignKey('AccountApp.Doctor', on_delete=models.CASCADE, related_name='appointment')
    patient = models.ForeignKey('AccountApp.Patient', on_delete=models.CASCADE, related_name='appointment')

    def __str__(self):
        return f"Appointment : {self.appointment_date} - Doctor: {self.doctor.last_name} {self.doctor.first_name} - Patient: {self.patient.last_name} {self.patient.first_name}"

    def clean(self):
        date_changed = self._state.adding or (not Appointment.objects.filter (pk=self.pk, appointment_date=self.appointment_date).exists())
        if (date_changed and self.appointment_date < timezone.now()):
            raise ValidationError('Appointment date must be in the future.')
            
    class Meta:
        constraints = [models.UniqueConstraint(fields=['doctor', 'appointment_date'], name='unique_doctor_appointment_constraint')]
        ordering = ['appointment_date']    