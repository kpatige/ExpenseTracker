"""
Test script to verify user registration and login functionality.
Run this with: python manage.py shell < test_registration.py
Or run: python manage.py shell and paste the code.
"""

import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'expense_tracker.settings')
django.setup()

from django.contrib.auth.models import User
from accounts.forms import UserRegistrationForm

# Test data
test_data = {
    'username': 'testuser123',
    'email': 'test@example.com',
    'password1': 'testpass123',
    'password2': 'testpass123',
}

# Clean up any existing test user
User.objects.filter(username='testuser123').delete()

# Test form
form = UserRegistrationForm(data=test_data)
print(f"Form is valid: {form.is_valid()}")
if not form.is_valid():
    print(f"Form errors: {form.errors}")
else:
    # Save user
    user = form.save()
    print(f"User created: {user.username}")
    print(f"User email: {user.email}")
    print(f"User is_active: {user.is_active}")
    print(f"User has usable password: {user.has_usable_password()}")
    
    # Test authentication
    from django.contrib.auth import authenticate
    auth_user = authenticate(username='testuser123', password='testpass123')
    if auth_user:
        print("✅ Authentication successful!")
    else:
        print("❌ Authentication failed!")
        print(f"Password hash: {user.password[:50]}...")
    
    # Clean up
    user.delete()
    print("Test user deleted.")

