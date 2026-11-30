# Ex 02 Django ORM Web Application
## REG NO: 26015012
## Date: 30-11-2026

## AIM
To develop a Django application to manage an online food delivery platform like Zomato/Swiggy using Object Relational Mapping (ORM).



## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub

### STEP 2:
Create a new app in Django project

### STEP 3:
Enter the code for admin.py and models.py

### STEP 4:
Execute Django admin and create details for 10 books

## PROGRAM

```
admin.py

from django.contrib import admin
from .models import FoodOrder,FoodOrderAdmin
admin.site.register(FoodOrder,FoodOrderAdmin)

models.py

from django.db import models
from django.contrib import admin

class FoodOrder(models.Model):
    customer_name=models.CharField(max_length=20,help_text="Customer Name")
    food_name=models.CharField(max_length=20)
    quantity=models.IntegerField()
    price=models.IntegerField()
    order_date=models.DateTimeField(auto_now_add=True)

class FoodOrderAdmin(admin.ModelAdmin):
    list_display=('customer_name','food_name','quantity','price','order_date')
```


## OUTPUT

![Application Output](screenshots/Output.png)


## RESULT
Thus the program for creating E-commerce website database using ORM hass been executed successfully
