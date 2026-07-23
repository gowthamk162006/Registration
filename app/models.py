from django.db import models

# Create your models here.

class logins(models.Model):
    fname = models.CharField(max_length=30,default='')
    email = models.CharField(max_length=100,default='')
    phone = models.IntegerField(null=True, blank=True)
    date = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=20,default='')
    username = models.CharField(max_length=100, default='')
    password = models.CharField(max_length=100,default='')

    

class normal(models.Model):
    Name=models.CharField(max_length=30, default='')
    Pass=models.CharField(max_length=30,default="")
    Address=models.CharField(max_length=100,default='')
    Mail=models.CharField(max_length=50,default='')


class register(models.Model):
    Fname=models.CharField(max_length=100,default="")
    Email=models.CharField(max_length=100,default="")
    Phone=models.CharField(max_length=100,default="")
    Date=models.CharField(max_length=100,default="")
    Gender=models.CharField(max_length=100,default="")
    Username=models.CharField(max_length=100,default="")
    Password=models.CharField(max_length=100,default="")



class over(models.Model):
    Name=models.CharField(max_length=100,default='')
    Email=models.CharField(max_length=100,default='')
    Phone=models.CharField(max_length=100,default='')
    Username=models.CharField(max_length=100,default='')
    Password=models.CharField(max_length=100,default='')


