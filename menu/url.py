from django.conf.urls import url
from menu import views

urlpatterns = [
    url('ad_menn/', views.ad_menu),
    url('upd/(?P<idd>\w+)', views.update),
    url('view_add/', views.view_admn),
    url('man_vviii/', views.view_man),
    url('view_usss/', views.view_usr),
    url('cart/(?P<idd>\w+)',views.cart),
    url('checkout/',views.checkout),

    url('ordercart/', views.order_cart),
    url('view_bulk_order/', views.view_bulk_order),

    url('manager_vo/', views.manager_view_bulk_order),
    url('detail/(?P<idd>\w+)',views.detail),
    url('nnn/',views.nnnn),
    url('remo/(?P<idd>\w+)',views.remmm),
    url('add_vie_cat_view_ad/', views.view_ad_carttt)
]