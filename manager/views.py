from django.core.files.storage import FileSystemStorage
from django.shortcuts import render
from asset.models import Work
from login.models import Login
from manager.models import Manager
from event_staff.models import EventStaff
from catering_staff.models import CateringStaff
from catering_order.models import CateringOrder
# Create your views here.
from event_booking.models import EventBooking


def add_mana(request):
    obk = ""
    if request.method=='POST':
        obj=Manager()
        obj.name=request.POST.get('nm')
        obj.address=request.POST.get('ad')
        obj.phone=request.POST.get('ph')
        obj.email=request.POST.get('em')
        # obj.id_proof=request.POST.get('id')
        myfile = request.FILES['id']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.id_proof = myfile.name
        obj.username=request.POST.get('us')
        obj.password=request.POST.get('ps')
        obj.save()
        ob = Login()
        ob.username = obj.username
        ob.password = obj.password
        ob.u_id = obj.manager_id
        ob.type = 'manager'
        ob.save()
    obk = "Successfully"
    context = {
        'msg': obk
    }

    return render(request, 'manager/add_manager.html',context)


def prof(request):
    ss=  request.session["u_id"]
    obb=Manager.objects.get(manager_id=ss)
    context={
        'x':obb
    }
    if request.method=='POST':
        obj=Manager.objects.get(manager_id=ss)
        obj.name=request.POST.get('nm')
        obj.address=request.POST.get('ad')
        obj.phone=request.POST.get('ph')
        obj.email=request.POST.get('em')
        # obj.id_proof=request.POST.get('id')
        myfile = request.FILES['id']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.id_proof = myfile.name
        obj.save()
    return render(request, 'manager/profile.html', context)

from django.http import HttpResponseRedirect
def asign_catt(request,idd):
    obk=CateringOrder.objects.get(order_id=idd)
    obb = CateringStaff.objects.all()
    context = {
        'x': obb,
        'y': obk,
    }
    if request.method == 'POST':
        obj = Work()
        obj.work = request.POST.get('wr')
        obj.date = obk.date
        obj.time = obk.time
        obj.cat_staff_id = 1
        obj.event_staff_id = request.POST.get('evv')
        obj.order_id = idd
        obj.booking_id =1
        obj.type = 'cat_staff'
        obj.status='pending'
        obj.save()
        obk.status="Assigned"
        obk.save()
        return HttpResponseRedirect('/catering_order/man_view/')
    return render(request,'manager/work_cateringstaff.html',context)


def asign_event(request,idd):
    obk=""
    ob=EventBooking.objects.get(booking_id=idd)
    obb=EventStaff.objects.all()

    if request.method == 'POST':
        obj = Work()
        obj.work = request.POST.get('wr')
        obj.date = ob.date
        obj.time = ob.time
        obj.cat_staff_id = 1
        obj.event_staff_id = request.POST.get('evv')
        obj.order_id = 1
        obj.booking_id = idd
        obj.type = 'event_staff'
        obj.status='pending'
        obj.save()
        obk='p'
    context = {
            'x': obb,
            'y': ob,
            'msg':obk
        }
    return render(request, 'manager/event_work.html',context)

def even_view(request):
    ss=request.session["u_id"]
    obj = Work.objects.filter(event_staff_id=ss, type='event_staff')
    context = {
        'x': obj
    }
    return render(request, 'manager/view_work_event.html', context)


def com(request,idd):
    obj=Work.objects.get(work_id=idd)
    obj.status='Completed'
    obj.save()
    return even_view(request)


def not_com(request,idd):
    obj=Work.objects.get(work_id=idd)
    obj.status='Not Completed'
    obj.save()
    return even_view(request)


def cat_view(request):
    ss=request.session["u_id"]
    obj = Work.objects.filter(cat_staff_id=ss, type='cat_staff')
    context = {
        'x': obj
    }
    return render(request, 'manager/cat_work_view.html', context)


def cat_comp(request,idd):
    obj=Work.objects.get(work_id=idd)
    obj.status='Completed'
    obj.save()
    return cat_view(request)


def cat_not_comp(request,idd):
    obj=Work.objects.get(work_id=idd)
    obj.status='Not Completed'
    obj.save()
    return cat_view(request)


def man_view(request):

    obj = Work.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'manager/view_mannn.html', context)