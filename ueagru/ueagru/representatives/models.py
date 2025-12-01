from django.db import models
from django_mongodb_backend.fields import ObjectIdAutoField
from ..users.models import User
from ..office.models import Student

class Representative(models.Model):
    id = ObjectIdAutoField(primary_key=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    students = models.ManyToManyField(Student)

    def __str__(self):
        return self.user.username
