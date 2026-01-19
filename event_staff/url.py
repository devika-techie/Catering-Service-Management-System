from django.conf.urls import url
from event_staff import views

urlpatterns = [
    url('a_stff/', views.ad_staf),
    url('pro/', views.profile),
]