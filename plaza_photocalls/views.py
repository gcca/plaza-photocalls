import django.views.generic

import plaza_photocalls.forms
import plaza_photocalls.models


class UploadView(django.views.generic.FormView):
    form_class = plaza_photocalls.forms.UploadForm
    template_name = "plaza_photocalls/upload.html"
    success_url = "/"

    def form_valid(self, form):
        photo_file = form.cleaned_data["photo"]
        text = form.cleaned_data["text"]
        upload = plaza_photocalls.models.Upload(
            photo=photo_file.read(), text=text
        )
        upload.save()
        return super().form_valid(form)
