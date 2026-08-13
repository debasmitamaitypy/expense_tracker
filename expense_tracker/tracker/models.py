from django.db import models

# Create your models here.
class Customer(models.Model):

    name = models.CharField(max_length=100)

    email = models.EmailField(unique=True)
    def __str__(self):
        return self.name
class EmailOTP(models.Model):
   email = models.EmailField()
   otp = models.CharField(max_length=6)
   created_at = models.DateTimeField(auto_now_add=True)
   def __str__(self):
        return self.email
