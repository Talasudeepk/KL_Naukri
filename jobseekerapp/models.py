from django.db import models

# Create your models here.
class JobseekerProfile(models.Model):
    name = models.CharField(max_length=100)
    qualification = models.TextField(max_length=100)
    hobbies = models.TextField(max_length=200)
    skills = models.TextField(max_length=200)
    address = models.TextField(max_length=200, blank=True, default='')
    profile_field = models.ImageField(upload_to='profile_photos/')

    def __str__(self):
        return self.name
