from django.db import models
from manager.models import Manager
from customer.models import Customer
# Create your models here.


class Menu(models.Model):
    menu_id = models.AutoField(primary_key=True)
    item = models.CharField(max_length=50)
    price = models.CharField(max_length=50)
    image = models.CharField(max_length=300)
    #category = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'menu'

class Menucart(models.Model):
    cart_id = models.AutoField(primary_key=True)
    #menu_id = models.IntegerField()
    menu=models.ForeignKey(Menu,on_delete=models.CASCADE)
    # customer_id = models.IntegerField()
    customer=models.ForeignKey(Customer,on_delete=models.CASCADE)
    quantity = models.IntegerField()
    status = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'menucart'



class CartOrder(models.Model):
    menu_cart_id = models.AutoField(primary_key=True)
    date = models.DateField(auto_now_add=True)
    cart_id = models.CharField(max_length=45)
    # cart = models.ForeignKey(Menucart, on_delete=models.CASCADE)
    amount = models.CharField(max_length=45)
    # customer_id = models.IntegerField()
    customer=models.ForeignKey(Customer,on_delete=models.CASCADE)
    status = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'cart_order'



