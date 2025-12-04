import django.db.models


class Setting(django.db.models.Model):
    layout_background = django.db.models.BinaryField()
    layout_foreground = django.db.models.BinaryField()


class Upload(django.db.models.Model):
    photo = django.db.models.BinaryField()
    text = django.db.models.TextField()
    created_at = django.db.models.DateTimeField(auto_now_add=True)
