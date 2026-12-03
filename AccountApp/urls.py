from django.urls import path
from .views import *


urlpatterns= [
    path('home/<str:name>',home,name="homePage"),
    #path('specialities/',listSpecialities,name="listSpecialities"),
    path('specialities/',ListSpecialityView.as_view(),name="listSpecialities"),
    path('specialities/<int:id>',detailSpeciality,name="detailSpeciality"),
    path('specialities/create',AddSpecialitygit add .View.as_view(),name='createSpeciality')
]