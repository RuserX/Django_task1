from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('media-world/', views.media_world, name='media_world'),
    path('hse/', views.hse, name='hse'),
    path('task8/', views.task8, name='task8'),
    path('program/', views.program, name='program'),
]
