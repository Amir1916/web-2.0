from django.http import Http404
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.views.decorators.http import require_POST
from django.views.generic import ListView, DetailView, CreateView

from AccountApp.models import Patient
from .forms import PrendreRdvForm
from .models import Appointment

# valeur dans l'URL -> valeur en base
STATUTS = {
    'en-attente': Appointment.Status.PENDING,
    'confirme': Appointment.Status.CONFIRMED,
    'annule': Appointment.Status.CANCELLED,
}

def rdv_par_statut(request, status):
    rdvs = Appointment.objects.filter(status=STATUTS[status])
    return render(request, 'appointments/liste.html', {'rdvs': rdvs})

def detail_rdv(request, patient_id, rdv_id):
    try:
        rdv = Appointment.objects.get(pk=rdv_id, patient_id=patient_id)
    except Appointment.DoesNotExist:
        raise Http404("Rendez-vous introuvable pour ce patient")
    return render(request, 'appointments/detail.html', {'rdv': rdv})

@require_POST
def annuler_rdv(request, patient_id, rdv_id):
    rdv = get_object_or_404(Appointment, pk=rdv_id, patient_id=patient_id)
    rdv.status = Appointment.Status.CANCELLED
    rdv.save(update_fields=['status', 'updated_at'])
    return redirect('listerendezvousByPatient', user_id=patient_id)

class ListRdv(ListView):
    model = Appointment
    template_name = 'appointments/liste.html'
    context_object_name = 'rdvs'

class DetailRdvGenerique(DetailView):
    model = Appointment
    template_name = 'appointments/detail.html'
    context_object_name = 'rdv'

class PrendreRdv(CreateView):
    model = Appointment
    form_class = PrendreRdvForm
    template_name = 'appointments/form.html'

    # le patient vient de l'URL, pas du formulaire
    def form_valid(self, form):
        form.instance.patient = get_object_or_404(
            Patient, pk=self.kwargs['patient_id'])
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('listerendezvousByPatient', args=[self.kwargs['patient_id']])
