from django import forms
from .models import UserDetails

class SignupForm(forms.ModelForm):
    Username = forms.CharField(
        max_length=50,
        label="Name / Username",
        widget=forms.TextInput(attrs={'placeholder': 'Enter your name or username'})
    )
    Email = forms.EmailField(
        label="Email Address",
        widget=forms.EmailInput(attrs={'placeholder': 'Enter your email'})
    )
    Password = forms.CharField(
        max_length=12,
        label="Password",
        widget=forms.PasswordInput(attrs={'placeholder': 'Enter password (max 12 chars)'})
    )

    class Meta:
        model = UserDetails
        fields = ['Username', 'Email', 'Password']

    def clean_Email(self):
        email = self.cleaned_data.get('Email')
        if UserDetails.objects.filter(Email=email).exists():
            raise forms.ValidationError("A user with this email address already exists.")
        return email

    def clean_Password(self):
        password = self.cleaned_data.get('Password')
        if len(password) > 12:
            raise forms.ValidationError("Password cannot exceed 12 characters.")
        return password


class LoginForm(forms.Form):
    Email = forms.EmailField(
        label="Email Address",
        widget=forms.EmailInput(attrs={'placeholder': 'Enter your email'})
    )
    Password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={'placeholder': 'Enter password'})
    )
