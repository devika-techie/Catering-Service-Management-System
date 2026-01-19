from django.shortcuts import render
from salary.models import Salary
from catering_staff.models import CateringStaff
from event_staff.models import EventStaff
import datetime
# Create your views here.


def ad_cat_staf(request):
    obk=""
    obb=CateringStaff.objects.all()
    # context={
    #
    # }
    if request.method=='POST':
        obj=Salary()
        obj.amount=request.POST.get('am')
        obj.status='Paid'
        obj.month=request.POST.get('mn')
        obj.cat_staff_id=request.POST.get('coo')
        obj.event_staff_id=1
        obj.type='catering_staff'
        obj.date=datetime.datetime.today()
        obj.save()
        obk = "Successfully"
    context = {
        'msg': obk,
        'xx': obb
        }
    return render(request, 'salary/add_cat_staff.html',context)


def ad_event_staf(request):
    obk =""
    obb = EventStaff.objects.all()
    # context = {
    #
    # }
    if request.method=='POST':
        obj=Salary()
        obj.amount=request.POST.get('am')
        obj.status='Paid'
        obj.month=request.POST.get('mn')
        obj.cat_staff_id=1
        obj.event_staff_id=request.POST.get('coo')
        obj.type='event_staff'
        obj.date=datetime.datetime.today()
        obj.save()
        obk = "Successfully"
    context = {
            'msg': obk,
            'xx': obb
        }
    return render(request, 'salary/add_event_staff.html',context)


def view_cat_staf(request):
    ss=request.session["u_id"]
    obj = Salary.objects.filter(type='catering_staff', cat_staff_id=ss)
    context = {
        'x': obj
    }
    return render(request, 'salary/view_cat_staff.html', context)


def view_event_staf(request):
    ss=request.session["u_id"]
    obj = Salary.objects.filter(type='event_staff', event_staff_id=ss)
    context = {
        'x': obj
    }
    return render(request, 'salary/view_event_staff.html', context)
