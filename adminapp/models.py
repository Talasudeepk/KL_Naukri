from django.contrib.auth.models import User
from django.db import models

class Useraccount(models.Model):
    ROLE_CHOICES = [
        ('employee', 'Employee'),
        ('jobseeker', 'JobSeeker'),
    ]

    firstname = models.CharField(max_length=100, null=True, blank=True)
    lastname = models.CharField(max_length=100, null=True, blank=True)
    email = models.EmailField(primary_key=True)
    phonenumber = models.CharField(max_length=15)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    password = models.CharField(max_length=128)

    def __str__(self):
        return self.firstname

    class Meta:
        db_table = "adminapp_useraccounts"
