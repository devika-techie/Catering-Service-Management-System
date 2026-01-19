from django.conf.urls import url
from temp import views


urlpatterns=[
    url('admin/', views.admin),
    url('catering_staff/', views.catering_staff),
    url('event_satff/', views.event_staff),
    url('manager/', views.manager),
    url('home/', views.home),
    url('mh/', views.mh),
    url('customer/', views.customer)
]