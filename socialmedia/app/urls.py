from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('add/', views.add_post),
    path('like/<int:id>/', views.like_post),
path('comment/<int:id>/', views.add_comment),
]
