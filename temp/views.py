from django.shortcuts import render

# Create your views here.


def admin(request):
    return render(request, 'temp/admin.html')


def manager(request):
    return render(request, 'temp/manager.html')


def catering_staff(request):
    return render(request, 'temp/catering_staff.html')


def event_staff(request):
    return render(request, 'temp/event_staff.html')


def home(request):
    return render(request, 'temp/home.html')


def mh(request):
    return render(request, 'temp/main_home.html')


def customer(request):
    return render(request, 'temp/customer.html')
