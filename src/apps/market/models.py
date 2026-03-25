from django.db import models
from django.contrib.auth import get_user_model
User = get_user_model()
# Create your models here.


class Product(models.Model):
    price = models.DecimalField(max_digits=10,decimal_places=2)
    name = models.CharField(max_length=100)
    info = models.TextField()
    is_active = models.BooleanField(default=True)
    def __str__(self):
        return f"{self.name} {self.price}$"

class Card(models.Model):
    cash = models.DecimalField(max_digits=10,decimal_places=2)
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name="cards")
    
    def __str__(self):
        return f"{self.user.username} : {self.cash}"

