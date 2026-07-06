from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.index, name='index'),
    
    # Authentication
    path('register/', views.RegisterView.as_view(), name='register'),
    path('login/', views.LoginView.as_view(), name='login'),
    path('logout/', views.LogoutView.as_view(), name='logout'),
    path('change-password/', views.CustomPasswordChangeView.as_view(), name='change_password'),
    
    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Subscriptions
    path('subscriptions/', views.SubscriptionListView.as_view(), name='subscription_list'),
    path('subscriptions/add/', views.SubscriptionCreateView.as_view(), name='add_subscription'),
    path('subscriptions/<int:pk>/', views.SubscriptionDetailView.as_view(), name='subscription_detail'),
    path('subscriptions/<int:pk>/edit/', views.SubscriptionUpdateView.as_view(), name='edit_subscription'),
    path('subscriptions/<int:pk>/delete/', views.SubscriptionDeleteView.as_view(), name='delete_subscription'),
    
    # Reports
    path('reports/', views.reports, name='reports'),
    
    # Export
    path('export/subscriptions/', views.export_subscriptions, name='export_subscriptions'),
    path('export/report/', views.export_report, name='export_report'),
    
    # Profile
    path('profile/', views.profile, name='profile'),
    path('profile/update/', views.update_profile, name='update_profile'),
    path('profile/settings/', views.profile_settings, name='profile_settings'),
]
