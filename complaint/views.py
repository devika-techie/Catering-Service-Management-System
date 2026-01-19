from django.shortcuts import render
from complaint.models import Complaint
from event_booking.models import EventBooking
from catering_order.models import CateringOrder
import datetime
# Create your views here.


def post_rp(request,idd):
    if request.method=='POST':
        obj=Complaint.objects.get(complaint_id=idd)
        obj.reply=request.POST.get('re')
        obj.save()
        return view_comp(request)
    return render(request, 'complaint/post_reply.html')


def view_comp(request):
    obj = Complaint.objects.filter(type='event')
    context = {
        'x': obj
    }
    return render(request, 'complaint/view_complaint.html', context)


def view_admin(request):
    obj = Complaint.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'complaint/view_admin.html', context)



def post_comp(request):
    ss=request.session["u_id"]
    if request.method=='POST':
        obj=Complaint()
        obj.cust_id=ss
        obj.type = request.POST.get('sname')
        obj.complaint=request.POST.get('co')
        obj.date=datetime.datetime.today()
        obj.time=datetime.datetime.now()
        obj.save()
        # return view_comp(request)
    return render(request, 'complaint/post_complaint.html')

def cate_comp(request):
    ss=request.session["u_id"]
    if request.method=='POST':
        obj=Complaint()
        obj.cust_id=ss
        obj.type=request.POST.get('sname')
        obj.complaint=request.POST.get('co')
        obj.date=datetime.datetime.today()
        obj.time=datetime.datetime.now()
        obj.save()
        # return view_comp(request)
    return render(request, 'complaint/post_complaint.html')

def view_comp_cater(request):
    obj = Complaint.objects.filter(type='catering')
    context = {
        'x': obj
    }
    return render(request, 'complaint/view_com_order.html', context)

def reply_cat(request,idd):
    if request.method=='POST':
        obj=Complaint.objects.get(complaint_id=idd)
        obj.reply=request.POST.get('re')
        obj.save()
        return view_comp(request)
    return render(request, 'complaint/post_reply_cat.html')

