from django.db import models
from django.contrib.auth.models  import AbstractUser

class  CustomUser(AbstractUser):
    city=models.CharField(max_length=100,null=True)
    email=models.EmailField(null=True)
    def __str__(self):
        return self.username
    






class ProductModel(models.Model):
    name=models.CharField(max_length=500,null=True)
    description=models.TextField(null=True)
    price=models.DecimalField(max_digits=5,decimal_places=2,null=True)
    qty=models.IntegerField(null=True)
    product_image=models.ImageField(upload_to='Picture',null=True)
    production_date=models.DateField(null=True)
    created_at=models.DateField(auto_now_add=True,null=True)
    total_amount=models.IntegerField(null=True)
    def __str__(self):
        return self.name
    





