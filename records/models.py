from django.core.validators import RegexValidator
from django.db import models

phone_validator = RegexValidator(
    regex=r"^\+?\d{10,13}$",
    message="Phone number 10 to 13 digits irukkanum (optional + at start).",
)


class Submission(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15, validators=[phone_validator])
    file = models.FileField(upload_to="uploads/%Y/%m/")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.phone}"