from django.conf.urls import url
from customer import views

urlpatterns = [
    url('cust_view/', views.view_cust),
    url('ad_cust/', views.add_cust)
]