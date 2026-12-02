from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from AppointmentApp.admin import AppointmentInline
from AccountApp.models import Doctor, Patient, User, Speciality

# Register your models here.

@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    list_display = ('name',) # ajouter virgule sinon erreur must be a list of tuples
    search_fields = ('name',)
    ordering = ('name',)

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, { 'fields' : ('last_name', 'first_name', 'email')}),
    )

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = (
        'last_name', 
        'first_name', 
        'license_number', 
        'phone' 
        )
    list_filter = ('specialities',) 
    search_fields = (
        'license_number', 
        'last_name', 
        'first_name'
        )
    ordering = ('last_name',)
    fieldsets = (
        ('Account', {'fields' : ('last_name', 'first_name', 'username', 'email')}),
        ('Doctor', {'fields': ('license_number', 'phone', 'specialities')}),
    )

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = (
        'last_name', 
        'first_name', 
        'national_id', 
        'phone', 
        'birth_date'
    )
    search_fields = (
        'last_name', 
        'first_name', 
        'national_id'
        )
    ordering = ('last_name',)
    inlines = [AppointmentInline]
    fieldsets = (
        ('Account', {'fields' : ('last_name', 'first_name', 'username', 'email')}),
        ('Patient', {'fields': ('national_id', 'phone', 'birth_date')}),
    )