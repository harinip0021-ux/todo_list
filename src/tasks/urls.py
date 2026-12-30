from django.urls import path
from .import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('list/',views.task_list,name='task_list'),
    path('create/',views.create_task,name='create_task'),
    path('update/<int:id>/',views.update_task,name='update_task' ),
    path('delete/<int:id>/',views.delete_task,name='delete_task'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('bulk-delete/', views.bulk_delete, name='bulk_delete'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('profile/', views.profile, name='profile'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),
    path('change-password/', views.change_password, name='change_password'),
]