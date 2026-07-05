"""
URL configuration for shariahfintech_backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
]

"""
AmaPay — Main URL Configuration
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerUIView, SpectacularRedocView

API = 'api/v1/'

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),

    # API Schema & Docs
    path(f'{API}schema/',  SpectacularAPIView.as_view(),        name='schema'),
    path(f'{API}docs/',    SpectacularSwaggerUIView.as_view(url_name='schema'), name='swagger-ui'),
    path(f'{API}redoc/',   SpectacularRedocView.as_view(url_name='schema'),     name='redoc'),

    # Application endpoints
    path(f'{API}auth/',             include('apps.accounts.urls')),
    path(f'{API}wallet/',           include('apps.wallet.urls')),
    path(f'{API}transactions/',     include('apps.transactions.urls')),
    path(f'{API}budgets/',          include('apps.budgets.urls')),
    path(f'{API}savings/',          include('apps.savings.urls')),
    path(f'{API}islamic-finance/',  include('apps.islamic_finance.urls')),
    path(f'{API}cards/',            include('apps.cards.urls')),
    path(f'{API}rewards/',          include('apps.rewards.urls')),
    path(f'{API}notifications/',    include('apps.notifications.urls')),
    path(f'{API}learning/',         include('apps.learning.urls')),
    path(f'{API}community/',        include('apps.community.urls')),
    path(f'{API}reports/',          include('apps.reports.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)