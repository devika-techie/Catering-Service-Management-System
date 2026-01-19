from django.conf.urls import url
from complaint import views

urlpatterns = [
    url('rp_popst/(?P<idd>\w+)', views.post_rp),
    url('view_comp/', views.view_comp),
    url('view_adm/', views.view_admin),
    url('post_co/', views.post_comp),
    url('post_com_cateering/',views.cate_comp),
    url('view_com/', views.view_comp_cater),
    url('reply_cat/',views. reply_cat),
]