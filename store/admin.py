from django.contrib import admin
from.models import Product,order,orderitem,Profile,Cart,CartItem
# Register your models here.
admin.site.register(Product)
admin.site.register(order)
admin.site.register(orderitem)
admin.site.register(Profile)
admin.site.register(CartItem)
admin.site.register(Cart)
