from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

app_name = 'myapp'  # ✅ ĐÚNG VỊ TRÍ

urlpatterns = [
    path('', views.todo_list, name='todo_list'),

    path('add/', views.add_todo, name='add_todo'),
    path('complete/<int:todo_id>/', views.complete_todo, name='complete_todo'),
    path('delete/<int:todo_id>/', views.delete_todo, name='delete_todo'),

    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.register, name='register'), 
]
