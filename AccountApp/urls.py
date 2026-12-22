from django.urls import path
from .views import *
from django.contrib.auth.views import LoginView,LogoutView


urlpatterns= [
    path('home/<str:name>',home,name="homePage"),
    #path('specialities/',listSpecialities,name="listSpecialities"),
    path('specialities/',ListSpecialityView.as_view(),name="listSpecialities"),
    path('specialities/<int:id>',detailSpeciality,name="detailSpeciality"),
    path('specialities/create',AddSpecialityView.as_view(),name='createSpeciality'),
    #path('medecins/',ListMedecin,name='listeMedecins'),
    path('medecins/',ListMedecinView.as_view(),name='listeMedecins'),
    path('medecins/<int:id>',DetailMedecin,name='detailMedecin'),
    path('patients/',ListPatientsView.as_view(),name='listePatients'),
    path('patients/<int:user_id>/rendezvous',MesRdvs.as_view(),name='listerendezvousByPatient'),
    path('patients/<int:pk>/rendezvous/update',updateRdvView.as_view(),name='updateRendezvousByPatient'),
    path('patients/<int:pk>/rendezvous/delete',DeleteAppointment.as_view(),name='deleteRendezvousByPatient'),
    path('login/',LoginView.as_view(template_name='accounts/login_form.html'),name='login'),
    path('logout/',LogoutView.as_view(),name='logout'),
]
