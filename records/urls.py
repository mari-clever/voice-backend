from django.urls import path
from .views import SubmissionDeleteView, SubmissionListCreateView

urlpatterns = [
    path("submissions/", SubmissionListCreateView.as_view()),
    path("submissions/<int:pk>/", SubmissionDeleteView.as_view()),
]