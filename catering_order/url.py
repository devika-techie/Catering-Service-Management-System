from django.conf.urls import url
from catering_order import views

urlpatterns = [
    url('ad_vie/', views.view_admin),
    url('man_view/', views.view_manager),
    url('st_view/', views.view_staff),
    url('pp/(?P<idd>\w+)', views.app),
    url('rr/(?P<idd>\w+)', views.rjct),
    url('or_posttt/(?P<idd>\w+)', views.post_order),
    url('cuss/', views.cus),
    url('aprove/(?P<idd>\w+)',views.approve),
    url('reject/(?P<idd>\w+)', views.reject)
]