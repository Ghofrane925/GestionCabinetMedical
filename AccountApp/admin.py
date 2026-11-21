from django.contrib import admin
from django.http import request

from AccountApp.models import Doctor, Patient

# Register your models here.

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    def get_readonly_fields(self, request, obj=None):
        readonly_fields = list(super().get_readonly_fields(request, obj))
        if obj:
            readonly_fields.append('license_number')
        return readonly_fields

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    def get_readonly_fields(self, request, obj=None):
        readonly_fields = list(super().get_readonly_fields(request, obj))
        if obj:
            readonly_fields.append('national_id')
        return readonly_fields
