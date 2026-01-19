from django.conf.urls import url
from event_schedule import views

urlpatterns = [
    url('sched/', views.add_schedule),
    url('view_evvv/', views.cust_viewww)
]