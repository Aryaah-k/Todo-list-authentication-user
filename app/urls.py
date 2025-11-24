from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('toggle/<int:id>/', views.toggle_task, name="toggle"),
    path('delete/<int:id>/', views.delete_task, name="delete"),
    path('edit/<int:id>/', views.edit_task, name="edit"),
    path('login/', views.login_view, name="login"),
    path('signup/', views.signup_view, name="signup"),
    path('logout/', views.logout_view, name="logout"),
]
