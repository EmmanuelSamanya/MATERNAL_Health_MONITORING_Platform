from django import forms
from .models import Pregnancy, ANCVisit, MedicalRecord

class PregnancyForm(forms.ModelForm):
    class Meta:
        model = Pregnancy
        fields = ['mother', 'lmp', 'edd', 'parity']

class ANCVisitForm(forms.ModelForm):
    class Meta:
        model = ANCVisit
        fields = ['pregnancy', 'visit_date', 'status', 'notes']

class MedicalRecordForm(forms.ModelForm):
    class Meta:
        model = MedicalRecord
        fields = ['visit', 'blood_pressure', 'weight', 'fetal_heart_rate', 'lab_results', 'notes']