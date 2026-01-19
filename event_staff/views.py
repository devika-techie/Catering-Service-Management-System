from django.core.files.storage import FileSystemStorage
from django.shortcuts import render
from event_staff.models import EventStaff
# Create your views here.
from login.models import Login


def ad_staf(request):
    obk = ""
    if request.method=='POST':
        obj=EventStaff()
        obj.name=request.POST.get('nm')
        obj.address=request.POST.get('ad')
        obj.phone=request.POST.get('ph')
        obj.email=request.POST.get('em')
        # obj.id_proof=request.POST.get('id')
        myfile = request.FILES['id']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.id_proof = myfile.name
        obj.username=request.POST.get('us')
        obj.password=request.POST.get('ps')
        obj.save()

        ob = Login()
        ob.username = obj.username
        ob.password = obj.password
        ob.u_id = obj.event_staff_id
        ob.type = 'event_staff'
        ob.save()
        obk = "Successfully"
        context = {
            'msg': obk
        }
    return render(request, 'event_staff/add_staff.html')


def profile(request):
    ss=request.session["u_id"]
    obb=EventStaff.objects.get(event_staff_id=ss)
    context={
        'x':obb
    }
    if request.method=='POST':
        obj=EventStaff()
        obj.name=request.POST.get('nm')
        obj.address=request.POST.get('ad')
        obj.phone=request.POST.get('ph')
        obj.email=request.POST.get('em')
        # obj.id_proof=request.POST.get('id')
        myfile = request.FILES['id']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.id_proof = myfile.name
        obj.save()
    return render(request, 'event_staff/profile.html',context)
