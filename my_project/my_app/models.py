from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class CustomUserModel(AbstractUser):
    pass
from django.conf import settings
user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)



class ProductModel(models.Model):
    user=models.ForeignKey(CustomUserModel, on_delete=models.CASCADE, related_name='use_name', null=True )
    name=models.CharField(max_length=100, null=True)
    category=models.CharField(max_length=100, null=True)
    location=models.CharField(max_length=100, null=True)
    date=models.DateField(null=True)
    prize=models.CharField(null=True, max_length=50)
    image=models.ImageField(upload_to='media/picture', null=True)
    
    def __str__(self):
        return f"{self.name}"
    
    
    
class studentModel(models.Model):
    name=models.CharField(max_length=100, null=True)
    department=models.CharField(max_length=200, null=True)
    image=models.ImageField(upload_to='media/picture', null=True, max_length=100,)
    def __str__(self):
        return f"{self.name}"    