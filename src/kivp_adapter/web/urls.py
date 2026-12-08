"""Root URL configuration for KIVP-adapter."""
from __future__ import annotations

from django.contrib import admin
from django.urls import path

from kivp_adapter.web.adapter_app import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("health/", views.health, name="health"),
    path("", views.dashboard, name="dashboard"),
    path("schemas/", views.schema_list, name="schema_list"),
    path("schemas/<uuid:schema_pk>/", views.schema_detail, name="schema_detail"),
    path("mappings/<uuid:mapping_pk>/test/", views.mapping_dry_run, name="mapping_dry_run"),
    path("submissions/<uuid:submission_pk>/", views.submission_detail, name="submission_detail"),
    path(
        "submissions/<uuid:submission_pk>/poll/",
        views.submission_poll_events,
        name="submission_poll_events",
    ),
    path("inbox/", views.subscriber_inbox, name="subscriber_inbox"),
    path(
        "inbox/<uuid:submission_id>/",
        views.subscriber_submission_detail,
        name="subscriber_submission_detail",
    ),
    path(
        "inbox/<uuid:submission_id>/ack/",
        views.subscriber_submission_ack,
        name="subscriber_submission_ack",
    ),
]
