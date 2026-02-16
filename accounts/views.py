from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .forms import UserRegistrationForm


def register_view(request):
    """User registration view"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            
            # Auto-login the user after registration
            # Verify the user can be authenticated with the password
            password = form.cleaned_data.get('password1')
            authenticated_user = authenticate(request, username=username, password=password)
            
            if authenticated_user is not None:
                login(request, authenticated_user)
                messages.success(request, f'Account created successfully! Welcome, {username}!')
                return redirect('dashboard')
            else:
                # If auto-login fails, redirect to login page
                messages.success(request, f'Account created for {username}! Please log in.')
                return redirect('login')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    """User login view"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        
        if not username or not password:
            messages.error(request, 'Please provide both username and password.')
            return render(request, 'accounts/login.html')
        
        # Try to authenticate
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            if user.is_active:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                return redirect('dashboard')
            else:
                messages.error(request, 'Your account is inactive. Please contact support.')
        else:
            # Check if user exists to provide better error message
            from django.contrib.auth.models import User
            try:
                User.objects.get(username=username)
                messages.error(request, 'Invalid password. Please try again.')
            except User.DoesNotExist:
                messages.error(request, 'Invalid username. Please check your username or register a new account.')
    
    return render(request, 'accounts/login.html')


def logout_view(request):
    """User logout view - accepts GET requests"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')

