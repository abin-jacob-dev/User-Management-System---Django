from django.db import models
from django.contrib.auth.hashers import make_password, check_password


# Create your models here.         
class User(models.Model):
    name = models.CharField(max_length=250)
    email = models.EmailField(max_length=254)
    password = models.CharField(max_length=254)
    is_active = models.BooleanField(default=True)
    is_admin = models.BooleanField(default=False)
    def set_password(self,raw_password):
        self.password=make_password(raw_password)
        self.save()
    def __str__(self):
        return self.name
    
# class SignupForm(models.Model):
#     name=models.CharField( max_length=250)
#     emai=models.EmailField(max_length=254)
#     password1 = models.CharField(max_length=254)
#     password2 = models.CharField(max_length=254)