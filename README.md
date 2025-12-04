# Plaza Photocalls 📸

A Django app for managing photocall settings and uploads. This app allows users to configure layout backgrounds and foregrounds, and upload photos with accompanying text.

## Features ✨

- **Settings Management**: Store binary data for layout backgrounds and foregrounds.
- **Upload Functionality**: Upload photos (stored as binary data) with text descriptions.
- **Form Handling**: User-friendly forms for uploads using Django's FormView.
- **Template Integration**: Uses custom templates for rendering upload forms.

## Installation 🛠️

This is a Django app, so to use it in your Django project:

1. **Clone or Download the App**:
   - Add the `plaza_photocalls` folder to your Django project's root directory, or install it as a package if available.

2. **Add to INSTALLED_APPS**:
   - In your Django project's `settings.py`, add `'plaza_photocalls'` to the `INSTALLED_APPS` list:
     ```python
     INSTALLED_APPS = [
         # ... other apps
         'plaza_photocalls',
     ]
     ```

3. **Configure URLs**:
   - Include the app's URLs in your project's main `urls.py`:
     ```python
     from django.urls import include, path

     urlpatterns = [
         # ... other paths
         path('photocalls/', include('plaza_photocalls.urls')),
     ]
     ```

4. **Run Migrations**:
   - Apply the database migrations:
     ```bash
     python manage.py makemigrations plaza_photocalls
     python manage.py migrate
     ```

5. **Templates**:
   - Ensure you have a template directory structure like `plaza_photocalls/templates/plaza_photocalls/upload.html`. Create this file with your desired HTML for the upload form.

6. **Static Files and Media**:
   - Configure static and media files in `settings.py` if needed for file uploads.

7. **Run the Server**:
   - Start your Django development server:
     ```bash
     python manage.py runserver
     ```
   - Access the upload view at `http://localhost:8000/photocalls/upload/`.

## Models 📊

### Class Diagram (Mermaid)
