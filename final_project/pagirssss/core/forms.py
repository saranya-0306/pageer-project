from django import forms
from .models import User, Donation

class RegisterForm(forms.ModelForm):
    class Meta:
        model = User
        fields = '__all__'

class DonationForm(forms.ModelForm):
    class Meta:
        model = Donation
        fields = '__all__'