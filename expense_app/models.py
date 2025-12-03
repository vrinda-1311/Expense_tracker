from django.db import models

from user_app.models import User

# Create your models here.

class Expense(models.Model):

    catogery_choice = [
                      ('Food','Food'),
                      ('Travel','Travel'),
                      ('Shopping','Shopping'),
                      ('Rent','Rent'),
                      ('Others','Others')]
    
    category = models.CharField(max_length=60,choices=catogery_choice)

    user = models.ForeignKey(User,on_delete=models.CASCADE) # to remove all the data when a user is deleted

    title = models.CharField(max_length=100)

    amount = models.DecimalField(max_digits=10,decimal_places=2)

    payment_date = models.DateField()

    created_date = models.DateField(auto_now_add=True)
    