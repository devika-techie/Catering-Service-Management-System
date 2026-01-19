"""catering_project URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf.urls import url, include
from temp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    url('asset/', include('asset.url')),
    url('catering_order/', include('catering_order.url')),
    url('catering_staff/', include('catering_staff.url')),
    url('complaint/', include('complaint.url')),
    url('customer/', include('customer.url')),
    url('daily_report/', include('daily_report.url')),
    url('event_booking/', include('event_booking.url')),
    url('event_schedule/', include('event_schedule.url')),
    url('event_staff/', include('event_staff.url')),
    url('feedback/', include('feedback.url')),
    url('login/', include('login.url')),
    url('manager/', include('manager.url')),
    url('menu/', include('menu.url')),
    url('payment/', include('payment.url')),
    url('salary/', include('salary.url')),
    url('temp/', include('temp.url')),
    url('report/', include('report.url')),
    url('$', views.home)

]
