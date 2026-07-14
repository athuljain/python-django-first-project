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
]