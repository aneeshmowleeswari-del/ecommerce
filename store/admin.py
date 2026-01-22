from django.contrib import admin
from.models import Product,Order,Orderitem,Profile,Cart,CartItem
# Register your models here.
admin.site.register(Product)
admin.site.register(Order)
admin.site.register(Orderitem)
admin.site.register(Profile)
admin.site.register(CartItem)
admin.site.register(Cart)
