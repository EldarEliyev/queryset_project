from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_active =  models.BooleanField(default=True)
    stock = models.IntegerField(default=0)


    def __str__(self):
        return f"{self.name} - {self.price} AZN"
    
