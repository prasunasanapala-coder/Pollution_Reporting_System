# Anonymous Pollution Reporting System

A Django web application for anonymously reporting pollution issues as part of a B.Tech Design Thinking project.

## Features

- Anonymous pollution complaint submission without login
- Auto-generated unique Report ID for status tracking
- Public reports page showing recent complaints
- Feedback submission for resolved reports
- Admin dashboard to update statuses and delete invalid reports
- Image evidence upload support

## Tech Stack

- Backend: Django (Python)
- Frontend: HTML, CSS, Bootstrap
- Database: SQLite
- Media handling: Django media files

## Project Structure

- `reports/models.py`: PollutionReport and Feedback models
- `reports/forms.py`: Forms for report, tracking, feedback, and admin status updates
- `reports/views.py`: Core application logic and dashboard handling
- `reports/urls.py`: App routes
- `templates/`: UI templates
- `static/css/styles.css`: Custom styling

## Setup and Run

1. Open terminal in project root.
2. Activate venv (if needed):
   - PowerShell: `.\.venv\Scripts\Activate.ps1`
3. Install dependencies:
   - `pip install django pillow`
4. Create database tables:
   - `python manage.py makemigrations`
   - `python manage.py migrate`
5. Create admin user:
   - `python manage.py createsuperuser`
6. Run server:
   - `python manage.py runserver`
7. Open in browser:
   - `http://127.0.0.1:8000/`

## Admin Access

- Django Admin: `http://127.0.0.1:8000/admin/`
- Custom Dashboard: `http://127.0.0.1:8000/dashboard/`
  - Requires staff login

## Notes

- Reporter identity is always stored as `Unknown`.
- Uploaded images are saved under `media/report_images/`.
- In development mode, media is served by Django when `DEBUG=True`.
