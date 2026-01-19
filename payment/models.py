from django.db import models
from customer.models import Customer
from event_schedule.models import EventSchedule
from catering_order.models import CateringOrder
from menu.models import CartOrder
# Create your models here.


class Payment(models.Model):
    pay_id = models.AutoField(primary_key=True)
    # cust_id = models.IntegerField()
    cust = models.ForeignKey(Customer, on_delete=models.CASCADE)
    # order_id = models.IntegerField()
    order = models.ForeignKey(CateringOrder, on_delete=models.CASCADE,null=True)
    cart_order = models.ForeignKey(CartOrder, on_delete=models.CASCADE,null=True)
    # event_id = models.IntegerField()
    event = models.ForeignKey(EventSchedule, on_delete=models.CASCADE,null=True)
    type = models.CharField(max_length=50)
    # cvv = models.CharField(max_length=50)
    amount = models.CharField(max_length=50)
    # cardholder_name = models.CharField(max_length=50)
    # account_no = models.CharField(max_length=50)
    pay_status = models.CharField(max_length=50)
    pay_method = models.CharField(max_length=45)



    class Meta:
        managed = False
        db_table = 'payment'



