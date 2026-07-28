from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError


class UserRegistrationForm(forms.Form):
    username=forms.CharField()
    email=forms.EmailField()
    password=forms.CharField(widget=forms.PasswordInput(attrs={'placeholder':'your password'}))
    def clean_email(self):
         email=self.cleaned_data['email']
         user=User.objects.filter(email=email).exists()
         if user:
             raise ValidationError('this email already exist')
         return email
