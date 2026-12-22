from django.urls import path, re_path
from . import views

urlpatterns = [
    path('liste/', views.ListRdv.as_view(), name='liste_rdv'),
    path('detail/<int:pk>/', views.DetailRdvGenerique.as_view(), name='detail_rdv_generique'),
    path('<int:patient_id>/nouveau/', views.PrendreRdv.as_view(), name='prendre_rdv'),
    path('<int:patient_id>/<int:rdv_id>/', views.detail_rdv, name='detail_rdv'),
    path('<int:patient_id>/<int:rdv_id>/annuler/', views.annuler_rdv, name='annuler_rdv'),
    re_path(r'^rendez-vous/(?P<status>en-attente|confirme|annule)/$',
            views.rdv_par_statut, name='rdv_par_statut'),
]
