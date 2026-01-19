from django.core.files.storage import FileSystemStorage
from django.shortcuts import render
from menu.models import Menu
import datetime
from menu.models import Menucart
from menu.models import CartOrder
from django.http import HttpResponseRedirect
# Create your views here.


def ad_menu(request):
    obk=""
    # ss=request.session["u_id"]
    if request.method=='POST':
        obj=Menu()
        obj.item=request.POST.get('it')
        obj.category=request.POST.get('cat')
        obj.price=request.POST.get('pr')
        # obj.image=request.POST.get('im')
        myfile = request.FILES['im']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.image = myfile.name
        obj.save()
        obk = "Successfully"
    context = {
            'msg': obk
        }

    return render(request, 'menu/add_menu.html', context)


def view_man(request):
    ss=request.session["u_id"]
    obj = Menu.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'menu/view_manager.html', context)


def view_admn(request):
    obj = Menu.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'menu/view_admin.html', context)


def update(request,idd):
    ss=request.session["u_id"]
    obb=Menu.objects.get(menu_id=idd)
    context={
        'z':obb
    }
    if request.method == 'POST':
        obj = Menu.objects.get(menu_id=idd)
        obj.item = request.POST.get('it')
        obj.date = datetime.datetime.today()
        obj.manager_id = ss
        obj.quantity = request.POST.get('qu')
        obj.price = request.POST.get('pr')
        # obj.image = request.POST.get('im')
        myfile = request.FILES['im']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.image = myfile.name
        obj.save()
        return view_man(request)

    return render(request, 'menu/update.html',context)


def view_usr(request):
    obj = Menu.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'menu/view_cust.html', context)

def checkout(request):
    ss=request.session["u_id"]
    obj = Menucart.objects.filter(customer_id=ss,status='cart')
    context = {
        'x': obj
    }
    return render(request, 'menu/checkout.html', context)


def remmm(request,idd):
    obj=Menucart.objects.get(cart_id=idd)
    obj.delete()
    return checkout(request)


def order_cart(request):
    ss = request.session["u_id"]
    obj = Menucart.objects.filter(customer_id=ss, status='cart')
    cob = CartOrder()
    cob.status = 'pending'
    cob.customer_id = ss
    amount = 0
    for ob in obj:
        cob.cart_id = cob.cart_id + str(ob.cart_id) + ''
        price = int(ob.quantity) * int(ob.menu.price)
        amount += price
        ob.status = 'checkout'
        ob.save()
    cob.amount = amount
    cob.save()
    return HttpResponseRedirect('/payment/paycart/' + str(cob.menu_cart_id))


def cart(request,idd):
    ss=request.session["u_id"]
    if request.method=='POST':
        obj=Menucart()
        obj.menu_id=idd
        obj.customer_id=ss
        obj.quantity=request.POST.get('qty')
        obj.status='cart'
        obj.save()
        return view_usr(request)
    return render(request,'menu/cart.html')

def view_bulk_order(request):
    uid=request.session["u_id"]
    ob=CartOrder.objects.filter(customer_id=uid)
    context={
        'x':ob
    }
    return render(request, 'menu/view_bulk_order.html',context)


def manager_view_bulk_order(request):
    uid=request.session["u_id"]
    ob=CartOrder.objects.all()
    context={
        'x':ob
    }
    return render(request, 'menu/view_bulk_order_manager.html',context)

def nnnn(request):
    ob=Menu.objects.all()
    context={
        'x':ob
    }
    return render(request, 'menu/view_menu_staff.html',context)

def detail(request,idd):
    ob=CartOrder.objects.get (menu_cart_id=idd)
    cid=list(ob.cart_id)
    print(cid)
    cob=[]
    for i in cid:
        if i !=' ':
            obj=Menucart.objects.get (cart_id=i)
            cob.append(obj)
    context={
        'x':cob
    }
    return render(request,'menu/detail.html',context)


def view_ad_carttt(request):
    ob=CartOrder.objects.all()
    context={
        'v':ob
    }
    return render(request, 'menu/ad_view.html',context)