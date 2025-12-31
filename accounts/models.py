from django.db import models
from .manager import UserManager
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from books.models import Department 

# Create your models here.
class CustomUser(AbstractUser):
    username=None
    first_name=None
    last_name=None
    email=models.EmailField(max_length=100, unique=True)
    name=models.CharField(max_length=100)
    phone=models.CharField(max_length=20, unique=True)
    user_type= models.CharField(max_length=30, blank=True, null=True)
    email_is_verified=models.BooleanField(default=False,null=True)

    
    USERNAME_FIELD='email'
    REQUIRED_FIELDS=['name','phone']
    objects=UserManager()
    def __str__(self):
        return f'{self.name} - {self.email}'

class TeacherProfile(models.Model):
    name=models.CharField(max_length=100)
    service_id=models.CharField(max_length=20)
    designation=models.CharField(max_length=50)
    department=models.OneToOneField(Department,on_delete=models.CASCADE,blank=True,null=True)
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        blank=True,
        null=True,
    )
    image=models.ImageField(upload_to='media/',blank=True,null=True)

class StudentProfile(models.Model):
    name=models.CharField(max_length=100)
    roll=models.CharField(max_length=20)
    library_card_no=models.CharField(max_length=20)
    session=models.CharField(max_length=20)
    department=models.OneToOneField(Department,on_delete=models.CASCADE,blank=True,null=True)
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        blank=True,
        null=True,
    )
    image=models.ImageField(upload_to='media/',blank=True,null=True)
