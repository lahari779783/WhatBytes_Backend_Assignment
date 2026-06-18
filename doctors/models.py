from django.db import models
from django.contrib.auth.models import User


class Doctor(models.Model):
    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="doctors",
    )

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    specialization = models.CharField(max_length=150)

    phone = models.CharField(max_length=15)

    email = models.EmailField(blank=True, null=True)

    experience = models.PositiveIntegerField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"