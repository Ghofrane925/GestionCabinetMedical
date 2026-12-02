from django.contrib import admin
from django.utils import timezone
from datetime import timedelta
from AppointmentApp.models import Appointment

# Register your models here.

class AppointmentInline(admin.StackedInline):
    model = Appointment
    extra = 0
    # extra = 0 : sans affichage de formulaire vide pour nouveau ajout

class DateRangeFilter(admin.SimpleListFilter):
    title= "Filter by appointment date"
    parameter_name = "date_range"

    def lookups(self, request, model_admin):
        return [
            ('Today' , 'Aujourdhui'),
            ('This week', 'Cette semaine'),
            ('Upcoming', 'A venir')
        ]

    def queryset(self, request, queryset):
        today = timezone.now().date()
        if(self.value() == 'Today'):
            return queryset.filter(appointment_date=today)
        elif(self.value() == 'This week'):
            start = today - timedelta(days=today.weekday())
            end = start - timedelta(days=7)
            return queryset.filter(appointment_date_gt=start, appointment_date_date_lt=end)
        elif self.value() == 'Upcoming':
            return queryset.filter(appointment_date_gt=timezone.now())
        return queryset

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        'doctor',
        'patient',
        'status',
        'appointment_date',
        'duration_minutes'
    )
    list_per_page = 1 # pagination
    ordering = ['-appointment_date'] # tri decroissant
    list_filter = ['doctor', 'status', DateRangeFilter]
    search_fields = ['patient__last_name', 'doctor__last_name', 'doctor__license_number', 'patient__national_id'] # double underscore pour signaliser la relation entre patient et national_id par exemple
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = ( 
        ("Participants", {"fields": ("doctor", "patient")}), 
        ("Planification", {"fields": ("appointment_date", "duration_minutes", "status")}), 
        ("Dossier", {"fields": ("reason", "prescription")}), 
        ("Suivi", {"fields": ("created_at", "updated_at")}), 
    )
    @admin.action(description="Confirmer les rendez-vous")
    def confirm_appointment(modeladmin, request, queryset):
        queryset.update(status='Confirme')

    @admin.action(description="Annuler les rendez-vous")
    def cancel_appointment(modeladmin, request, queryset):
        queryset.update(status='Annule')
    actions = ['confirm_appointment', 'cancel_appointment']