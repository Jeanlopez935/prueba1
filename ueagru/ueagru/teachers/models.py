from django.db import models
from django_mongodb_backend.fields import ObjectIdAutoField
from ..users.models import User
from ..office.models import Subject, Student

class Teacher(models.Model):
    id = ObjectIdAutoField(primary_key=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    subjects = models.ManyToManyField(Subject)

    def __str__(self):
        return self.user.username

class Evaluation(models.Model):
    id = ObjectIdAutoField(primary_key=True)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    date = models.DateField()
    percentage = models.PositiveIntegerField()

    def __str__(self):
        return self.name

class Grade(models.Model):
    id = ObjectIdAutoField(primary_key=True)
    evaluation = models.ForeignKey(Evaluation, on_delete=models.CASCADE)
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='grades')
    score = models.DecimalField(max_digits=5, decimal_places=2)

    def __str__(self):
        return f"{self.student} - {self.evaluation}: {self.score}"
