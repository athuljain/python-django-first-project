from django.shortcuts import render
from django.http import HttpResponse
from .models import Departments,Doctors

from .form import BookingForm

# Create your views here.
# def index(request):
#     return HttpResponse("Hello World")

def index(request):

    # Person={
    #     "name":"jhon",
    #     "age":28,
    #     "place":"calicut"
    # }
  

    return render(request,"index.html",)

def about(request):
    return render(request,"about.html")

def booking(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            # Redirect or re-initialize a clean form after a successful save
            form = BookingForm() 
    else:
        # Crucial: Initialize an empty form for GET requests
        form = BookingForm()
    
    dict_form = {
        'form': form
    }
    return render(request, "booking.html", dict_form)
def doctors(request):
    dict_docs = {
        "docs": Doctors.objects.all()
    }
    return render(request, "doctors.html", dict_docs)
   

def contact(request):
    return render(request,"contact.html")

def department(request):
    dict_dept={
        "dept": Departments.objects.all()
    }
    return render(request,"department.html",dict_dept)