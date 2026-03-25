from django.contrib import admin
from django.urls import path, include
from bot.views import home

urlpatterns = [
    path("", home, name='home'),
    path('admin/', admin.site.urls),
    path('bot/', include('bot.urls')),
]