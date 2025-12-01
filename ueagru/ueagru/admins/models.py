from django.db import models
from django_mongodb_backend.fields import ObjectIdAutoField
from ..users.models import User
from ..office.models import Student

class Admin(models.Model):
    id = ObjectIdAutoField(primary_key=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.user.username

class Payment(models.Model):
    id = ObjectIdAutoField(primary_key=True)
    STATUS_CHOICES = (
        ("pending", "Pending"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
    )

    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    concept = models.CharField(max_length=255)
    amount_usd = models.DecimalField(max_digits=10, decimal_places=2)
    amount_bs = models.DecimalField(max_digits=10, decimal_places=2)
    bcv_rate = models.DecimalField(max_digits=10, decimal_places=2)
    receipt = models.ImageField(upload_to="receipts/")
    reference_number = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=20)
    email = models.EmailField()
    billing_name = models.CharField(max_length=255)
    rif = models.CharField(max_length=20)
    fiscal_address = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    admin_notes = models.TextField(blank=True, null=True)
    reported_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment for {self.student}: {self.concept}"
