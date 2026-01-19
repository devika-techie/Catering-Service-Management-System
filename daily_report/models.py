from django.db import models
from manager.models import Manager
# Create your models here.

class DailyReport(models.Model):
    report_id = models.AutoField(primary_key=True)
    report = models.CharField(max_length=500)
    date = models.DateField()
    time = models.TimeField()
    # manager_id = models.IntegerField()
    manager=models.ForeignKey(Manager, on_delete=models.CASCADE)

    class Meta:
        managed = False
        db_table = 'daily_report'

