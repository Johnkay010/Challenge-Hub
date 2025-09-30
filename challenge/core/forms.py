from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Challenge, AcceptedChallenge

class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

class ChallengeForm(forms.ModelForm):
    class Meta:
        model = Challenge
        fields = ['title', 'description', 'file', 'time_limit']

