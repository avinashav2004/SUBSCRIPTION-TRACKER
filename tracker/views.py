from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import PasswordChangeView
from django.contrib import messages
from django.views import View
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.db.models import Q, Sum, Count, F, DecimalField
from django.db.models.functions import TruncMonth
from django.utils.decorators import method_decorator
from django.utils import timezone
from django.http import HttpResponse
from django.urls import reverse_lazy
from datetime import datetime, timedelta
import csv
import json
from decimal import Decimal

from .models import Subscription, UserProfile
from .forms import (
    UserRegistrationForm, UserLoginForm, SubscriptionForm, 
    UserProfileUpdateForm, CustomPasswordChangeForm, UserProfileSettingsForm
)


# ==================== Authentication Views ====================

class RegisterView(View):
    """
    View for user registration.
    """
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('dashboard')
        form = UserRegistrationForm()
        return render(request, 'tracker/register.html', {'form': form})
    
    def post(self, request):
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            
            messages.success(request, 'Registration successful! You can now log in.')
            return redirect('login')
        return render(request, 'tracker/register.html', {'form': form})


class LoginView(View):
    """
    View for user login.
    """
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('dashboard')
        form = UserLoginForm()
        return render(request, 'tracker/login.html', {'form': form})
    
    def post(self, request):
        form = UserLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)
                remember_me = form.cleaned_data.get('remember_me', False)
                if not remember_me:
                    request.session.set_expiry(0)
                messages.success(request, f'Welcome back, {user.first_name or user.username}!')
                return redirect('dashboard')
            else:
                messages.error(request, 'Invalid username or password.')
        return render(request, 'tracker/login.html', {'form': form})


class LogoutView(View):
    """
    View for user logout.
    """
    def get(self, request):
        logout(request)
        messages.success(request, 'You have been logged out successfully.')
        return redirect('login')


class CustomPasswordChangeView(LoginRequiredMixin, PasswordChangeView):
    """
    View for changing password.
    """
    form_class = CustomPasswordChangeForm
    template_name = 'tracker/change_password.html'
    success_url = reverse_lazy('profile')
    login_url = 'login'
    
    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Password changed successfully!')
        return response


# ==================== Dashboard Views ====================

@login_required(login_url='login')
def dashboard(request):
    """
    View for dashboard showing subscription overview.
    """
    user = request.user
    subscriptions = Subscription.objects.filter(user=user, status='active')
    
    # Calculate statistics
    total_subscriptions = subscriptions.count()
    total_active = subscriptions.filter(status='active').count()
    
    # Calculate costs
    total_monthly_cost = Decimal('0.00')
    total_yearly_cost = Decimal('0.00')
    
    for sub in subscriptions:
        total_monthly_cost += sub.get_monthly_cost()
        total_yearly_cost += sub.get_yearly_cost()
    
    # Get upcoming renewals
    today = timezone.now().date()
    renewal_today = subscriptions.filter(renewal_date=today)
    renewal_3_days = subscriptions.filter(
        renewal_date__gte=today,
        renewal_date__lte=today + timedelta(days=3)
    ).exclude(renewal_date=today)
    first_three_days = [today + timedelta(days=i) for i in range(0, 4)]
    renewal_7_days = subscriptions.filter(
        renewal_date__gte=today,
        renewal_date__lte=today + timedelta(days=7)
    ).exclude(renewal_date__in=first_three_days)
    
    # Get recent subscriptions
    recent_subscriptions = subscriptions.order_by('-created_at')[:5]
    
    # Get most expensive subscriptions
    expensive_subscriptions = subscriptions.order_by('-cost')[:5]
    
    context = {
        'total_subscriptions': total_subscriptions,
        'total_active': total_active,
        'total_monthly_cost': total_monthly_cost,
        'total_yearly_cost': total_yearly_cost,
        'renewal_today': renewal_today,
        'renewal_3_days': renewal_3_days,
        'renewal_7_days': renewal_7_days,
        'recent_subscriptions': recent_subscriptions,
        'expensive_subscriptions': expensive_subscriptions,
    }
    
    return render(request, 'tracker/dashboard.html', context)


# ==================== Subscription Management Views ====================

@method_decorator(login_required(login_url='login'), name='dispatch')
class SubscriptionListView(ListView):
    """
    View for listing all subscriptions with search and filter.
    """
    model = Subscription
    template_name = 'tracker/subscription_list.html'
    context_object_name = 'subscriptions'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = Subscription.objects.filter(user=self.request.user)
        
        # Search by name
        search_query = self.request.GET.get('search', '')
        if search_query:
            queryset = queryset.filter(
                Q(name__icontains=search_query) | 
                Q(provider__icontains=search_query)
            )
        
        # Filter by category
        category = self.request.GET.get('category', '')
        if category:
            queryset = queryset.filter(category=category)
        
        # Filter by status
        status = self.request.GET.get('status', '')
        if status:
            queryset = queryset.filter(status=status)
        
        # Sort
        sort_by = self.request.GET.get('sort', '-created_at')
        valid_sorts = ['-created_at', 'created_at', 'cost', '-cost', 'renewal_date', '-renewal_date', 'name']
        if sort_by in valid_sorts:
            queryset = queryset.order_by(sort_by)
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Subscription.CATEGORY_CHOICES
        context['statuses'] = Subscription.STATUS_CHOICES
        context['search_query'] = self.request.GET.get('search', '')
        context['selected_category'] = self.request.GET.get('category', '')
        context['selected_status'] = self.request.GET.get('status', '')
        context['selected_sort'] = self.request.GET.get('sort', '-created_at')
        return context


@method_decorator(login_required(login_url='login'), name='dispatch')
class SubscriptionDetailView(DetailView):
    """
    View for displaying subscription details.
    """
    model = Subscription
    template_name = 'tracker/subscription_detail.html'
    context_object_name = 'subscription'
    
    def get_queryset(self):
        return Subscription.objects.filter(user=self.request.user)


@method_decorator(login_required(login_url='login'), name='dispatch')
class SubscriptionCreateView(CreateView):
    """
    View for creating a new subscription.
    """
    model = Subscription
    form_class = SubscriptionForm
    template_name = 'tracker/add_subscription.html'
    success_url = reverse_lazy('subscription_list')
    
    def form_valid(self, form):
        form.instance.user = self.request.user
        response = super().form_valid(form)
        messages.success(self.request, 'Subscription added successfully!')
        return response


@method_decorator(login_required(login_url='login'), name='dispatch')
class SubscriptionUpdateView(UpdateView):
    """
    View for editing a subscription.
    """
    model = Subscription
    form_class = SubscriptionForm
    template_name = 'tracker/edit_subscription.html'
    success_url = reverse_lazy('subscription_list')
    
    def get_queryset(self):
        return Subscription.objects.filter(user=self.request.user)
    
    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Subscription updated successfully!')
        return response


@method_decorator(login_required(login_url='login'), name='dispatch')
class SubscriptionDeleteView(DeleteView):
    """
    View for deleting a subscription.
    """
    model = Subscription
    template_name = 'tracker/delete_subscription.html'
    success_url = reverse_lazy('subscription_list')
    
    def get_queryset(self):
        return Subscription.objects.filter(user=self.request.user)
    
    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Subscription deleted successfully!')
        return super().delete(request, *args, **kwargs)


# ==================== Reports Views ====================

@login_required(login_url='login')
def reports(request):
    """
    View for displaying subscription reports and analytics.
    """
    user = request.user
    subscriptions = Subscription.objects.filter(user=user, status='active')
    
    # Calculate overall statistics
    total_monthly_cost = Decimal('0.00')
    total_yearly_cost = Decimal('0.00')
    
    for sub in subscriptions:
        total_monthly_cost += sub.get_monthly_cost()
        total_yearly_cost += sub.get_yearly_cost()
    
    # Spending by category
    category_spending = {}
    for category_code, category_name in Subscription.CATEGORY_CHOICES:
        category_subs = subscriptions.filter(category=category_code)
        monthly_cost = Decimal('0.00')
        for sub in category_subs:
            monthly_cost += sub.get_monthly_cost()
        if monthly_cost > 0:
            category_spending[category_name] = float(monthly_cost)
    
    # Most expensive subscriptions
    expensive_subs = []
    for sub in subscriptions.order_by('-cost')[:10]:
        expensive_subs.append({
            'name': sub.name,
            'provider': sub.provider,
            'category': sub.get_category_display(),
            'cost': float(sub.cost),
            'billing_cycle': sub.get_billing_cycle_display(),
            'monthly_equivalent': float(sub.get_monthly_cost()),
            'yearly_cost': float(sub.get_yearly_cost()),
        })
    
    # Subscriptions by category count
    category_count = {}
    for category_code, category_name in Subscription.CATEGORY_CHOICES:
        count = subscriptions.filter(category=category_code).count()
        if count > 0:
            category_count[category_name] = count
    
    context = {
        'total_monthly_cost': total_monthly_cost,
        'total_yearly_cost': total_yearly_cost,
        'category_spending': category_spending,
        'category_spending_json': json.dumps(category_spending),
        'expensive_subs': expensive_subs,
        'category_count': category_count,
        'category_count_json': json.dumps(category_count),
        'total_subscriptions': subscriptions.count(),
    }
    
    return render(request, 'tracker/reports.html', context)


# ==================== CSV Export Views ====================

@login_required(login_url='login')
def export_subscriptions(request):
    """
    Export all subscriptions to CSV.
    """
    user = request.user
    subscriptions = Subscription.objects.filter(user=user)
    
    # Create CSV response
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="subscriptions.csv"'
    
    writer = csv.writer(response)
    writer.writerow([
        'Name', 'Provider', 'Category', 'Cost', 'Billing Cycle', 
        'Start Date', 'Renewal Date', 'Status', 'Monthly Cost', 'Yearly Cost', 'Notes'
    ])
    
    for sub in subscriptions:
        writer.writerow([
            sub.name,
            sub.provider,
            sub.get_category_display(),
            str(sub.cost),
            sub.get_billing_cycle_display(),
            sub.start_date,
            sub.renewal_date,
            sub.get_status_display(),
            str(sub.get_monthly_cost()),
            str(sub.get_yearly_cost()),
            sub.notes or ''
        ])
    
    return response


@login_required(login_url='login')
def export_report(request):
    """
    Export expense report to CSV.
    """
    user = request.user
    subscriptions = Subscription.objects.filter(user=user, status='active')
    
    # Calculate statistics
    total_monthly_cost = Decimal('0.00')
    total_yearly_cost = Decimal('0.00')
    
    for sub in subscriptions:
        total_monthly_cost += sub.get_monthly_cost()
        total_yearly_cost += sub.get_yearly_cost()
    
    # Create CSV response
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="subscription_report_{datetime.now().strftime("%Y-%m-%d")}.csv"'
    
    writer = csv.writer(response)
    
    # Header
    writer.writerow(['Subscription Expense Report'])
    writer.writerow(['Generated on:', datetime.now().strftime('%Y-%m-%d %H:%M:%S')])
    writer.writerow([])
    
    # Summary
    writer.writerow(['Summary'])
    writer.writerow(['Total Monthly Cost:', str(total_monthly_cost)])
    writer.writerow(['Total Yearly Cost:', str(total_yearly_cost)])
    writer.writerow(['Total Active Subscriptions:', subscriptions.count()])
    writer.writerow([])
    
    # Spending by category
    writer.writerow(['Spending by Category'])
    writer.writerow(['Category', 'Monthly Cost', 'Yearly Cost', 'Count'])
    
    for category_code, category_name in Subscription.CATEGORY_CHOICES:
        category_subs = subscriptions.filter(category=category_code)
        if category_subs.exists():
            monthly = Decimal('0.00')
            yearly = Decimal('0.00')
            for sub in category_subs:
                monthly += sub.get_monthly_cost()
                yearly += sub.get_yearly_cost()
            writer.writerow([
                category_name,
                str(monthly),
                str(yearly),
                category_subs.count()
            ])
    
    return response


# ==================== User Profile Views ====================

@login_required(login_url='login')
def profile(request):
    """
    View for displaying user profile.
    """
    user = request.user
    try:
        profile = user.profile
    except UserProfile.DoesNotExist:
        profile = UserProfile.objects.create(user=user)
    
    context = {
        'profile': profile,
        'active_subscription_count': user.subscriptions.filter(status='active').count(),
        'total_subscription_count': user.subscriptions.count(),
    }
    return render(request, 'tracker/profile.html', context)


@login_required(login_url='login')
def update_profile(request):
    """
    View for updating user profile.
    """
    if request.method == 'POST':
        form = UserProfileUpdateForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
    else:
        form = UserProfileUpdateForm(instance=request.user)
    
    context = {
        'form': form,
        'title': 'Update Profile'
    }
    return render(request, 'tracker/update_profile.html', context)


@login_required(login_url='login')
def profile_settings(request):
    """
    View for profile settings.
    """
    try:
        profile = request.user.profile
    except UserProfile.DoesNotExist:
        profile = UserProfile.objects.create(user=request.user)
    
    if request.method == 'POST':
        form = UserProfileSettingsForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Settings updated successfully!')
            return redirect('profile')
    else:
        form = UserProfileSettingsForm(instance=profile)
    
    context = {
        'form': form,
        'title': 'Profile Settings'
    }
    return render(request, 'tracker/profile_settings.html', context)


# ==================== Utility Views ====================

def index(request):
    """
    View for home page.
    """
    if request.user.is_authenticated:
        return redirect('dashboard')
    return redirect('login')
