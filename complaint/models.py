from django.db import models
from customer.models import Customer

# Create your models here.

class Complaint(models.Model):
    complaint_id = models.AutoField(primary_key=True)
    complaint = models.CharField(max_length=50)
    reply = models.CharField(max_length=50)
    date = models.DateField()
    time = models.TimeField()
    # cust_id = models.IntegerField()
    cust=models.ForeignKey(Customer, on_delete=models.CASCADE)
    type = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'complaint'
