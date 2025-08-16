
from django.shortcuts import render, redirect, get_object_or_404
from .models import Pregnancy, ANCVisit, MedicalRecord
from .forms import PregnancyForm, ANCVisitForm, MedicalRecordForm
from .models import Delivery
from .models import Pregnancy
from .forms import PregnancyForm
from .models import ANCVisit

def pregnancy_list(request):
    
    pregnancies = Pregnancy.objects.all()
    return render(request, 'tracker/pregnancy_list.html', {'pregnancies': pregnancies})

def pregnancy_create(request):
    if request.method == 'POST':
        form = PregnancyForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('tracker:pregnancy_list')
    else:
        form = PregnancyForm()
    return render(request, 'tracker/pregnancy_form.html', {'form': form})

def anc_visit_create(request):
    if request.method == 'POST':
        form = ANCVisitForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('tracker:pregnancy_list')
    else:
        form = ANCVisitForm()
    return render(request, 'tracker/visit_form.html', {'form': form})
def anc_visit_list(request):
    visits = ANCVisit.objects.select_related('pregnancy__mother').all()
    return render(request, 'tracker/anc_visit_list.html', {'visits': visits})


def medical_record_create(request, pk):
    visit = get_object_or_404(ANCVisit, pk=pk)
    if request.method == 'POST':
        form = MedicalRecordForm(request.POST, request.FILES)
        if form.is_valid():
            record = form.save(commit=False)
            record.visit = visit
            record.save()
            return redirect('tracker:pregnancy_list')
    else:
        form = MedicalRecordForm()
    return render(request, 'tracker/delivery_form.html', {'form': form, 'visit': visit})

def pregnancy_detail(request, pk):
    pregnancy = get_object_or_404(Pregnancy, pk=pk)
    return render(request, 'tracker/pregnancy_detail.html', {'pregnancy': pregnancy})


def pregnancy_update(request, pk):
    pregnancy = get_object_or_404(Pregnancy, pk=pk)
    if request.method == 'POST':
        form = PregnancyForm(request.POST, instance=pregnancy)
        if form.is_valid():
            form.save()
            return redirect('tracker:pregnancy_list')
    else:
        form = PregnancyForm(instance=pregnancy)
    
    return render(request, 'tracker/pregnancy_form.html', {'form': form})
def pregnancy_delete(request, pk):
    pregnancy = get_object_or_404(Pregnancy, pk=pk)
    if request.method == 'POST':
        pregnancy.delete()
        return redirect('tracker:pregnancy_list')
    return render(request, 'tracker/pregnancy_confirm_delete.html', {'pregnancy': pregnancy})

def anc_visit_detail(request, pk):
    visit = get_object_or_404(ANCVisit, pk=pk)
    return render(request, 'tracker/anc_visit_detail.html', {'visit': visit})

def anc_visit_update(request, pk):
    visit = get_object_or_404(ANCVisit, pk=pk)
    if request.method == 'POST':
        form = ANCVisitForm(request.POST, instance=visit)
        if form.is_valid():
            form.save()
            return redirect('tracker:anc_visit_list')  # or wherever you want to go after update
    else:
        form = ANCVisitForm(instance=visit)
    return render(request, 'tracker/pregnancy_form.html', {'form': form, 'visit': visit})

def anc_visit_delete(request, pk):
    visit = get_object_or_404(ANCVisit, pk=pk)
    if request.method == 'POST':
        visit.delete()
        return redirect('tracker:anc_visit_list')  # Or wherever your visit list page is
    return render(request, 'tracker/anc_visit_confirm_delete.html', {'visit': visit})


def delivery_list(request):
    deliveries = Delivery.objects.all().select_related('visit__pregnancy__mother')
    return render(request, 'tracker/delivery_list.html', {'deliveries': deliveries})
