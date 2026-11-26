from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='board_home'),
    path('base/', views.index, name='board_base'),
    path('news/', views.news, name='news'),
    path('bullet/', views.bullet, name='bullet'),
    path('resp/', views.resp, name='resp'),
]
