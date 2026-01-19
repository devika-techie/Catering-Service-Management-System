from django.shortcuts import render
from asset.models import Asset
from customer.models import Customer
# Create your views here.


def add_cat(request):
    obk=""
    ss=request.session["u_id"]
    ob=Customer.objects.all()
    if request.method=='POST':
        obj=Asset()
        obj.asset=request.POST.get('as')
        obj.quantity_available = request.POST.get('qa')
        obj.quantity_used = request.POST.get('qu')
        obj.date = request.POST.get('dt')
        obj.cat_staff_id=ss
        obj.event_staff_id=1
        obj.cust_id=request.POST.get('cust')
        obj.type='catering staff'
        obj.save()
        obk="Successfully"
    context={
        'msg':obk,
        'd': ob
    }
    return render(request, 'asset/add_cat_staff.html',context)


def updttt_cat(request,idd):
    obb=Asset.objects.get(asset_id=idd)
    context={
        'x':obb
    }
    if request.method=='POST':
        obj=Asset.objects.get(asset_id=idd)
        obj.asset=request.POST.get('as')
        obj.save()
        return manage_cat(request)
    return render(request, 'asset/update_cat.html',context)


def dl_catt(request,idd):
    obj=Asset.objects.get(asset_id=idd)
    obj.delete()
    return manage_cat(request)


def add_event(request):
    obk = ""
    ss=request.session["u_id"]
    ob = Customer.objects.all()
    if request.method == 'POST':
        obj = Asset()
        obj.asset = request.POST.get('as')
        obj.quantity_available = request.POST.get('qa')
        obj.quantity_used = request.POST.get('qu')
        obj.date = request.POST.get('dt')
        obj.cat_staff_id = 1
        obj.event_staff_id = ss
        obj.cust_id = request.POST.get('cust')
        obj.type = 'event staff'
        obj.save()
        obk = "Successfully"
    context = {
            'msg': obk,
            'd': ob
        }
    return render(request, 'asset/add_event_staff.html',context)


def updddd_event(request,idd):
    obb = Asset.objects.get(asset_id=idd)
    context = {
        'x': obb
    }
    if request.method == 'POST':
        obj = Asset.objects.get(asset_id=idd)
        obj.asset = request.POST.get('as')
        obj.save()
        return manage_evnt(request)
    return render(request, 'asset/update_event.html',context)


def dl_evnt(request,idd):
    obj=Asset.objects.get(asset_id=idd)
    obj.delete()
    return manage_evnt(request)


def manage_cat(request):
    ss=request.session["u_id"]
    obj=Asset.objects.filter(cat_staff_id=ss)
    context={
        'x':obj
    }
    return render(request, 'asset/manage_cat_staff.html', context)


def manage_evnt(request):
    ss=request.session["u_id"]
    obj = Asset.objects.filter(event_staff_id=ss)
    context = {
        'x': obj
    }
    return render(request, 'asset/manage_event_staff.html', context)


def view_admin(request):
    obj = Asset.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'asset/view_admin.html', context)


def view_manager(request):
    obj = Asset.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'asset/view_manager.html', context)
