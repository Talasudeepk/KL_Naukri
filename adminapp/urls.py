from django.urls import path
from . import views

urlpatterns = [
    path('', views.adminapphomepage, name='adminapphomepage'),
    path('printer/', views.printer, name='printer'),
    path('timetable/', views.timetable, name='timetable'),
    path('users/', views.user_list, name='user_list'),
    path('users/add/', views.user_create, name='user_create'),
    path('users/<path:email>/edit/', views.user_update, name='user_update'),
    path('users/<path:email>/delete/', views.user_delete, name='user_delete'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]
