from django.shortcuts import render
from catering_staff.models import CateringStaff
from django.core.files.storage import FileSystemStorage
from login.models import Login
# Create your views here.


def add_staff(request):
    obk = ""
    if request.method=='POST':
        obj=CateringStaff()
        obj.name=request.POST.get('nm')
        obj.address=request.POST.get('ad')
        obj.phone=request.POST.get('ph')
        obj.email=request.POST.get('em')
        # obj.id_proof=request.POST.get('id')
        myfile=request.FILES['id']
        fs=FileSystemStorage()
        filename=fs.save(myfile.name,myfile)
        obj.id_proof=myfile.name
        obj.username=request.POST.get('us')
        obj.password=request.POST.get('ps')
        obj.save()
        obk = "Successfully"
        context = {
            'msg': obk
        }

        ob=Login()
        ob.username=obj.username
        ob.password=obj.password
        ob.u_id=obj.cat_staff_id
        ob.type='catering_staff'
        ob.save()
    return render(request, 'catering_staff/add_staff.html')


def profile(request):
    ss= request.session["u_id"]
    obb=CateringStaff.objects.get(cat_staff_id=ss)
    context={
        'x':obb
    }
    if request.method=='POST':
        obj=CateringStaff.objects.get(cat_staff_id=ss)
        obj.name=request.POST.get('nm')
        obj.address=request.POST.get('ad')
        obj.phone=request.POST.get('ph')
        obj.email=request.POST.get('em')
        # obj.id_proof=request.POST.get('id')
        myfile = request.FILES['id']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.id_proof = myfile.name
        # obj.username=request.POST.get('us')
        # obj.password=request.POST.get('ps')
        obj.save()
    return render(request, 'catering_staff/profile.html',context)
