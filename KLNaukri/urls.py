from django.contrib import admin
from adminapp import views
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('adminapp.urls')),     # homepage
    path('employer/', include('employerapp.urls')),
    path('jobseeker/', include('jobseekerapp.urls')),
    path('weather1/', views.weather1, name='weather1'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
