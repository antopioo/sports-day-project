from django.urls import path
from . import views

urlpatterns = [
    # Auth paths
    path('', views.login_view, name='login'), # Set login as the homepage for clean access
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),
    
    # CRUD paths
    path('dashboard/', views.dashboard, name='dashboard'),
    path('register/', views.register_event, name='register_event'),
    path('update/<int:pk>/', views.update_event, name='update_event'),
    path('delete/<int:pk>/', views.delete_event, name='delete_event'),
]