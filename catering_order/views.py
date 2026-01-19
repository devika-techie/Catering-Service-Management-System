from django.shortcuts import render
from catering_order.models import CateringOrder
from django.http import HttpResponseRedirect
import datetime
# Create your views here.

def post_order(request,idd):
    ss= request.session["u_id"]
    if request.method=='POST':
        obj=CateringOrder()
        obj.menu_id=idd
        obj.cust_id=ss
        obj.date=datetime.datetime.today()
        obj.time=datetime.datetime.now()
        obj.service=request.POST.get('se')
        obj.status='pending'
        obj.save()
        return HttpResponseRedirect('/payment/pay_order/'+str(obj.order_id))
    return render(request, 'catering_order/post_cat.html')


def view_admin(request):
    obj = CateringOrder.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'catering_order/view_admin.html', context)


def view_manager(request):
    obj = CateringOrder.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'catering_order/view_manager.html', context)

def approve(request,idd):
    obj=CateringOrder.objects.get(order_id=idd)
    obj.status='Approved'
    obj.save()
    return view_manager(request)

def reject(request,idd):
    obj=CateringOrder.objects.get(order_id=idd)
    obj.status = 'Rejected'
    obj.save()
    return view_manager(request)


def view_staff(request):
    obj = CateringOrder.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'catering_order/view_staff.html', context)


def rjct(request,idd):
    obj=CateringOrder.objects.get(order_id=idd)
    obj.status='Rejected'
    obj.save()
    return view_staff(request)


def app(request,idd):
    obj=CateringOrder.objects.get(order_id=idd)
    obj.status='Approved'
    obj.save()
    return view_staff(request)

def cus(request):
    ss = request.session["u_id"]
    obj = CateringOrder.objects.filter(cust_id=ss)
    context = {
        'x': obj
    }
    return render(request, 'catering_order/view_cust.html', context)
