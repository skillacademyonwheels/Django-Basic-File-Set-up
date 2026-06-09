from django.http import HttpResponse
from django.shortcuts import render

## Create your views here.
def home(request):
    return render(request, "index.html")

def about(request):
    return HttpResponse("This is the about page of the Django application.")

def contact(request):
    return HttpResponse("This is the contact page of the Django application.")