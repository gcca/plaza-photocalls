"""Views module for the plaza_photocalls app.

Defines class-based views for handling photo uploads.
"""

import django.views.generic

import plaza_photocalls.forms
import plaza_photocalls.models


class UploadView(django.views.generic.FormView):
    """View for handling photo uploads.

    Renders the upload form and processes valid submissions by saving the photo and text
    to the database.
    """

    form_class = plaza_photocalls.forms.UploadForm
    template_name = "plaza_photocalls/upload.html"
    success_url = "/"

    def form_valid(self, form):
        """Handle valid form submission.

        Reads the uploaded photo file, extracts the text, creates an Upload
        model instance, and saves it to the database.

        Args:
            form: The validated form instance.

        Returns:
            HttpResponseRedirect: Redirect to the success URL.
        """
        photo_file = form.cleaned_data["photo"]
        text = form.cleaned_data["text"]
        upload = plaza_photocalls.models.Upload(
            photo=photo_file.read(), text=text
        )
        upload.save()
        return super().form_valid(form)


class CheckUploadListView(django.views.generic.ListView):
    """View for listing all uploads.

    Displays a list of all Upload instances.
    """

    model = plaza_photocalls.models.Upload
    template_name = "plaza_photocalls/upload_list.html"


class CheckUploadEditView(django.views.generic.UpdateView):
    """View for editing the checked status of an upload.

    Allows updating the checked field for a specific Upload instance.
    """

    model = plaza_photocalls.models.Upload
    fields = ["checked"]
    template_name = "plaza_photocalls/upload_edit.html"
    success_url = "/upload/list/"
