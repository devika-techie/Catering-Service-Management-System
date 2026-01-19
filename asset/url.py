from django.conf.urls import url
from asset import views

urlpatterns = [
    url('ad_csf/', views.add_cat),
    url('evnt_add/', views.add_event),
    url('cat_man/', views.manage_cat),
    url('man_evnt/', views.manage_evnt),
    url('view_adm/', views.view_admin),
    url('view_man/', views.view_manager),
    url('upcttttt/(?P<idd>\w+)', views.updttt_cat),
    url('upevvvvv/(?P<idd>\w+)', views.updddd_event),
    url('dlt_evn/(?P<idd>\w+)', views.dl_evnt),
    url('cat_dltttt/(?P<idd>\w+)', views.dl_catt)


]