from django.conf.urls import url
from catering_staff import views

urlpatterns = [
    url('st_add/', views.add_staff),
    url('pro/', views.profile),
]