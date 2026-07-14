from django import forms
from .models import Booking
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm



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