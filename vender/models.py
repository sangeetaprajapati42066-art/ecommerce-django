from django.db import models

# Create your models here.

class VenderProfile(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    contact_no = models.CharField(max_length=15)
   
    def __str__(self):
        return self.name