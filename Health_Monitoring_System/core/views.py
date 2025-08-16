from django.shortcuts import render

#from datetime import timedelta
from django.http import HttpResponse
#def home(request):
#    return HttpResponse("Hello, this is the home page!")

def home(request):
    return render(request, "home.html")

#def calculate_edd(lmp):
    # EDD = LMP + 280 days (40 weeks)
   # return lmp + timedelta(days=280)
