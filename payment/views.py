from django.shortcuts import render
from payment.models import Payment
from menu.models import Menucart,CartOrder
# Create your views here.


def view_adm(request):
    obj = Payment.objects.filter(type='Event')
    context = {
        'x': obj
    }
    return render(request, 'payment/view_admin.html', context)


def view_adm_event(request):
    obj = Payment.objects.filter(type='Product')
    context = {
        'x': obj
    }
    return render(request, 'payment/view_event_pay_admin.html', context)


def view_man(request):
    obj = Payment.objects.filter(type='Event')
    context = {
        'x': obj
    }
    return render(request, 'payment/view_manager.html', context)

def view_man_event(request):
    obj = Payment.objects.filter(type='Product')
    context = {
        'x': obj
    }
    return render(request, 'payment/view_event_pay_manager.html.html', context)



from event_booking.models import EventBooking
from django.http import HttpResponseRedirect
def post_pay(request,idd):
    ss=request.session["u_id"]
    if request.method=='POST':
        obj=Payment()
        obj.cust_id=ss
        obj.type='Event'
        obj.event_id=idd
        obj.order_id=10000
        # obj.cvv=request.POST.get('c')
        obj.amount=request.POST.get('a')
        # obj.cardholder_name=request.POST.get('r')
        # obj.account_no=request.POST.get('no')
        obj.pay_method=request.POST.get('pm')
        obj.pay_status='Paid'
        obj.save()


        objev=EventBooking.objects.get(booking_id=idd)
        objev.paidamt=objev.paidamt+int(obj.amount)
        objev.save()
        return HttpResponseRedirect('/event_booking/cust/')

    return render(request, 'payment/post_pay.html')

from catering_order.models import CateringOrder
from menu.models import Menu
def post_orderpay(request,idd):
    ss=request.session["u_id"]
    caobj = CateringOrder.objects.get(order_id=idd)
    mob=Menu.objects.get(menu_id=caobj.menu_id)
    price=int(mob.price)*int(caobj.service)
    if request.method=='POST':
        obj=Payment()
        obj.cust_id=ss
        obj.type='Product'
        obj.event_id=10000
        obj.order_id=idd
        # obj.cvv=request.POST.get('c')
        obj.amount=request.POST.get('a')
        # obj.cardholder_name=request.POST.get('r')
        # obj.account_no=request.POST.get('no')
        obj.pay_method = request.POST.get('pm')
        obj.pay_status='Paid'
        obj.save()

        caobj=CateringOrder.objects.get(order_id=idd)
        caobj.status="Paid"
        caobj.save()
        return HttpResponseRedirect('/menu/view_usss/')
    ccntext={
        'ord':price
    }
    return render(request, 'payment/post_pay1.html',ccntext)

def post_cart_pay(request,idd):
    ss=request.session["u_id"]
    # amount=idd
    ob=CartOrder.objects.get(menu_cart_id=idd)
    context={
        'ord':ob.amount
    }
    if request.method=="POST":
        if Payment.objects.filter(cart_order_id=idd).exists():
            message = "Order placed successfully"
            context = {
                'msg': message,
                'ord': ob.amount
            }
            return render(request, 'payment/post_pay1.html', context)
        obj = Payment()
        obj.cust_id = ss
        obj.type = 'cart'
        obj.cart_order_id=idd
        # obj.cvv = request.POST.get('c')
        obj.amount = request.POST.get('a')
        # obj.cardholder_name = request.POST.get('r')
        # obj.account_no = request.POST.get('no')
        obj.pay_method = request.POST.get('pm')
        obj.pay_status = 'Paid'
        obj.save()
        message="Order placed successfully"
        context={
            'msg':message,
            'ord': ob.amount
        }
        ob.status='paid'
        ob.save()
    return render(request, 'payment/post_pay1.html', context)
