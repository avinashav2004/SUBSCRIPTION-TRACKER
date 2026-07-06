from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, PasswordChangeForm
from django.core.exceptions import ValidationError
from .models import Subscription, UserProfile


class UserRegistrationForm(UserCreationForm):
    """
    Form for user registration with email field.
    """
    email = forms.EmailField(
        label="Email Address",
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your email'
        })
    )
    first_name = forms.CharField(
        max_length=30,
        required=False,
        label="First Name",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your first name'
        })
    )
    last_name = forms.CharField(
        max_length=30,
        required=False,
        label="Last Name",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your last name'
        })
    )
    username = forms.CharField(
        max_length=150,
        label="Username",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter a username'
        })
    )
    password1 = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter a strong password'
        })
    )
    password2 = forms.CharField(
        label="Confirm Password",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm your password'
        })
    )
    
    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'password1', 'password2')
    
    def clean_email(self):
        """Validate that email is unique."""
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise ValidationError("This email address is already registered.")
        return email
    
    def clean_username(self):
        """Validate that username is unique."""
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            raise ValidationError("This username is already taken.")
        return username


class UserLoginForm(forms.Form):
    """
    Form for user login.
    """
    username = forms.CharField(
        max_length=150,
        label="Username",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your username'
        })
    )
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your password'
        })
    )
    remember_me = forms.BooleanField(
        required=False,
        label="Remember me",
        widget=forms.CheckboxInput(attrs={
            'class': 'form-check-input'
        })
    )


class UserProfileUpdateForm(forms.ModelForm):
    """
    Form for updating user profile information.
    """
    email = forms.EmailField(
        label="Email Address",
        widget=forms.EmailInput(attrs={
            'class': 'form-control'
        })
    )
    first_name = forms.CharField(
        max_length=30,
        required=False,
        label="First Name",
        widget=forms.TextInput(attrs={
            'class': 'form-control'
        })
    )
    last_name = forms.CharField(
        max_length=30,
        required=False,
        label="Last Name",
        widget=forms.TextInput(attrs={
            'class': 'form-control'
        })
    )
    
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email')


class CustomPasswordChangeForm(PasswordChangeForm):
    """
    Custom password change form with Bootstrap styling.
    """
    old_password = forms.CharField(
        label="Current Password",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your current password'
        })
    )
    new_password1 = forms.CharField(
        label="New Password",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your new password'
        })
    )
    new_password2 = forms.CharField(
        label="Confirm New Password",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm your new password'
        })
    )


class SubscriptionForm(forms.ModelForm):
    """
    Form for creating and editing subscriptions.
    """
    start_date = forms.DateField(
        label="Start Date",
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date'
        })
    )
    renewal_date = forms.DateField(
        label="Renewal Date",
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date'
        })
    )
    
    class Meta:
        model = Subscription
        fields = ('name', 'provider', 'category', 'cost', 'billing_cycle', 'start_date', 'renewal_date', 'status', 'notes')
        labels = {
            'name': 'Subscription Name',
            'provider': 'Provider/Service',
            'category': 'Category',
            'cost': 'Cost',
            'billing_cycle': 'Billing Cycle',
            'start_date': 'Start Date',
            'renewal_date': 'Renewal Date',
            'status': 'Status',
            'notes': 'Notes',
        }
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Netflix, Spotify, etc.'
            }),
            'provider': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Netflix Inc., Spotify AB, etc.'
            }),
            'category': forms.Select(attrs={
                'class': 'form-select'
            }),
            'cost': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter cost',
                'step': '0.01',
                'min': '0.01'
            }),
            'billing_cycle': forms.Select(attrs={
                'class': 'form-select'
            }),
            'status': forms.Select(attrs={
                'class': 'form-select'
            }),
            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Add any notes about this subscription',
                'rows': 3
            }),
        }
    
    def clean(self):
        """Validate form data."""
        cleaned_data = super().clean()
        start_date = cleaned_data.get('start_date')
        renewal_date = cleaned_data.get('renewal_date')
        cost = cleaned_data.get('cost')
        
        # Validate renewal date is after start date
        if start_date and renewal_date:
            if renewal_date <= start_date:
                raise ValidationError("Renewal date must be after the start date.")
        
        # Validate cost is not negative (additional validation)
        if cost and cost < 0.01:
            raise ValidationError("Cost must be greater than zero.")
        
        return cleaned_data


class UserProfileSettingsForm(forms.ModelForm):
    """
    Form for user profile settings.
    """
    class Meta:
        model = UserProfile
        fields = ('dark_mode', 'email_reminders', 'reminder_days')
        labels = {
            'dark_mode': 'Dark Mode',
            'email_reminders': 'Email Reminders',
            'reminder_days': 'Days Before Renewal for Reminder',
        }
        widgets = {
            'dark_mode': forms.CheckboxInput(attrs={
                'class': 'form-check-input',
                'id': 'dark-mode-toggle'
            }),
            'email_reminders': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
            'reminder_days': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '1',
                'max': '30'
            }),
        }
