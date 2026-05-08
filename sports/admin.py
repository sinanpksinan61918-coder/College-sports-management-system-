from django.contrib import admin
from .models import EventSelection, RunningStats  # Import both models

# Register both models so they appear in the Django Admin panel
admin.site.register(EventSelection)

