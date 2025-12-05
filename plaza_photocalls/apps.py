"""
Configuration module for the plaza_photocalls Django app.

Defines the app configuration, including default auto field and app name.
"""
import django.apps


class PlazaPhotocallsConfig(django.apps.AppConfig):
    """Configuration class for the plaza_photocalls Django app.

    This app handles photo uploads and related settings for plaza photocalls.
    """

    default_auto_field = "django.db.models.BigAutoField"
    name = "plaza_photocalls"
