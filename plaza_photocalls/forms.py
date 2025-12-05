"""Forms module for the plaza_photocalls app.

Defines forms for handling user inputs, such as photo uploads.
"""

import django.forms


class UploadForm(django.forms.Form):
    """Form for uploading a photo and associated text.

    This form is used in the upload view to collect user-submitted photo files and text
    descriptions.
    """

    photo = django.forms.FileField()
    text = django.forms.CharField(widget=django.forms.Textarea)
