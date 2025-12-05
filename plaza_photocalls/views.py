"""Views module for the plaza_photocalls app.

Defines class-based views for handling photo uploads.
"""

from __future__ import annotations

import lzma
import typing

import django.http
import django.views.generic

import plaza_photocalls.forms
import plaza_photocalls.models


class UploadView(django.views.generic.FormView):
    """View for handling photo uploads.

    Renders the upload form and processes valid submissions by saving the photo and text
    to the database.
    """

    form_class: typing.Type[plaza_photocalls.forms.UploadForm] = (
        plaza_photocalls.forms.UploadForm
    )
    template_name: str = "plaza_photocalls/upload.html"
    success_url: str = "/"

    def form_valid(
        self, form: plaza_photocalls.forms.UploadForm
    ) -> django.http.HttpResponseRedirect:
        """Handle valid form submission.

        Reads the uploaded photo file, extracts the text, creates an Upload
        model instance, and saves it to the database.

        Args:
            form: The validated form instance.

        Returns:
            HttpResponseRedirect: Redirect to the success URL.
        """
        photo_file = form.cleaned_data["photo"]
        text: str = form.cleaned_data["text"]
        photo_data = photo_file.read()
        setting = plaza_photocalls.models.Setting.objects.get(name="default")
        if len(photo_data) > setting.max_file_size:
            form.add_error(
                "photo", "File size exceeds the maximum allowed size."
            )
            return self.form_invalid(form)
        compressed_photo = lzma.compress(photo_data, preset=lzma.PRESET_EXTREME)
        upload = plaza_photocalls.models.Upload(
            photo=compressed_photo, text=text
        )
        upload.save()
        return super().form_valid(form)


class CheckUploadListView(django.views.generic.ListView):
    """View for listing all uploads.

    Displays a list of all Upload instances.
    """

    model: typing.Type[plaza_photocalls.models.Upload] = (
        plaza_photocalls.models.Upload
    )
    template_name: str = "plaza_photocalls/upload_list.html"


class CheckUploadEditView(django.views.generic.UpdateView):
    """View for editing the checked status of an upload.

    Allows updating the checked field for a specific Upload instance.
    """

    model: typing.Type[plaza_photocalls.models.Upload] = (
        plaza_photocalls.models.Upload
    )
    fields: typing.List[str] = ["checked"]
    template_name: str = "plaza_photocalls/upload_edit.html"
    success_url: str = "/upload/list/"
