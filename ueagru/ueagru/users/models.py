from django.contrib.auth.models import AbstractUser
from django.db import models
from django_mongodb_backend.fields import ObjectIdAutoField

class User(AbstractUser):
    id = ObjectIdAutoField(primary_key=True)
    ROLE_CHOICES = (
        ("representative", "Representative"),
        ("teacher", "Teacher"),
        ("admin", "Admin"),
        ("office", "Office Staff"),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
