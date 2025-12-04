from django.db import models

class Setting(models.Model):
    layout_background = models.BinaryField()
    layout_foreground = models.BinaryField()
