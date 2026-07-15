from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView # Built-in logout handler
from django.views.decorators.csrf import csrf_exempt
urlpatterns = [

    path("",views.index, name='home'),
    path("about/",views.about, name='about'),
    path("booking/",views.booking, name='booking'),
    path("doctors/",views.doctors, name='doctors'),
    path("contact/",views.contact , name='contact'),
    path("department/",views.department, name='department'),

    # Auth Routes
    path("register/", views.register_view, name='register'),
    path("login/", views.login_view, name='login'),
    path("logout/", csrf_exempt(LogoutView.as_view(next_page='home')), name='logout'),


    # Admin Dashboard Routes

# cityhospital
# CityAdmin@123

    path("panel/", views.admin_dashboard, name='admin_dashboard'),
    path("panel/add-doctor/", views.add_doctor, name='add_doctor'),
    path("panel/add-department/", views.add_department, name='add_department'),



    path('doctor/edit/<int:pk>/', views.edit_doctor, name='edit_doctor'),
    path('doctor/delete/<int:pk>/', views.delete_doctor, name='delete_doctor'),
    
    path('department/edit/<int:pk>/', views.edit_department, name='edit_department'),
    path('department/delete/<int:pk>/', views.delete_department, name='delete_department'),
]