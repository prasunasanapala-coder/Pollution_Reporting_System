from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("user/", views.home, name="user_page"),
    path("report/", views.submit_report, name="submit_report"),
    path("track/", views.track_report_by_form, name="track_report_form"),
    path("track/<str:report_id>/", views.track_report, name="track_report"),
    path("public-reports/", views.public_reports, name="public_reports"),
    path("feedback/", views.submit_feedback, name="submit_feedback"),
    path("admin-panel/", views.admin_home, name="admin_home"),
    path("admin-panel/dashboard/", views.admin_dashboard, name="admin_dashboard"),
]
