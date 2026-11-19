from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator,MaxLengthValidators,RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError
# Create your models here.
class User(AbstractUser):
    pass 
class Doctor(User):
    licence_number = models.CharField(max_lenght=6,unique =True,validator =[MinLengthValidator(6),MaxLengthValidators(6)])
    phone = models.CharField(max_lenght=8)
    created_at =models.DataTimeField(auto_now_add =True)
    updated_at =models.DataTimeField(auto_now =True)
    #specialities =models.ManyToManyField("AcoountApp.Speciality")
    specialities =models.ManyToManyField(
        Speciality,
        related_name= "doctors"
    )
number_validator =RegexValidator(
            regex=r'^\D{8}$',
            message = 'This number must contain 8 digits'
    )
def validate_birth_date(v):
    if v>=timezone.localdate():
        raise.ValidationError("la date de naaissance n'est pas valide")

class Patient(User):
    national_id = models.CharField(max_lenght=8,unique =True,validator[number_validator]
        
    phone = models.CharField(max_lenght=8,validators=[number_validator])
    birth_date =models.DateField(validators=[validate_birth_date])
    created_at =models.DataTimeField(auto_now_add =True)
    updated_at =models.DataTimeField(auto_now =True)
class Speciality(models.Models):
    name = models.CharField(max_lenght=255)
    created_at =models.DataTimeField(auto_now_add =True)
    updated_at =models.DataTimeField(auto_now =True)
    