from django.contrib import admin
from django.urls import path, include
from management import views
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth.views import LoginView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('admin-login/', views.admin_login, name='admin-login' ),
    path('admin-logout/', views.admin_logout, name='admin-logout'),
    # path('admin-login/', LoginView.as_view(template_name='admin_login.html'), name='admin-login'),
    path('', views.appoinments_page, name='Home'),
    path('appoinments/', views.appoinments_page,name='appoinments'),
    path('userManage/', views.userManagement, name='userManage'),
    path('viewUser/<int:user_id>/', views.viewUser, name='viewUser'),
    path('doctorManage/', views.doctorManangement, name='doctorManage'),
    path('addDoctor/', views.addDoctor, name='addDoctor'),
    path('viewDoctor/<int:doctor_id>/', views.viewDoctor, name='viewDoctor'),
    path('disableDoctor/<int:doctor_id>/', views.disableDoctor, name='disableDoctor'),
    path('editDoctor/<int:pk>/', views.editDoctor,name='editDoctor'),
    # path('report/', views.report, name='report'),
    path('report/', views.doctor_report, name='doctor_report'),
    path('api/', include('api.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
