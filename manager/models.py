from django.db import models

# from catering_order.models import CateringOrder
# from catering_order.models import CateringOrder
from event_booking.models import EventBooking
from catering_staff.models import CateringStaff
from event_staff.models import EventStaff
# from catering_order.models import CateringOrder


class Manager(models.Model):
    manager_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)
    address = models.CharField(max_length=50)
    id_proof = models.CharField(max_length=500)
    phone = models.CharField(max_length=20)
    email = models.CharField(max_length=50)
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=50)

    class Meta:
        managed = False
        db_table = 'manager'


# class Work(models.Model):
#     work_id = models.AutoField(primary_key=True)
#     # booking_id = models.IntegerField()
#     booking=models.ForeignKey(EventBooking, on_delete=models.CASCADE)
#     #cat_staff_id = models.IntegerField()
#     cat_staff=models.ForeignKey(CateringStaff,on_delete=models.CASCADE)
#     #event_staff_id = models.IntegerField()
#     event_staff=models.ForeignKey(EventStaff,on_delete=models.CASCADE)
#     work = models.CharField(max_length=45)
#     date = models.DateField()
#     time = models.TimeField()
#     order_id = models.IntegerField()
#     # order=models.ForeignKey(CateringOrder,on_delete=models.CASCADE)
#     type = models.CharField(max_length=45)
#     status = models.CharField(max_length=45)
#
#
#     class Meta:
#         managed = False
#         db_table = 'work'

