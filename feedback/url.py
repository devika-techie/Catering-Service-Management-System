from django.conf.urls import url
from feedback import views

urlpatterns = [
    url('v_admmm/', views.view_adm),
    url('man_vvv/', views.view_man),
    url('post_ff/', views.post_feed)
]