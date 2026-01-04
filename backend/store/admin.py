from django.contrib import admin
from .models import category, product, Userprofile, Order, OrderItem
# Register your models here.

admin.site.register(category)
admin.site.register(product)
admin.site.register(Userprofile)
admin.site.register(Order)
admin.site.register(OrderItem)


