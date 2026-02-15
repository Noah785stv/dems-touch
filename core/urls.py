"""
URL configuration for core project.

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
from django.urls import path, re_path
from portfolio.views import home
from django.conf import settings
from django.views.static import serve
from django.conf.urls.static import static
from portfolio.views import home, contact, all_projects, philosophie
# from portfolio.views import home, contact, all_projects, philosophie, create_admin_temp


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('contact/', contact, name='contact'),
    path('projets/', all_projects, name='all_projects'),
    path('philosophie/', philosophie, name='philosophie'),
    # path('secret-admin-creation/', create_admin_temp), # L'URL secrète
    # --- L'ASTUCE MAGIQUE POUR LES IMAGES ---
    # Cela force Django à servir les images uploadées même en ligne
    re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)