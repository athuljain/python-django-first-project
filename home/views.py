from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse

from django.contrib.auth import login,authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages


from django.contrib.auth.decorators import user_passes_test


from .models import Departments,Doctors,Booking

from .form import BookingForm, PatientRegisterForm,DoctorForm,DepartmentForm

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
                return redirect('home')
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



def is_hospital_staff(user):
    return user.is_authenticated and user.is_staff


@user_passes_test(is_hospital_staff, login_url='login')
def admin_dashboard(request):
    # Fetch the actual data lists to display in the tables
    all_departments = Departments.objects.all()
    all_doctors = Doctors.objects.all()
    
    context = {
        'total_bookings': Booking.objects.count(),
        'total_doctors': all_doctors.count(),
        'total_departments': all_departments.count(),
        
        # Pass the querysets to the template
        'all_departments': all_departments,
        'all_doctors': all_doctors,
        
        # Fetch the 5 most recent bookings
        'recent_bookings': Booking.objects.all().order_by('-id')[:5], 
    }
    return render(request, "admin_dashboard.html", context)





@user_passes_test(is_hospital_staff, login_url='login')
def add_doctor(request):
    if request.method == 'POST':
        form = DoctorForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "New doctor profile added successfully!")
            return redirect('admin_dashboard')
    else:
        form = DoctorForm()
        
    # FIX: Shift this return line back to the left margin!
    # It must execute for BOTH 'GET' requests and failed 'POST' requests.
    return render(request, "admin_add_form.html", {'form': form, 'title': "Add a Doctor"})
    



@user_passes_test(is_hospital_staff, login_url='login')
def add_department(request):
    if request.method == 'POST':
        form = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "New department created successfully!")
            return redirect('admin_dashboard')
    else:
        form = DepartmentForm()
    return render(request, "admin_add_form.html", {'form': form, 'title': "Create a Department"})





# Add shortcuts for get_object_or_404 at the top if not present
from django.shortcuts import render, redirect, get_object_or_404

# --- EDIT & DELETE DOCTORS ---

@user_passes_test(is_hospital_staff, login_url='login')
def edit_doctor(request, pk):
    doctor = get_object_or_404(Doctors, pk=pk)
    if request.method == 'POST':
        form = DoctorForm(request.POST, request.FILES, instance=doctor)
        if form.is_valid():
            form.save()
            messages.success(request, f"Updated profile for Dr. {doctor.doc_name} successfully!")
            return redirect('admin_dashboard')
    else:
        form = DoctorForm(instance=doctor)
    return render(request, "admin_add_form.html", {'form': form, 'title': f"Edit Doctor: {doctor.doc_name}"})

@user_passes_test(is_hospital_staff, login_url='login')
def delete_doctor(request, pk):
    doctor = get_object_or_404(Doctors, pk=pk)
    if request.method == 'POST':
        doctor.delete()
        messages.success(request, "Doctor profile removed successfully.")
        return redirect('admin_dashboard')
    return render(request, "admin_confirm_delete.html", {'item': doctor, 'title': "Delete Doctor Profile"})


# --- EDIT & DELETE DEPARTMENTS ---

@user_passes_test(is_hospital_staff, login_url='login')
def edit_department(request, pk):
    dept = get_object_or_404(Departments, pk=pk)
    if request.method == 'POST':
        form = DepartmentForm(request.POST, instance=dept)
        if form.is_valid():
            form.save()
            messages.success(request, f"Updated department '{dept.dep_name}' successfully!")
            return redirect('admin_dashboard')
    else:
        form = DepartmentForm(instance=dept)
    return render(request, "admin_add_form.html", {'form': form, 'title': f"Edit Department: {dept.dep_name}"})

@user_passes_test(is_hospital_staff, login_url='login')
def delete_department(request, pk):
    dept = get_object_or_404(Departments, pk=pk)
    if request.method == 'POST':
        dept.delete()
        messages.success(request, "Department removed successfully.")
        return redirect('admin_dashboard')
    return render(request, "admin_confirm_delete.html", {'item': dept, 'title': "Delete Department"})