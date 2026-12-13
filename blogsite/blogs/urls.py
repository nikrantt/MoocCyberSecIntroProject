from django.urls import path
from . import views

app_name = 'blogs'
urlpatterns = [
    path('', views.homePageView, name='home'),
    path('accounts/login/', views.loginView, name='login'),
    path('accounts/logout/', views.logoutView, name='logout'),
    path('register/', views.registerView, name='register'),
    path('post/<int:post_id>/', views.postDetailView, name='postdetail'),
    path('post/new/edit/', views.postEditView, name='postnew'),
    path('post/<int:post_id>/edit/', views.postEditView, name='postedit'),
]