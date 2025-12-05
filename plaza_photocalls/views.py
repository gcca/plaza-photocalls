"""
Views module for the plaza_photocalls app.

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
