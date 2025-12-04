import django.urls

import plaza_photocalls.views

urlpatterns = [
    django.urls.path(
        "upload/", plaza_photocalls.views.UploadView.as_view(), name="upload"
    ),
]
