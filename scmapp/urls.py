from django.urls import path
from . import views
app_name = 'scmapp'

urlpatterns = [
    # ✅ /scm/ homepage
    path('', views.index, name='index'),

    # user pages
    path('', views.index, name='index'),
    path('test', views.test, name='test'),
    path('login_user', views.login_user, name='login_user'),
    path('login_admin', views.login_admin, name='login_admin'),
    path('user_home/', views.user_home, name='user_home_slash'),
    path('user_home', views.user_home, name='user_home'),
    path('user_event', views.user_event, name='user_event'),
    path('ground_booking', views.ground_booking, name='ground_booking'),
    path('db_ground_booking', views.db_ground_booking, name='db_ground_booking'),
    path('user_logout', views.user_logout, name='user_logout'),

    # admin pages
    path('admin_login', views.admin_login, name='admin_login'),
    path('admin_home', views.admin_home, name='admin_home'),
    path('admin_booking', views.admin_booking, name='admin_booking'),
    path('admin_event', views.admin_event, name='admin_event'),
    path('update_event/<int:id>/', views.update_event, name='update_event'),
    path('db_update_event/<int:id>/', views.db_update_event, name='db_update_event'),
    path('db_delete_event/<int:id>/', views.db_delete_event, name='db_delete_event'),
    path('add_event', views.add_event, name='add_event'),
    path('db_add_event', views.db_add_event, name='db_add_event'),
    path('admin_logout', views.admin_logout, name='admin_logout'),

    # login helpers
    path('login_user', views.login_user, name='login_user'),
    path('login_admin', views.login_admin, name='login_admin'),

    # test
    path('test', views.test, name='test'),
]
