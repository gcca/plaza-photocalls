"""Models module for the plaza_photocalls app.

Defines database models for settings and uploads.
"""

from __future__ import annotations

import django.db.models


class Setting(django.db.models.Model):
    """Model representing layout settings for the plaza photocalls app.

    Stores binary data for background and foreground layouts.
    """

    layout_background = django.db.models.BinaryField()
    layout_foreground = django.db.models.BinaryField()


class Upload(django.db.models.Model):
    """Model representing a user-uploaded photo with text.

    Tracks the photo binary data, associated text, and creation timestamp.
    """

    photo = django.db.models.BinaryField()
    text = django.db.models.TextField()
    created_at = django.db.models.DateTimeField(auto_now_add=True)
    checked = django.db.models.BooleanField(default=False)
