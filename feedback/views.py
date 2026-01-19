import datetime

from django.shortcuts import render
from feedback.models import Feedback
# Create your views here.


def view_adm(request):
    obj = Feedback.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'feedback/view_admin.html', context)


def view_man(request):
    obj = Feedback.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'feedback/view_manager.html', context)


def post_feed(request):
    ss=request.session["u_id"]
    if request.method=='POST':
        obj=Feedback()
        obj.cust_id=ss
        obj.feedback=request.POST.get('co')
        obj.date=datetime.datetime.today()
        obj.type=request.POST.get('sname')
        obj.save()
        # return view_comp(request)
    return render(request, 'feedback/feed_post.html')
