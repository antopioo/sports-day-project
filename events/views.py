from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Registration
from .forms import RegistrationForm

# --- AUTHENTICATION VIEWS ---

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'events/auth.html', {'form': form, 'title': 'Sign Up'})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'events/auth.html', {'form': form, 'title': 'Login'})

def logout_view(request):
    logout(request)
    return redirect('login')

# --- CRUD VIEWS (Requires user to be logged in) ---

@login_required(login_url='login')
def dashboard(request):
    # READ: Only fetch registrations belonging to the logged-in user
    registrations = Registration.objects.filter(user=request.user)
    return render(request, 'events/dashboard.html', {'registrations': registrations})

@login_required(login_url='login')
def register_event(request):
    # CREATE: Add a new entry
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            registration = form.save(commit=False)
            registration.user = request.user  # Tie it to the logged-in user
            registration.save()
            return redirect('dashboard')
    else:
        form = RegistrationForm()
    return render(request, 'events/event_form.html', {'form': form, 'title': 'New Event Registration'})

@login_required(login_url='login')
def update_event(request, pk):
    # UPDATE: Edit an existing entry safely
    registration = get_object_or_404(Registration, id=pk, user=request.user)
    if request.method == 'POST':
        form = RegistrationForm(request.POST, instance=registration)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = RegistrationForm(instance=registration)
    return render(request, 'events/event_form.html', {'form': form, 'title': 'Update Registration'})

@login_required(login_url='login')
def delete_event(request, pk):
    # DELETE: Remove an entry safely
    registration = get_object_or_404(Registration, id=pk, user=request.user)
    registration.delete()
    return redirect('dashboard')