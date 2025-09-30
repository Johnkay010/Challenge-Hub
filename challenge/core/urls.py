from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),  # homepage
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('signup/', views.signup, name='signup'),
    path('logout/', auth_views.LogoutView.as_view(next_page='dashboard'), name='logout'),
    path('base/', views.base_page, name='base_page'),  # main app page
    path('create_challenge/', views.create_challenge, name='create_challenge'),
    path('accept_challenge/', views.accept_challenge, name='accept_challenge')
]


