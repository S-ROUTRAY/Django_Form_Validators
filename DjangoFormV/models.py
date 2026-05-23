from django.db import models



# Create your models here.
class Contact(models.Model):
    name=models.CharField()
    age=models.IntegerField()
    email=models.EmailField()
    password=models.CharField()
    DOB=models.DateField()
    gender=models.CharField()
    address=models.CharField()
    mob=models.CharField(max_length=10,default='8520060454')
    courses=models.CharField()