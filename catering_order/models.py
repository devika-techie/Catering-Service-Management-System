from django.db import models
from customer.models import Customer
from menu.models import Menu
# Create your models here.

class CateringOrder(models.Model):
    order_id = models.AutoField(primary_key=True)
    # cust_id = models.IntegerField()
    cust=models.ForeignKey(Customer, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    service = models.CharField(max_length=100)
    # menu_id = models.IntegerField()
    menu = models.ForeignKey(Menu, on_delete=models.CASCADE,null=True)
    status = models.CharField(max_length=45)


    class Meta:
        managed = False
        db_table = 'catering_order'
