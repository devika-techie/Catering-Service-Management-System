import datetime
from event_schedule.models import EventSchedule
from django.shortcuts import render
from event_booking.models import EventBooking
# Create your views here.


def mang_booking(request):
    obj = EventBooking.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'event_booking/manage_booking.html', context)

from django.http import HttpResponseRedirect
def accp(request,idd):
    request.session['bid']=idd
    return HttpResponseRedirect('/event_booking/upamount/')
    # obj=EventBooking.objects.get(booking_id=idd)
    # obj.status='Accepted'
    # obj.save()
    # return HttpResponseRedirect('/event_booking/view_man/')

def postamount(request):

    if request.method=="POST":
        idd=request.session['bid']
        obj=EventBooking.objects.get(booking_id=idd)
        obj.amount=request.POST.get('amt')

        obj.status='Accepted'
        obj.save()
        return HttpResponseRedirect('/event_booking/view_man/')

    return render(request,'event_booking/bookingamt.html')
def rjct(request,idd):
    obj=EventBooking.objects.get(booking_id=idd)
    obj.status='Rejected'
    obj.save()
    return HttpResponseRedirect('/event_booking/view_man/')


def view_man(request):
    obj = EventBooking.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'event_booking/view_manager.html', context)


def post_booking(request,idd):
    obb=EventSchedule.objects.get(event_id=idd)
    context={
        'x':obb
    }
    ss= request.session["u_id"]
    if request.method=='POST':
        obj=EventBooking()
        obj.event_id=idd
        obj.cust_id=ss
        obj.date=request.POST.get('dt')
        obj.time=request.POST.get('tm')
        obj.description=request.POST.get('se')
        obj.status='pending'
        obj.amount=0
        obj.paidamt=0
        obj.save()
    return render(request, 'event_booking/add_book.html', context)


def cust(request):
    ss = request.session["u_id"]
    obj = EventBooking.objects.filter(cust_id=ss)
    context = {
        'x': obj
    }
    return render(request, 'event_booking/view_cust.html', context)

def admin_vw(request):
    obj=EventBooking.objects.all()
    context={
        'x':obj
    }
    return render(request,'event_booking/admin_view.html',context)
