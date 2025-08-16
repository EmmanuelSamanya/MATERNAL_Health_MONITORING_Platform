from django.db import models

class HealthTip(models.Model):
    trimester = models.IntegerField()
    language = models.CharField(max_length=20, default='en')
    text = models.TextField()
    audio = models.FileField(upload_to='tips_audio/', blank=True, null=True)
