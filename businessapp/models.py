from django.db import models

# Create your models here.

class SendMessage(models.Model):
    name=models.CharField(max_length=200)
    email=models.EmailField()
    subject=models.CharField(max_length=300)
    phone=models.IntegerField()
    message=models.TextField()
    