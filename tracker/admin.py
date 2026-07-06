from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from django.utils.html import format_html
from .models import Subscription, UserProfile


@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    """
    Admin interface for Subscription model.
    """
    list_display = ('name', 'provider', 'category', 'cost_display', 'billing_cycle', 'renewal_date', 'status_badge', 'created_at')
    list_filter = ('category', 'status', 'billing_cycle', 'created_at')
    search_fields = ('name', 'provider', 'user__username', 'user__email')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-created_at',)
    
    fieldsets = (
        ('User', {
            'fields': ('user',)
        }),
        ('Subscription Information', {
            'fields': ('name', 'provider', 'category', 'cost', 'billing_cycle', 'status')
        }),
        ('Dates', {
            'fields': ('start_date', 'renewal_date')
        }),
        ('Additional Information', {
            'fields': ('notes',),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def cost_display(self, obj):
        """Display cost with currency symbol."""
        return f"\u20b9{obj.cost}"
    cost_display.short_description = "Cost"
    
    def status_badge(self, obj):
        """Display status as colored badge."""
        if obj.status == 'active':
            color = 'green'
            label = 'Active'
        else:
            color = 'red'
            label = 'Cancelled'
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 10px; border-radius: 3px;">{}</span>',
            color, label
        )
    status_badge.short_description = "Status"
    
    def get_queryset(self, request):
        """Filter subscriptions by user if not superuser."""
        qs = super().get_queryset(request)
        if not request.user.is_superuser:
            qs = qs.filter(user=request.user)
        return qs
    
    def save_model(self, request, obj, form, change):
        """Set user to current user when creating new subscription."""
        if not change:
            obj.user = request.user
        super().save_model(request, obj, form, change)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    """
    Admin interface for UserProfile model.
    """
    list_display = ('user', 'email_reminders', 'reminder_days', 'dark_mode', 'created_at')
    list_filter = ('email_reminders', 'dark_mode', 'created_at')
    search_fields = ('user__username', 'user__email')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('User', {
            'fields': ('user',)
        }),
        ('Preferences', {
            'fields': ('dark_mode', 'email_reminders', 'reminder_days')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        """Filter profiles by user if not superuser."""
        qs = super().get_queryset(request)
        if not request.user.is_superuser:
            qs = qs.filter(user=request.user)
        return qs


class SubscriptionInline(admin.TabularInline):
    """
    Inline admin for Subscription model to display in User admin.
    """
    model = Subscription
    extra = 0
    fields = ('name', 'provider', 'cost', 'billing_cycle', 'status', 'renewal_date')
    readonly_fields = ('created_at',)


class UserProfileInline(admin.StackedInline):
    """
    Inline admin for UserProfile model to display in User admin.
    """
    model = UserProfile
    extra = 0
    fields = ('dark_mode', 'email_reminders', 'reminder_days')


class CustomUserAdmin(BaseUserAdmin):
    """
    Customized User admin with subscription and profile inlines.
    """
    inlines = [UserProfileInline, SubscriptionInline]
    list_display = ('username', 'email', 'first_name', 'last_name', 'subscription_count', 'is_active', 'is_staff')
    
    def subscription_count(self, obj):
        """Display count of active subscriptions."""
        count = obj.subscriptions.filter(status='active').count()
        return format_html(
            '<span style="background-color: #417690; color: white; padding: 3px 8px; border-radius: 3px;">{}</span>',
            count
        )
    subscription_count.short_description = "Active Subscriptions"


# Unregister the original User admin and register our customized version
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)

# Customize admin site
admin.site.site_header = "Subscription Tracker Admin"
admin.site.site_title = "Subscription Tracker"
admin.site.index_title = "Welcome to Subscription Tracker Administration"
