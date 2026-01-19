from django.shortcuts import render
from catering_order.models import CateringOrder
# from custom_pdt.models import CustomPdt
from django.db.models import Count,Sum
from datetime import datetime, timedelta
from django.db.models import Q
# from estimate.models import Estimate
# from order.models import Order
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa


def admin_report(request):
    if request.method=="POST":
        sdate=request.POST.get('date')
        edate=request.POST.get('edate')

        sdate = datetime.strptime(str(sdate), '%Y-%m-%d')
        edate = datetime.strptime(str(edate), '%Y-%m-%d')

        if edate >= sdate:
            ob = CateringOrder.objects.filter(date__range=(sdate, edate))
            # ob = CateringOrder.objects.filter(date__range=(sdate, edate))
            # bookings = CateringOrder.objects.filter(date__range=(sdate, edate))
            # ob = bookings.values('stock_id','stock__name').annotate(total_trans=Count('order_id'),
            #                                                  total_amount=Sum('rate'))
            # print(ob)
            # print(ob)
            # tot_qty = 0
            # tot_amt = 0
            # # tot_cancel=0
            # for i in ob:
            #     print(i)
            #     tot_qty += int(i['total_trans'])
            #     tot_amt += float(i['total_amount'])


            # d=datetime.today().date()
            # sdate=sdate.date()
            # edate=edate.date()
            context = {
                'x': ob,
                # 'qty': tot_qty,
                # 'amt': tot_amt,
                # 'date':d,
                # 'sdate':sdate,
                # 'edate':edate
            }
            # return render(request,'report/report1.html',context)
            template_path = 'report/report1.html'
            response = HttpResponse(content_type='application/pdf')
            response['Content-Disposition'] = 'attachment; filename="report.pdf"'
            # find the template and render it.
            template = get_template(template_path)
            html = template.render(context)

            # create a pdf
            pisa_status = pisa.CreatePDF(
                html, dest=response)
            # if error then show some funny view
            if pisa_status.err:
                return HttpResponse('We had some errors <pre>' + html + '</pre>')
            return response

        else:
            message = "End date mustbe greater than or same as start time "
            context = {
                'msg': message
            }
            return render(request, 'report/select1.html', context)
    return render(request,'report/select1.html')




def user_report(request):
    if request.method=="POST":
        sdate=request.POST.get('date')
        edate=request.POST.get('edate')

        sdate = datetime.strptime(str(sdate), '%Y-%m-%d')
        edate = datetime.strptime(str(edate), '%Y-%m-%d')

        if edate >= sdate:
            # ob = Order.objects.filter(date__range=(sdate, edate))
            ob=Estimate.objects.filter(assign__service__date__range=(sdate, edate))
            # print(ob)
            tot_qty=len(ob)
            tot_amt=0
            for i in ob:
                print(i)
                tot_amt+=float(i.amount)

            d = datetime.today().date()
            sdate = sdate.date()
            edate = edate.date()
            context = {
                'x': ob,
                'qty':tot_qty,
                'amt':tot_amt,
                'date': d,
                'sdate': sdate,
                'edate': edate
            }
            # return render(request,'report/report2.html',context)
            template_path = 'report/report2.html'
            response = HttpResponse(content_type='application/pdf')
            response['Content-Disposition'] = 'attachment; filename="report.pdf"'
            # find the template and render it.
            template = get_template(template_path)
            html = template.render(context)

            # create a pdf
            pisa_status = pisa.CreatePDF(
                html, dest=response)
            # if error then show some funny view
            if pisa_status.err:
                return HttpResponse('We had some errors <pre>' + html + '</pre>')
            return response

            # return render(request,'report/report2.html',context)

        else:
            message = "End date must be greater than or same as start time "
            context = {
                'msg': message
            }
            return render(request, 'report/select1.html', context)
    return render(request,'report/select1.html')

