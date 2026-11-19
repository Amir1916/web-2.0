from django.db import models
from AccountApp.models import Doctor,Patient

# Create your models here.
class Appointment(models.Model):
    reason = models.TextField()
    prescription =models.FileField(
        blank =True
        upload_to='prescriptions/'
    )
    class status = models.TextChoices):
        PENDING="PENDING","En attente"
        CONFIRMED="CONFIRMED","confirmé"
        CANCELLED="CANCELLED","annulé"
    status = models.CharField(max_lenght=10,choices=Status.choices,default=Status.PENDING) 
    #status = models.CharField(max_lenght=10, choices=[("PENDING","En attente") ("CONFIRMED","CONFIRMED")("CANCELLED","annulé")]
    duration_minutes = models.PositiveIntegerField(default=30)
    created_at =models.DataTimeField(auto_now_add =True)
    updated_at =models.DataTimeField(auto_now =True)
    appointment_date = models.DataTimeField()
    doctor =models.ForeignKey(Doctor,on_delete=models.CASCADE,related_name='appointments')
    patient =models.ForeignKey("AccountApp.Patient",on_delete=models.CASCADE,related_name='appointments')
                                 

