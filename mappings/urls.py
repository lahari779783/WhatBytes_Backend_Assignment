from django.urls import path

from .views import (
    MappingListCreateView,
    MappingDetailView,
    PatientDoctorsView,
)

urlpatterns = [
    path("", MappingListCreateView.as_view()),

    path(
        "<int:patient_id>/",
        PatientDoctorsView.as_view(),
    ),

    path(
        "delete/<int:pk>/",
        MappingDetailView.as_view(),
    ),
]