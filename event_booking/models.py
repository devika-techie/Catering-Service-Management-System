from django.db import models
from event_schedule.models import EventSchedule
from customer.models import Customer
# Create your models here.

class EventBooking(models.Model):
    booking_id = models.AutoField(primary_key=True)
    #name=models.CharField()
    # event_id = models.IntegerField()
    event=models.ForeignKey(EventSchedule, on_delete=models.CASCADE)
     # cust_id = models.IntegerField()
    cust=models.ForeignKey(Customer, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    description = models.CharField(max_length=100)
    status = models.CharField(max_length=50)
    amount = models.IntegerField()
    paidamt = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'event_booking'