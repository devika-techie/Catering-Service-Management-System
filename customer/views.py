from django.shortcuts import render
from customer.models import Customer
# Create your views here.
from login.models import Login


def view_cust(request):
    obj = Customer.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'customer/view_customer.html', context)


def add_cust(request):
    obk = ""
    if request.method=='POST':
        obj=Customer()
        obj.name=request.POST.get('nm')
        obj.house_name=request.POST.get('hname')
        obj.district=request.POST.get('dis')
        obj.place=request.POST.get('place')
        obj.pincode=request.POST.get('pin')
        obj.phone=request.POST.get('ph')
        obj.username=request.POST.get('us')
        obj.password=request.POST.get('ps')
        obj.email=request.POST.get('mail')
        obj.save()
        obk = "Successfully"
        context = {
            'msg': obk
        }

        ob = Login()
        ob.username = obj.username
        ob.password = obj.password
        ob.u_id = obj.cust_id
        ob.type = 'customer'
        ob.save()
    return render(request, 'customer/post_cust.html')

