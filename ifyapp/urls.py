from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('onboarding/', views.onboarding, name='onboarding'),
    path('profiles/', views.profile_list, name='profile_list'),
    path('profile/<int:pk>/', views.profile_detail, name='profile_detail'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('opportunities/', views.opportunities, name='opportunities'),
    path('opportunities/add/', views.add_opportunity, name='add_opportunity'),
    path('connect/<int:pk>/', views.send_connection_request, name='send_connection'),
    path('connections/', views.connections, name='connections'),
    path('connections/accept/<int:pk>/', views.accept_connection, name='accept_connection'),
    path('posts/', views.posts, name='posts'),
    path('posts/like/<int:pk>/', views.like_post, name='like_post'),
    path('posts/comment/<int:pk>/', views.add_comment, name='add_comment'),
]