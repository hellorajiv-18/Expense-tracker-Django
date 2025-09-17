from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

# Create your models here.
class Category(models.Model):
    CATEGORY_TYPE= (
        ('income','Income'),
        ('expense', 'Expense'),
    )
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=25,choices=CATEGORY_TYPE)
    
    def __str__(self):
        return f'{self.name} ({self.type})'

class Transaction(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    category = models.ForeignKey(Category,on_delete=models.SET_NULL,null=True,blank=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True,null=True)
    date = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f'{self.category} - {self.amount} on {self.date}'
    