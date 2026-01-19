from django.http import HttpResponseRedirect
from django.shortcuts import render
from login.models import Login
# Create your views here.


def login(request):
    if request.method == "POST":
        uname = request.POST.get("un")
        passw = request.POST.get("ps")
        obj = Login.objects.filter(username=uname,password=passw)
        tp = ""
        for ob in obj:
            tp = ob.type
            uid = ob.u_id
            if tp == "admin":
                request.session["u_id"] = uid
                return HttpResponseRedirect('/temp/admin/')
            elif tp == "manager":
                request.session["u_id"] = uid
                return HttpResponseRedirect('/temp/manager/')
            elif tp == "catering_staff":
                request.session["u_id"] = uid
                return HttpResponseRedirect('/temp/catering_staff/')
            elif tp == "event_staff":
                request.session["u_id"] = uid
                return HttpResponseRedirect('/temp/event_staff/')
            elif tp == "customer":
                request.session["u_id"] = uid
                return HttpResponseRedirect('/temp/customer/')
        else:
            objlist = "Username or Password incorrect... Please try again...!"
        context = {
                'msg': objlist,
                }
        return render(request, 'login/login.html', context)
    return render(request, 'login/login.html')

