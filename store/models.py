from django.db import models
from django.conf import settings
from django.utils import timezone
from django.contrib.auth.models import User
class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()
    des = models.TextField(blank=True)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    rate = models.FloatField(default=0)         
    count = models.PositiveIntegerField(default=0)  

    def __str__(self):
        return self.name
class Order(models.Model):
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    order_date=models.DateTimeField(default=timezone.now)
    def __str__(self):
        return f"order # {self.id} by{self.user.username}"
        
class orderitem(models.Model):
    order=models.ForeignKey(Order,on_delete=models.CASCADE,related_name='items')
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity=models.PositiveIntegerField(default=1)
    def __str__(self):
        return f"{self.quantity}*{self.product.name}"
class Profile(models.Model):  
    user = models.OneToOneField(User, on_delete=models.CASCADE)  
    fullname = models.CharField(max_length=50, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    phone_number1 = models.CharField(max_length=15, null=True, blank=True)  
    phone_number2 = models.CharField(max_length=15, null=True, blank=True)

    def __str__(self):
        return self.fullname if self.fullname else self.user.username
class Cart(models.Model):
    user=models.ForeignKey(User, on_delete=models.CASCADE)


    def __str__(self):
        return f"Cart of {self.user.username}"
    

    def get_total(self):
        return sum(item.product.price * item.quantity for item in self.cartitem_set.all())

    
class CartItem(models.Model):
    cart = models.ForeignKey(Cart,on_delete=models.CASCADE)
    product= models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity=models.PositiveIntegerField(default=1)


    def __str__(self):
        return f"{self.product.name} ({self.quantity})" 
    
    def get_total_price(self):
        return self.product.price * self.quantity



    
    
