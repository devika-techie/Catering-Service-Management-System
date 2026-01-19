from django.db import models

# Create your models here.

class EventSchedule(models.Model):
    event_id = models.AutoField(primary_key=True)
    event = models.CharField(max_length=50)
    price = models.CharField(max_length=10)
    description = models.CharField(max_length=200)

    class Meta:
        managed = False
        db_table = 'event_schedule'

