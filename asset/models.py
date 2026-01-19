from django.db import models
from customer.models import Customer
from catering_order.models import CateringOrder
from catering_staff.models import CateringStaff
from event_booking.models import EventBooking
from event_staff.models import EventStaff
# Create your models here.

class Asset(models.Model):
    asset_id = models.AutoField(primary_key=True)
    asset = models.CharField(max_length=50)
    # cat_staff_id = models.IntegerField()
    cat_staff=models.ForeignKey(CateringStaff, on_delete=models.CASCADE)
    # event_staff_id = models.IntegerField()
    event_staff = models.ForeignKey(EventStaff, on_delete=models.CASCADE)
    type = models.CharField(max_length=50)
    quantity_available = models.CharField(max_length=45)
    quantity_used = models.CharField(max_length=45)
    date = models.DateField()
    # cust = models.IntegerField()
    cust = models.ForeignKey(Customer, on_delete=models.CASCADE)



    class Meta:
        managed = False
        db_table = 'asset'


class Work(models.Model):
    work_id = models.AutoField(primary_key=True)
    # booking_id = models.IntegerField()
    booking=models.ForeignKey(EventBooking, on_delete=models.CASCADE)
    #cat_staff_id = models.IntegerField()
    cat_staff=models.ForeignKey(CateringStaff,on_delete=models.CASCADE)
    #event_staff_id = models.IntegerField()
    event_staff=models.ForeignKey(EventStaff,on_delete=models.CASCADE)
    work = models.CharField(max_length=45)
    date = models.DateField()
    time = models.TimeField()
    # order_id = models.IntegerField()
    order=models.ForeignKey(CateringOrder,on_delete=models.CASCADE)
    type = models.CharField(max_length=45)
    status = models.CharField(max_length=45)


    class Meta:
        managed = False
        db_table = 'work'
