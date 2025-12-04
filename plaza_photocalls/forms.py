import django.forms


class UploadForm(django.forms.Form):
    photo = django.forms.FileField()
    text = django.forms.CharField(widget=django.forms.Textarea)
