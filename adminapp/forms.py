from django import forms
from django.contrib.auth.hashers import make_password
from .models import Useraccount


class UserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, required=True)

    class Meta:
        model = Useraccount
        fields = ['firstname', 'lastname', 'email', 'phonenumber', 'role', 'password']

    def save(self, commit=True):
        user = super().save(commit=False)
        raw_password = self.cleaned_data.get('password')
        if raw_password:
            user.password = make_password(raw_password)
        else:
            if user.pk:
                user.password = Useraccount.objects.values_list('password', flat=True).get(pk=user.pk)
        if commit:
            user.save()
        return user


class LoginForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)
