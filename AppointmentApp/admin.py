from django.contrib import admin
from.models import Appointment

# Register your models here.
#admin.site.register(Appointment)
@admin.action(description="make them confirmed")
def confirmed_appointment(model,req,queryset):
    queryset.update(status="CONFIRMED")
@admin.register(Appointment)
class AppointmentAdminPers(admin.ModelAdmin):
    actions=[confirmed_appointment]
    list_display=("reason","status","duration_minutes","appointment_date")
    list_filter=("status","appointment_date")
    list_editable=("status",)
    serach_fields=("status","reason")
    ordering =("-appointment_date",)
    list_per_page = 2
    fieldsets =(
        ('Description',{
            'fields':("reason","status","prescription")
        }),
        ('Date + Duration',{
            'fields':("appointment_date","duration_minutes")
        }),
        ('Patients/Doctors',{
            'fields':("doctor","patient")
        }),
        ('Planification',{
            'fields':("created_at","updated_at")
        })
    )
    readonly_fields=("created_at","updated_at")
#class Appointment