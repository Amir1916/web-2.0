from django.contrib import admin
from .models import Appointment
from django.utils import timezone
from datetime import timedelta

# Register your models here.
class DateRangeFilter(admin.SimpleListFilter):
    title="Date RDV"
    parameter_name='periode'

    def lookups(self,request,model_admin):
        return[('today',"Aujourd'hui"),('week','Cette semaine'),('upcoming','À venir')]
    def queryset(self,request,queryset):
        if self.value()=='today':
            return queryset.filter(appointment_date__date=timezone.localdate())
        if self.value()=='upcoming':
            return queryset.filter(appointment_date__gt=timezone.now())
        if self.value()=='week':
            day=timezone.localdate()
            start=day - timedelta(days=day.weekday())
            end=start + timedelta(days=6)
            return queryset.filter(appointment_date__date__range=(start,end))
        return queryset

# update() : une seule requête SQL, sans save() ni clean()
@admin.action(description="Confirmer les rendez-vous sélectionnés")
def confirmed_appointment(modeladmin,request,queryset):
    queryset.update(status=Appointment.Status.CONFIRMED)
@admin.action(description="Annuler les rendez-vous sélectionnés")
def cancelled_appointment(modeladmin,request,queryset):
    queryset.update(status=Appointment.Status.CANCELLED)

# Utilisé dans AccountApp/admin.py (fiche du patient et du médecin)
class AppointmentInline(admin.StackedInline):
    model=Appointment
    extra=0

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    actions=[confirmed_appointment,cancelled_appointment]
    list_display=("appointment_date","doctor","patient","duration_minutes","status")
    list_filter=("status","doctor",DateRangeFilter)
    list_editable=("status",)
    search_fields=("patient__last_name","patient__national_id",
                   "doctor__last_name","doctor__licence_number")
    ordering=("-appointment_date",)
    list_per_page=10
    readonly_fields=("created_at","updated_at")
    fieldsets=(
        ('Participants',{
            'fields':("doctor","patient")
        }),
        ('Planification',{
            'fields':("appointment_date","duration_minutes","status")
        }),
        ('Dossier',{
            'fields':("reason","prescription")
        }),
        ('Suivi',{
            'fields':("created_at","updated_at")
        })
    )
