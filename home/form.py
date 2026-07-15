from django import forms
from .models import Booking
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Departments,Doctors



class DateInput(forms.DateInput):
    input_type='date'

class BookingForm(forms.ModelForm):  
    class Meta:                      
        model = Booking
        fields = "__all__"
        widgets={
            'booking_date':DateInput()
        }

        labels={
            'p_name':"patient name",
            "p_phone":"patient phone",
            "p_email":"pathient email",
           "doc_name":"doctor Name",
           "booking_date":"Booking Date"

        }
    

class PatientRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, label="Patient Email")

    class Meta:
        model = User
        fields = ['username', 'email']



class DepartmentForm(forms.ModelForm):
    class Meta:
        model=Departments
        fields='__all__'
        widgets={
            'dep_name':forms.TextInput(attrs={'class':'form-control'}),
            'dep_description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }


class DoctorForm(forms.ModelForm):
    class Meta:
        model=Doctors
        fields='__all__'
        widgets={
            'doc_name': forms.TextInput(attrs={'class': 'form-control'}),
            'doc_spec': forms.TextInput(attrs={'class': 'form-control'}),
            'dep_name': forms.Select(attrs={'class': 'form-control'}),
            'doc_image': forms.FileInput(attrs={'class': 'form-control'}),
        }