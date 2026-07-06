from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from django.utils import timezone
from datetime import timedelta
import re
from urllib.parse import quote


KNOWN_SERVICE_DOMAINS = {
    'adobe': 'adobe.com',
    'amazon prime': 'primevideo.com',
    'apple music': 'music.apple.com',
    'apple tv': 'tv.apple.com',
    'canva': 'canva.com',
    'chatgpt': 'chatgpt.com',
    'coursera': 'coursera.org',
    'disney': 'disneyplus.com',
    'disney plus': 'disneyplus.com',
    'dropbox': 'dropbox.com',
    'figma': 'figma.com',
    'github': 'github.com',
    'google drive': 'drive.google.com',
    'hotstar': 'hotstar.com',
    'linkedin': 'linkedin.com',
    'microsoft': 'microsoft.com',
    'netflix': 'netflix.com',
    'notion': 'notion.so',
    'prime video': 'primevideo.com',
    'slack': 'slack.com',
    'spotify': 'spotify.com',
    'udemy': 'udemy.com',
    'youtube': 'youtube.com',
    'youtube premium': 'youtube.com',
    'zoom': 'zoom.us',
}


class Subscription(models.Model):
    """
    Model to store user subscription information.
    """
    
    # Category choices for subscriptions
    CATEGORY_CHOICES = [
        ('entertainment', 'Entertainment'),
        ('music', 'Music'),
        ('education', 'Education'),
        ('software', 'Software'),
        ('cloud_services', 'Cloud Services'),
        ('gaming', 'Gaming'),
        ('productivity', 'Productivity'),
        ('fitness', 'Fitness'),
        ('other', 'Other'),
    ]
    
    # Billing cycle choices
    BILLING_CYCLE_CHOICES = [
        ('monthly', 'Monthly'),
        ('quarterly', 'Quarterly'),
        ('yearly', 'Yearly'),
    ]
    
    # Status choices
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('cancelled', 'Cancelled'),
    ]
    
    # Required fields
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='subscriptions')
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='other')
    provider = models.CharField(max_length=100)
    cost = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        validators=[MinValueValidator(0.01)]
    )
    billing_cycle = models.CharField(max_length=10, choices=BILLING_CYCLE_CHOICES, default='monthly')
    start_date = models.DateField()
    renewal_date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='active')
    notes = models.TextField(blank=True, null=True)
    reminder_sent_for_renewal = models.DateField(blank=True, null=True)
    
    # Metadata fields
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Subscriptions'
        indexes = [
            models.Index(fields=['user', 'status']),
            models.Index(fields=['renewal_date']),
            models.Index(fields=['category']),
        ]
    
    def __str__(self):
        return f"{self.name} - {self.provider}"

    def logo_domain(self):
        """Return the best matching website domain for this subscription logo."""
        search_text = f"{self.name} {self.provider}".lower()
        normalized = re.sub(r'[^a-z0-9]+', ' ', search_text).strip()

        for service, domain in KNOWN_SERVICE_DOMAINS.items():
            if service in normalized:
                return domain

        candidates = [self.provider, self.name]
        for candidate in candidates:
            cleaned = candidate.strip().lower()
            cleaned = re.sub(r'^https?://', '', cleaned)
            cleaned = cleaned.split('/')[0]
            if '.' in cleaned and ' ' not in cleaned:
                return cleaned

        fallback = re.sub(r'[^a-z0-9]+', '', self.name.lower())
        return f"{fallback}.com" if fallback else ''

    def logo_url(self, size=64):
        """Build a favicon URL for the subscription service."""
        domain = self.logo_domain()
        if not domain:
            return ''
        return f"https://www.google.com/s2/favicons?domain={quote(domain)}&sz={size}"
    
    def is_renewing_today(self):
        """Check if subscription is renewing today."""
        return self.renewal_date == timezone.now().date()
    
    def is_renewing_soon(self, days=7):
        """Check if subscription is renewing within specified days."""
        today = timezone.now().date()
        renewal_threshold = today + timedelta(days=days)
        return today <= self.renewal_date <= renewal_threshold
    
    def days_until_renewal(self):
        """Calculate days until renewal."""
        today = timezone.now().date()
        if self.renewal_date > today:
            return (self.renewal_date - today).days
        return 0
    
    def get_yearly_cost(self):
        """Calculate yearly cost based on billing cycle."""
        cycle_multipliers = {
            'monthly': 12,
            'quarterly': 4,
            'yearly': 1,
        }
        multiplier = cycle_multipliers.get(self.billing_cycle, 1)
        return self.cost * multiplier
    
    def get_monthly_cost(self):
        """Calculate monthly cost based on billing cycle."""
        cycle_divisors = {
            'monthly': 1,
            'quarterly': 3,
            'yearly': 12,
        }
        divisor = cycle_divisors.get(self.billing_cycle, 1)
        return self.cost / divisor if divisor > 0 else self.cost


class UserProfile(models.Model):
    """
    Extended user profile for additional features.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    dark_mode = models.BooleanField(default=False)
    email_reminders = models.BooleanField(default=True)
    reminder_days = models.IntegerField(default=7, help_text="Days before renewal to send reminder")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username}'s Profile"
    
    class Meta:
        verbose_name_plural = 'User Profiles'
