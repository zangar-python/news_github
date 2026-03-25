from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Quantity(models.Model):
    title = models.CharField(max_length=300)
    text = models.TextField()
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title
    
class Answer(models.Model):
    quantity = models.ForeignKey(Quantity,models.CASCADE,related_name="answers")
    user = models.ForeignKey(User,models.CASCADE,related_name="author")
    
    text = models.TextField()
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.user.username