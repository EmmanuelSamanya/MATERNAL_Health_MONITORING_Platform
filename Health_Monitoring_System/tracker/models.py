from django.db import models
from accounts.models import User

class Pregnancy(models.Model):
    mother = models.ForeignKey(User, on_delete=models.CASCADE, related_name='pregnancies')
    lmp = models.DateField(verbose_name="Last Menstrual Period")
    edd = models.DateField(verbose_name="Expected Delivery Date")  # Can be auto-calculated in save()
    parity = models.PositiveIntegerField(default=0, help_text="Number of previous pregnancies")

    def __str__(self):
        return f"{self.mother.username} - EDD: {self.edd}"

class ANCVisit(models.Model):
    pregnancy = models.ForeignKey(Pregnancy, on_delete=models.CASCADE, related_name='anc_visits')
    visit_date = models.DateField()
    status = models.CharField(
        max_length=20,
        choices=[
            ('attended', 'Attended'),
            ('missed', 'Missed'),
            ('rescheduled', 'Rescheduled')
        ],
        default='attended'
    )
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Visit on {self.visit_date} ({self.get_status_display()})"

class MedicalRecord(models.Model):
    visit = models.OneToOneField(ANCVisit, on_delete=models.CASCADE, related_name='medical_record')
    blood_pressure = models.CharField(max_length=20)
    weight = models.FloatField(help_text="Weight in kg")
    fetal_heart_rate = models.IntegerField(help_text="Beats per minute")
    lab_results = models.FileField(upload_to='lab_results/', blank=True, null=True)
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Medical Record for {self.visit}"
    
class Delivery(models.Model):
    visit = models.ForeignKey(ANCVisit, on_delete=models.CASCADE)
    delivery_date = models.DateField()
    delivery_type = models.CharField(max_length=100)
    complications = models.TextField(blank=True, null=True)
    outcome = models.CharField(max_length=100)
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.visit.pregnancy.mother.username} - {self.delivery_date}"
