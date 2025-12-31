
from django.contrib import admin
from django.urls import path
from django.conf import settings
from . import views
from django.conf.urls.static import static
urlpatterns = [
    path('', views.firstpage, name='firstpage'),
    path('frontpage/', views.frontpage, name='frontpage'),
    path('bookdetails/<int:pk>/', views.bookdetails.as_view(), name='bookdetails'),
    path('booklist/', views.booklist, name='booklist'),
    path('showmultiple/<str:type>/<str:id>', views.showMultiple, name="showmultiple"),
    path('readebook/<int:pk>', views.ReadEbook.as_view(), name="readebook"),


]
