import os
from rest_framework import serializers
from .models import Submission

MAX_SIZE = 5 * 1024 * 1024  # 5 MB
ALLOWED_EXT = {".pdf", ".png", ".jpg", ".jpeg", ".doc", ".docx", ".txt"}


class SubmissionSerializer(serializers.ModelSerializer):
    file_name = serializers.SerializerMethodField()

    class Meta:
        model = Submission
        fields = ["id", "name", "phone", "file", "file_name", "created_at"]
        read_only_fields = ["id", "created_at", "file_name"]

    def get_file_name(self, obj):
        return os.path.basename(obj.file.name)

    def validate_name(self, value):
        value = value.strip()
        if len(value) < 2:
            raise serializers.ValidationError("Name kamiya 2 characters irukkanum.")
        return value

    def validate_file(self, f):
        ext = os.path.splitext(f.name)[1].lower()
        if ext not in ALLOWED_EXT:
            raise serializers.ValidationError(
                f"Intha file type allowed illa. Allowed: {', '.join(sorted(ALLOWED_EXT))}"
            )
        if f.size > MAX_SIZE:
            raise serializers.ValidationError("File size 5MB ku mela irukka koodadhu.")
        return f