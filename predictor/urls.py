from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('about/', views.about, name='about'),
    path('predict/', views.predict, name='predict'),
    path('profile/', views.profile, name='profile'),
    path('logout/', views.logout_view, name='logout'),
    path('camera/', views.camera_view, name='camera'),
    path('camera_stream/', views.camera_stream, name='camera_stream'),
    path('get_action/', views.get_action),
    path('camera/', views.camera_feed, name='camera_feed'),
    path('get_action/', views.get_action, name='get_action'),
     path('camera_feed/', views.camera_feed, name='camera_feed'), 
]