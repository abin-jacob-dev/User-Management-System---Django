from .models import User
from django import forms


class UserForm(forms.ModelForm):
    password=forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = User
        fields='__all__'
        # exclude=['password']
class SignupForm(forms.Form):
    name=forms.CharField( max_length=254, required=True)
    email=forms.EmailField( required=True)
    password1=forms.CharField( max_length=254, required=True,widget=forms.PasswordInput)
    password2=forms.CharField( max_length=254, required=True,widget=forms.PasswordInput)
    def clean(self):
        cleaned_data=super().clean()
        p1=cleaned_data.get('password1')
        p2=cleaned_data.get('password2')
        if p1!=p2:
            raise forms.ValidationError('Passwords do not match')
        return cleaned_data
    def clean_email(self):
        email = self.cleaned_data["email"]
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('Email Already Exists')
        
        return email
    

class LoginForm(forms.Form):
    email=forms.EmailField()
    password=forms.CharField(widget=forms.PasswordInput, required=True)