from django.db import models
from django.contrib.auth.hashers import make_password, check_password

class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=10)
    password = models.CharField(max_length=255)

    def save(self,*args,**kwargs):
        if not self.password.startswith('pbkdf2'):
            self.password = make_password(self.password)
        super().save(*args,**kwargs)

    def check_password_custom(self, p):
        return check_password(p, self.password)
class Donation(models.Model):
    CATEGORY = (
        ('FOOD','Food'),
        ('CLOTHES','Clothes'),
        ('ELECTRONICS','Electronics'),
        ('MONEY','Money')
    )

    donor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='donations_given')

    category = models.CharField(max_length=20, choices=CATEGORY)
    quantity = models.CharField(max_length=50)
    condition = models.CharField(max_length=100)

    pickup_address = models.TextField()
    pickup_time = models.DateTimeField()

    expiry_time = models.DateTimeField(null=True, blank=True)

    status = models.CharField(max_length=20, default='CREATED')

    accepted_by = models.ForeignKey(
        User,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='donations_accepted'
    )
class Notification(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    message = models.TextField()