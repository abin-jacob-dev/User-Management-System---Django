from django.urls import path,include
from . import views

urlpatterns = [

    path('',views.user_home,name='home'),
    path('login/',views.user_login,name='login'),
    path('admin_dashboard/',views.admin_dashboard,name='admin_dashboard'),
    path('edit/<pk>',views.edit_user,name='edit'),
    path('delete/<pk>',views.delete_user,name='delete'),
    path('add_user/',views.add_user,name='add_user'),
    path('signup/',views.signup,name='signup'),
    path('logout/',views.user_logout,name='logout'),
    path('admin_login/',views.admin_login,name='admin_login'),
    path('admin_logout/',views.admin_logout,name='admin_logout'),
]