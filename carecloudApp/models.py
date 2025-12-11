from django.db import models

# Create your models here.
class patient(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    address = models.CharField(max_length=255)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    medicalHistory = models.TextField(

    )

    def __str__(self):
        return self.name


class Appointment(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=10)
    date = models.DateTimeField()
    department = models.CharField(max_length=50)
    doctor = models.CharField(max_length=100, default='',blank=True)
    message = models.TextField(default='', blank=True)
    status = models.CharField(max_length=50, default='Pending')
     
    def __str__(self):
        return f"{self.name} - {self.date}"