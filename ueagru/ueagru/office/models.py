from django.db import models
from django_mongodb_backend.fields import ObjectIdAutoField
from ..users.models import User

class Student(models.Model):
    id = ObjectIdAutoField(primary_key=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    ci = models.CharField(max_length=20, unique=True)
    birth_date = models.DateField()
    grade = models.CharField(max_length=20)
    section = models.CharField(max_length=1)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Subject(models.Model):
    id = ObjectIdAutoField(primary_key=True)
    name = models.CharField(max_length=255)
    grade = models.CharField(max_length=20)
    section = models.CharField(max_length=1)

    def __str__(self):
        return f"{self.name} ({self.grade} '{self.section}')"
