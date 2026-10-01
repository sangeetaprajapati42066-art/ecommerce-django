from django.db import models

# Create your models here.
class UserProfile(models.Model):
    username = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)
    contact_no = models.CharField(max_length=15)
    email = models.EmailField()
    pincode = models.CharField(max_length=10)
    address = models.TextField()