from django.conf.urls import url
from payment import views

urlpatterns = [
    url('ad_vvv/', views.view_adm),
    url('mann_v/', views.view_man),
    url('pay_postt/(?P<idd>\w+)', views.post_pay),
    url('pay_order/(?P<idd>\w+)', views.post_orderpay),
    url('paycart/(?P<idd>\w+)', views.post_cart_pay),
    url('ev_pay/', views.view_adm_event)
]