from django import forms
from .models import *


class JobseekerProfileForm(forms.ModelForm):
    class Meta:
        model = JobseekerProfile
        fields = ['name', 'qualification', 'hobbies', 'skills', 'address', 'profile_field']