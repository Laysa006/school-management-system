from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),  # Admin panel at /admin/
    path('api/', include('school_app.urls')),  # All our API endpoints at /api/
]