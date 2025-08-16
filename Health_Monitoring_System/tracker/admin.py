from django.contrib import admin

# Register your models here.

from .models import Pregnancy, ANCVisit, MedicalRecord

@admin.register(Pregnancy)
class PregnancyAdmin(admin.ModelAdmin):
    list_display = ('mother', 'lmp', 'edd', 'parity')
    search_fields = ('mother__username',)

@admin.register(ANCVisit)
class ANCVisitAdmin(admin.ModelAdmin):
    list_display = ('pregnancy', 'visit_date', 'status')
    list_filter = ('status',)
    search_fields = ('pregnancy__mother__username',)

@admin.register(MedicalRecord)
class MedicalRecordAdmin(admin.ModelAdmin):
    list_display = ('visit', 'blood_pressure', 'weight', 'fetal_heart_rate')
    search_fields = ('visit__pregnancy__mother__username',)
