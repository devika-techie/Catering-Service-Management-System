from django.db import models

# Create your models here.
from catering_staff.models import CateringStaff
from event_staff.models import EventStaff


class Salary(models.Model):
    salary_id = models.AutoField(primary_key=True)
    amount = models.CharField(max_length=50)
    status = models.CharField(max_length=50)
    month = models.CharField(max_length=50)
    type = models.CharField(max_length=50)
    cat_staff = models.ForeignKey(CateringStaff, on_delete=models.CASCADE)
    # event_staff_id = models.IntegerField()
    event_staff = models.ForeignKey(EventStaff, on_delete=models.CASCADE)
    # cat_staff_id = models.IntegerField()
    date = models.DateField()

    class Meta:
        managed = False
        db_table = 'salary'



