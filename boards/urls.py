from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('boards/<int:board_id>/', views.board_topics, name='boards_topic'),
    path('boards/<int:board_id>/new', views.new_topic, name='new_topic'),
]