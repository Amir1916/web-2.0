from django.contrib import admin
from .models import User, Speciality, Doctor, Patient
from AppointmentApp.admin import AppointmentInline
from django.contrib.auth.admin import UserAdmin

# Register your models here.
@admin.register(User)
class UserAdminPerso(UserAdmin):
    add_fieldsets=UserAdmin.add_fieldsets + (('Informations',{'fields':('email','first_name','last_name')}),)

@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    list_display=('name',)
    search_fields=('name',)
    ordering=('name',)

class CompteAdmin(admin.ModelAdmin):
    """Partie commune à Doctor et Patient, qui sont tous les deux des User."""
    champ_metier=None                       # identifiant figé après la création
    inlines=[AppointmentInline]

    def get_fieldsets(self,request,obj=None):
        compte=['username','first_name','last_name','email']
        if obj is None:
            compte.append('password')       # demandé seulement à la création
        return (('Compte',{'fields':compte}),)+self.fieldsets

    def get_readonly_fields(self,request,obj=None):
        return (self.champ_metier,) if obj else ()

    def save_model(self,request,obj,form,change):
        if not change:
            obj.set_password(obj.password)  # hache le mot de passe
        super().save_model(request,obj,form,change)

@admin.register(Doctor)
class DoctorAdmin(CompteAdmin):
    champ_metier='licence_number'
    list_display=('last_name','first_name','licence_number','phone')
    list_filter=('specialities',)
    search_fields=('licence_number','last_name','first_name')
    ordering=('last_name',)
    filter_horizontal=('specialities',)
    fieldsets=(('Médecin',{'fields':('licence_number','phone','specialities')}),)

@admin.register(Patient)
class PatientAdmin(CompteAdmin):
    champ_metier='national_id'
    list_display=('last_name','first_name','national_id','phone','birth_date')
    search_fields=('last_name','first_name','national_id')
    ordering=('last_name',)
    fieldsets=(('Patient',{'fields':('national_id','phone','birth_date')}),)
