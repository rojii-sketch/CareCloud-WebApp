from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Appointment
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login


# Create your views here.

def index(request):
    return render(request, 'index.html')
def about(request):
    return render(request, 'about.html')
def services(request):
    return render(request, 'services.html')
def contact(request):
    return render(request, 'contact.html')
def appointment(request):
    if request.method == 'POST':
        name_r = request.POST.get('name')
        email_r = request.POST.get('email')
        phone_r = request.POST.get('phone')
        date_r = request.POST.get('date')
        message_r = request.POST.get('message')
        doctor_r = request.POST.get('doctor')
        department_r = request.POST.get('department')
        new_appointment = Appointment(
            name =name_r,
            email = email_r,
            phone = phone_r,
            date = date_r,
            message = message_r,
            doctor = doctor_r,
            department = department_r
        )
        new_appointment.save()
       # 1. Store the message temporarily
        messages.success(request, f"Thanks {name_r}! We have received your appointment request.")

        # 2. REDIRECT (This clears the form so it doesn't submit twice)
        return redirect('appointment') 
    
    else:
        return render(request, 'appointment.html')
# --- STAFF PORTAL VIEWS ---

# 1. THE TRAFFIC COP (Router)
@login_required
def login_success_router(request):
    user = request.user
    
    # 1. CHECK IF STAFF
    # If they are Doctor OR ICT, send to Staff Hub
    if user.groups.filter(name='Doctors').exists() or user.groups.filter(name='ICT').exists() or user.is_staff:
        return redirect('staff_hub')
        
    # 2. CHECK IF PATIENT (Everyone else)
    # Send them back to homepage so they can use the appointment form
    return redirect('index')

# 2. DOCTOR DASHBOARD
@login_required
def doctor_dashboard(request):
    # 1. Security Check: Kick them out if they aren't a doctor
    if not request.user.groups.filter(name='Doctors').exists():
        return redirect('index')

    # 2. HANDLE ACCEPT BUTTON (POST Request)
    if request.method == "POST":
        # Get data from the HTML form
        appointment_id = request.POST.get('appointment_id')
        reply_message = request.POST.get('doctor_reply')
        
        try:
            # Find the specific appointment in the database
            appointment = Appointment.objects.get(id=appointment_id)
            
            # Update the status and save the note
            appointment.status = "Approved"
            appointment.doctor_reply = reply_message
            appointment.save()
            
        except Appointment.DoesNotExist:
            # Safety check in case the ID is wrong
            pass 
        
        # Refresh the page to show the Green Status
        return redirect('doctor_dashboard')

    # 3. DISPLAY APPOINTMENTS (GET Request)
    # Logic: Find appointments matching the User's Last Name
    doctor_last_name = request.user.last_name 
    
    # We use 'icontains' so "White" matches "Dr. Walter White"
    # .order_by('-id') puts the newest appointments at the top
    my_appointments = Appointment.objects.filter(doctor__icontains=doctor_last_name).order_by('-id')
    
    return render(request, 'doctor_dashboard.html', {'appointments': my_appointments})
# 3. ICT DASHBOARD
 # Import User model to count doctors

@login_required
def ict_dashboard(request):
    # 1. Security Check
    if not request.user.groups.filter(name='ICT').exists():
        return redirect('index')
        
    # 2. Get System Stats
    total_appointments = Appointment.objects.count()
    pending_count = Appointment.objects.filter(status='Pending').count()
    approved_count = Appointment.objects.filter(status='Approved').count()
    
    # Count users in the "Doctors" group
    doctor_count = User.objects.filter(groups__name='Doctors').count()
    
    # 3. Get Recent System Activity (All appointments, newest first)
    recent_activity = Appointment.objects.all().order_by('-id')[:10] # Last 10
        
    context = {
        'total_appointments': total_appointments,
        'pending_count': pending_count,
        'approved_count': approved_count,
        'doctor_count': doctor_count,
        'recent_activity': recent_activity
    }
        
    return render(request, 'ict_dashboard.html', context)
@login_required
def staff_hub(request):
    # Determine user role for the Welcome message
    role = "Staff Member"
    if request.user.groups.filter(name='Doctors').exists():
        role = "Doctor"
    elif request.user.groups.filter(name='ICT').exists():
        role = "ICT Administrator"
        
    context = {
        'role': role,
        'is_doctor': request.user.groups.filter(name='Doctors').exists(),
        'is_ict': request.user.groups.filter(name='ICT').exists(),
        'is_staff_user': request.user.is_staff, # Checks if they can access Admin Panel
    }
    return render(request, 'staff_hub.html', context)

# ... existing imports ...

def patient_signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Log the user in immediately after signup
            login(request, user)
            messages.success(request, "Account created successfully! You can now book an appointment.")
            return redirect('index') # Send them to home to book
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})
                                   
