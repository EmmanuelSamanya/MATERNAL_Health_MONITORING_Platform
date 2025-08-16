from django.shortcuts import render

# Create your views here
from tracker.models import ANCVisit, Pregnancy

def dashboard(request):
    total_mothers = Pregnancy.objects.count()
    total_visits = ANCVisit.objects.count()
    high_risk = Pregnancy.objects.filter(risk_flag=True).count()
    context = {
        'total_mothers': total_mothers,
        'total_visits': total_visits,
        'high_risk': high_risk,
    }
    return render(request, 'reports/dashboard.html', context)
