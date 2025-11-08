from django.db import models

# Create your models here.
class Employee(models.Model):
    name=models.CharField(max_length=200)
    place=models.CharField(max_length=200)
    designation=models.CharField(max_length=200)
    age=models.IntegerField()
    added_date=models.DateField(auto_now_add=True)