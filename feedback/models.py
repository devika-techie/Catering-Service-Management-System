from django.db import models
from customer.models import Customer
# Create your models here.

class Feedback(models.Model):
    feedback_id = models.AutoField(primary_key=True)
    # cust_id = models.IntegerField()
    cust=models.ForeignKey(Customer, on_delete=models.CASCADE)
    feedback = models.CharField(max_length=50)
    date = models.DateField()
    type = models.CharField(max_length=45)


    class Meta:
        managed = False
        db_table = 'feedback'
