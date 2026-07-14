from django.shortcuts import render,redirect
from django.http import HttpResponse

from django.contrib.auth import login,authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages




from .models import Departments,Doctors

from .form import BookingForm, PatientRegisterForm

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




def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
        
    if request.method == 'POST':
        form = PatientRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) 
            messages.success(request, "Registration successful!")
            return redirect('home')
    else:
        # Crucial: This must be aligned with the outer 'if request.method == "POST"'
        form = PatientRegisterForm()
        
    return render(request, "register.html", {'form': form})




def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
        
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome back, {username}!")
                return redirect('booking')
    else:
        # Crucial: This must be aligned with the outer 'if request.method == "POST"'
        form = AuthenticationForm()
        
    return render(request, "login.html", {'form': form})




@login_required(login_url='login') # Redirects to login page if user isn't logged in
def booking(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your booking has been submitted successfully!")
            form = BookingForm() 
    else:
        form = BookingForm()
    
    dict_form = {
        'form': form
    }
    return render(request, "booking.html", dict_form)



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