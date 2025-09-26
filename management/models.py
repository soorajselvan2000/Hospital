from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
from django.db import models

class UserManager(BaseUserManager):
    def create_user(self, email, password=None):
        if not email:
            raise ValueError("Users must have an email address")
        email = self.normalize_email(email)
        user = self.model(email=email)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password):
        user = self.create_user(email, password)
        user.is_admin = True
        user.is_superuser = True
        user.save(using=self._db)
        return user


GENDER = (
   ('M', 'Male'),
    ('F', 'Female'),
    ('O', 'Others')
)
class User(AbstractBaseUser):
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=250)
    age = models.IntegerField(null=True)
    address = models.TextField()
    phone_number = models.CharField(max_length=15, unique=True)
    is_superuser = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_admin = models.BooleanField(default=False)
    gender = models.CharField(max_length=10, choices=GENDER)

    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.email

    def has_perm(self, perm, obj=None):
        return True

    def has_module_perms(self, app_label):
        return True
    

class Doctor(models.Model):
    dr_name = models.CharField(max_length=20)
    dr_qualification = models.CharField(max_length=250)
    dr_experience = models.CharField(max_length=250)
    dr_department = models.CharField(max_length=250)
    dr_image = models.ImageField(upload_to='doctor_images/')
    is_enable = models.BooleanField(default=True)

    def __str__(self):
        return self.dr_name


    
class Appoinments(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor,on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    
    def __str__(self):
        return f"{self.user}"
