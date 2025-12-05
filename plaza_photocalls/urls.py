"""URL configuration for the plaza_photocalls app.

Defines the URL patterns for photo upload functionality.
"""

from __future__ import annotations

import typing

import django.urls

import plaza_photocalls.views

urlpatterns: typing.List[django.urls.URLPattern] = [
    django.urls.path(
        "upload/", plaza_photocalls.views.UploadView.as_view(), name="upload"
    ),
    django.urls.path(
        "upload/list/",
        plaza_photocalls.views.CheckUploadListView.as_view(),
        name="upload_list",
    ),
    django.urls.path(
        "upload/<int:pk>/edit/",
        plaza_photocalls.views.CheckUploadEditView.as_view(),
        name="upload_edit",
    ),
]
