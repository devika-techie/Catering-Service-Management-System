from django.db import models

# Create your models here.

class Customer(models.Model):
    cust_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)
    house_name = models.CharField(max_length=50)
    phone = models.CharField(max_length=20)
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=50)
    place = models.CharField(max_length=45)
    district = models.CharField(max_length=45)
    pincode = models.CharField(max_length=45)
    email = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'customer'



