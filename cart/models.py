
from django.db import models
from product.models import ProductsModel
from django.contrib.auth.models import User

# Create your models here.

class CartModel(models.Model):
    product = models.ForeignKey(ProductsModel,on_delete=models.CASCADE)
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    cquantity = models.IntegerField(default=1)
    total_price = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
