from django.http import HttpResponse,Http404
from django.shortcuts import render, get_object_or_404
from .models import Speciality, Patient, Doctor
from AppointmentApp.models import Appointment
from AppointmentApp.forms import AppointmentForm
from django.views.generic import ListView,CreateView,UpdateView,DeleteView
from django.urls import reverse, reverse_lazy
# Create your views here.
def home(req,name):
    return HttpResponse(f"Hello {name}!!!")
def listSpecialities(request):
    liste=Speciality.objects.all()
    return render(request,"accounts/liste.html",{'specialities':liste})
class ListSpecialityView(ListView):
    model=Speciality
    template_name="accounts/liste.html"
    context_object_name='specialities'
class AddSpecialityView(CreateView):
    model=Speciality
    template_name="accounts/form.html"
    fields='__all__'
    success_url=reverse_lazy('listSpecialities')
def detailSpeciality(req,id):
    try:
        speciality=Speciality.objects.get(pk=id)
        liste_doc=speciality.doctors.all()
    except Speciality.DoesNotExist:
        raise Http404("this speciality doesn't exist!")
    return render(req,"accounts/detail_speciality.html",{"spec":speciality,"doctors":liste_doc})


# Partie IV : version fonction (gardée pour comparer avec ListMedecinView)
def ListMedecin(request):
    context={'doctors':Doctor.objects.order_by('username')}
    return render(request,'accounts/liste_medecins.html',context)

# Partie V : la même page avec ListView
class ListMedecinView(ListView):
    model=Doctor
    template_name='accounts/liste_medecins.html'
    context_object_name='doctors'
    ordering=['username']

def DetailMedecin(request,id):
    try:
        doctor=Doctor.objects.get(pk=id)
    except Doctor.DoesNotExist:
        raise Http404("Ce médecin n'existe pas")
    rdvs=doctor.appointments.select_related('patient')
    return render(request,'accounts/detail_medecin.html',{'doctor':doctor,'rdvs':rdvs})


class ListPatientsView(ListView):
    model=Patient
    template_name='accounts/liste_patients.html'
    context_object_name='patients'


class MesRdvs(ListView):
    model=Appointment
    template_name='accounts/RendezVousByPatient.html'
    context_object_name='listerendezvous'
    def get_queryset(self):
        self.patient=get_object_or_404(Patient, pk=self.kwargs['user_id'])
        return Appointment.objects.filter(patient=self.patient).select_related('doctor')
    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['patient']=self.patient
        return context


class updateRdvView(UpdateView):
    # un rdv confirmé ou annulé n'est plus modifiable : 404
    queryset=Appointment.objects.filter(status=Appointment.Status.PENDING)
    form_class=AppointmentForm
    template_name='accounts/rdv_patient_form.html'
    def get_success_url(self):
        return reverse('listerendezvousByPatient', args=[self.object.patient_id])


class DeleteAppointment(DeleteView):
    model=Appointment
    template_name='accounts/confirm_rdv.html'
    success_url=reverse_lazy('listePatients')
