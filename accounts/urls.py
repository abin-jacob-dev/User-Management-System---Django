from django.urls import path,include
from . import views

urlpatterns = [

    path('',views.user_home,name='home'),
    path('login/',views.user_login,name='login'),
    path('admin-dashboard/',views.admin_dashboard,name='admin-dashboard'),
    path('edit/<pk>',views.edit_user,name='edit'),
    path('delete/<pk>',views.delete_user,name='delete'),
    path('add-user/',views.add_user,name='add-user'),
    path('signup/',views.signup,name='signup'),
    path('logout/',views.user_logout,name='logout'),
    path('admin-login/',views.admin_login,name='admin-login'),
    path('admin-logout/',views.admin_logout,name='admin-logout'),
    path('user-list/',views.users_list,name= "user-list")
]