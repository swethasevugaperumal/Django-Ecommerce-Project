from django.db import models
from django.contrib.auth.models import User
from django.db.models import Model

# Create your models here.
class ProfileImage(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    pic= models.ImageField(upload_to='profile/', default='mobile8.webp')

   