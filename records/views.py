from rest_framework.generics import DestroyAPIView, ListCreateAPIView
from rest_framework.parsers import FormParser, MultiPartParser

from .models import Submission
from .serializers import SubmissionSerializer


class SubmissionListCreateView(ListCreateAPIView):
    queryset = Submission.objects.all()
    serializer_class = SubmissionSerializer
    parser_classes = [MultiPartParser, FormParser]


class SubmissionDeleteView(DestroyAPIView):
    queryset = Submission.objects.all()
    serializer_class = SubmissionSerializer

    def perform_destroy(self, instance):
        instance.file.delete(save=False)  # disk la irunthum file delete
        instance.delete()