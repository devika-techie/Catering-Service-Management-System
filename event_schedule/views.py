from django.shortcuts import render
from event_schedule.models import EventSchedule
# Create your views here.


def add_schedule(request):
    obk = ""
    if request.method=='POST':
        obj=EventSchedule()
        obj.event=request.POST.get('nm')

        obj.price=request.POST.get('pr')
        obj.description=request.POST.get('ds')
        obj.save()
        obk = "Successfully"
    context = {
            'msg': obk
        }

    return render(request, 'event_schedule/add_schedule.html', context)


def cust_viewww(request):
    obj = EventSchedule.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'event_schedule/view_evnt.html', context)
