from django.core.files.storage import FileSystemStorage
from django.shortcuts import render
from daily_report.models import DailyReport
import datetime
# Create your views here.


def add_report(request):
    ss=request.session["u_id"]
    if request.method=='POST':
        obj=DailyReport()
        # obj.report=request.POST.get('rp')
        myfile = request.FILES['rp']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.report = myfile.name
        obj.manager_id=ss
        obj.date=datetime.datetime.today()
        obj.time=datetime.datetime.now()
        obj.save()
    return render(request, 'daily_report/add_report.html')


def view_report(request):
    obj = DailyReport.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'daily_report/view_report.html', context)
