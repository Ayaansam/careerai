from django.urls import path

from . import views

app_name = "core"

urlpatterns = [
    path("", views.home, name="home"),
    path("assessment/", views.assessment, name="assessment"),
    path("report/<int:assessment_id>/", views.report, name="report"),
    path("history/", views.history, name="history"),
    path("analytics/", views.analytics, name="analytics"),
    path("assistant/", views.assistant, name="assistant"),
]
