from django.contrib import admin
from django.urls import path
from django.conf import settings
from . import views
from django.conf.urls.static import static
urlpatterns = [
    path('register/', views.Register, name='register'),
    path('login/', views.Login, name='login'),
    path('dashboard/', views.Dashboard,name='dashboard'),

    #path('bookdetails/', views.bookdetails, name='bookdetails'),
    #path('booklist/', views.booklist, name='booklist'),
]