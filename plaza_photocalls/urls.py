"""
URL configuration for the plaza_photocalls app.

Defines the URL patterns for photo upload functionality.
"""
import django.urls

import plaza_photocalls.views

urlpatterns = [
    django.urls.path(
        "upload/", plaza_photocalls.views.UploadView.as_view(), name="upload"
    ),
]
