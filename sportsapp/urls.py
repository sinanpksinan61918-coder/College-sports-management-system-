from django.contrib import admin
from django.urls import path, include  # Include function for including app URLs

urlpatterns = [
    path('admin/', admin.site.urls),  # Admin panel URL
    path('', include('sports.urls')),
     # This will include your app's URLs
]
      # This line includes the URLs from your 'sports' app

