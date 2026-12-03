from django.http import HttpResponse,Http404
from django.shortcuts import render
from .models import Speciality
from django.views.generic import ListView,CreateView
from django.urls import reverse_lazy
# Create your views here.
def home(req,name):
    return HttpResponse(f"Hello {name}!!!")
def listSpecialities(request):
    liste=Speciality.objects.all()
    return render(request,"accounts/liste.html",{'specialities':liste})
class ListSpecialityView(ListView):
    model=Speciality
    template_name="accounts/liste.html"
    contexte_object_name='specialities'
class AddSpecialityView(CreateView):
    model=Speciality
    template_name="accounts/form.html"
    fields='__all__'
    success_url=reverse_lazy('listeSpecialities')
def detailSpeciality(req,id):
    try:
        speciality=Speciality.objects.get(pk=id)
        liste_doc=speciality.doctors.all()
    except Speciality.DoesNotExist:
        raise Http404("this speciality doesn't exist!")
    return render(req,"accounts/detail_speciality.html",{"spec":speciality,"doctors":liste_doc})
