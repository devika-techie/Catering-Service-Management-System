from django.conf.urls import url
from manager import views

urlpatterns = [
    url('ad_man/', views.add_mana),
    url('prof/', views.prof),
    url('cat_stt/(?P<idd>\w+)', views.asign_catt),
    url('evn_stt/(?P<idd>\w+)', views.asign_event),
    url('view_even/', views.even_view),
    url('co/(?P<idd>\w+)', views.com),
    url('no/(?P<idd>\w+)', views.not_com),
    url('cat_viewww_wrkkk/', views.cat_view),
    url('cat_coo/(?P<idd>\w+)', views.cat_comp),
    url('aaaa/(?P<idd>\w+)', views.cat_not_comp),
    url('mann_viewww/', views.man_view)
]