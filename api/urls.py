from django.urls import path
from . import views

urlpatterns = [
    path('doctors_list', views.doctors_list, name='retrievedoctorsapi'),
    path('register',views.api_register,name='register_api'),
    path('login', views.api_login, name = 'login_api'),
    path('create_appoinment', views.create_appoinment, name='create_appoinment'),
    path('users/<int:user_id>/appoinments', views.appoinments_taken, name='appoinment_history'),
    path('users/<int:user_id>/profile', views.profile_view, name='view_profile'),
    path('users/<int:user_id>/update_profile', views.update_profile, name='update_profile'),
]