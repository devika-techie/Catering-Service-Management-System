from django.conf.urls import url
from daily_report import views

urlpatterns = [
    url('repo_ad/', views.add_report),
    url('re_view/', views.view_report),
]