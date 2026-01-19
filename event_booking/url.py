from django.conf.urls import url
from event_booking import views

urlpatterns = [
    url('man_buk/', views.mang_booking),
    url('view_man/', views.view_man),
    url('ap/(?P<idd>\w+)', views.accp),
    url('rj/(?P<idd>\w+)', views.rjct),
    url('post_bookk/(?P<idd>\w+)', views.post_booking),
    url('cust/', views.cust),
    url('admin_vw/',views.admin_vw),
    url('upamount/',views.postamount),
]
