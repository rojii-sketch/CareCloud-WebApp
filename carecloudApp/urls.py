
from django.contrib import admin
from django.urls import include, path
from .import views

urlpatterns = [
    path('admin/', admin.site.urls),
     path('admin/', admin.site.urls, name ='admin'),
    path('', views.index, name='index'),
    path('about/', views.about, name='about'), 
    path('services/', views.services, name='services'),
    path('appointment/', views.appointment, name = 'appointment'),
    path('contact/', views.contact, name = 'contact'),
   path('dashboard/', views.login_success_router, name='dashboard'),
    path('doctor-panel/', views.doctor_dashboard, name='doctor_dashboard'),
    path('ict-panel/', views.ict_dashboard, name='ict_dashboard'),
    path('staff-hub/', views.staff_hub, name='staff_hub'),
    path('signup/', views.patient_signup, name='signup'),
    path('login-redirect/', views.login_success_router, name='login_redirect'),
  
]

