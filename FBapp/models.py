from django.db import models


class RegisterModel(models.Model):
    fullname = models.CharField(max_length= 50)
    date_of_birth = models.DateField()
    phone_number = models.IntegerField()
    initial_deposit = models.FloatField(max_length= 100)
    monthly_income = models.FloatField(max_length= 100)
    email = models.EmailField()
    password = models.CharField(max_length= 50)
    choose =[
        ("Male","Male"),("Female","Female")
    ]
    gender = models.CharField(max_length= 10)
    address = models.TextField(max_length= 100)

class RegisterFormModel(models.Model):
    fullname = models.CharField(max_length= 50)
    usercode = models.IntegerField()
    initial_deposit = models.FloatField(max_length= 100)
    email = models.EmailField()
    password = models.CharField(max_length= 50)

class RegisterViewModel(models.Model):
    fullname = models.CharField(max_length= 50)
    username = models.CharField(max_length= 50)
    email = models.EmailField()
    password = models.CharField(max_length= 50)
