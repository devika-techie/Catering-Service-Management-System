from django.conf.urls import url
from salary import views

urlpatterns = [
    url('cat_ad/', views.ad_cat_staf),
    url('ev_ad/', views.ad_event_staf),
    url('viw_cat/', views.view_cat_staf),
    url('e_viewww/', views.view_event_staf),
]