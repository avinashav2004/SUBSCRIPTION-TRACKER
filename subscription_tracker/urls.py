"""
URL configuration for subscription_tracker project.

Dei idhu dhaan da namma project oda "traffic police" file 🚦
Yaravathu browser la /login/ , /dashboard/ nu type pannuna, 
adha epdi `tracker/views.py` la irukura function kitta anupanum nu 
indha `urlpatterns` list la dhan ezhudhi vachurupen.

Full info: https://docs.djangoproject.com/en/6.0/topics/http/urls/

Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin  # Django admin panel ku
from django.urls import path, include  # path = oru URL, include = vera app oda urls ah serka
from django.conf import settings  # settings.py la irukura MEDIA_URL, STATIC_URL eduka
from django.conf.urls.static import static # Development la image, css file serve panna

# Idhu dhaan main URL list. Mela irundhu keela varisaiya check aagum
urlpatterns = [
    path('admin/', admin.site.urls), # /admin/ nu vandha Django admin page ku pogum
    path('', include('tracker.urls')), # / nu empty ah irundha, tracker app oda urls.py file ku anupidu
                                       # adhula dhaan home, login, dashboard lam irukum
]

# Serve media files during development
# DEBUG = True irundha mattum dhaan idhu work aagum
# User upload pannura image, CSS, JS file ah local la kaatradhuku
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) # /media/ files ku
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT) # /static/ files ku