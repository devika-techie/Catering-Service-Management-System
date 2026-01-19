from django.conf.urls import url
from report import views

urlpatterns=[
    url('report1/',views.admin_report),
    # url('report2/',views.user_report),
]