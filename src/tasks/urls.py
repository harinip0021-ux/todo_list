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

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='registration/login.html'
        ),
        name='login'
    ),

    path('logout/', views.logout_view, name='logout'),

]