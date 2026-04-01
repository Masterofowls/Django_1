from django.urls import path
from . import views

app_name = "posts"
urlpatterns = [
    path('', views.posts_list_news),
    path('<int:id>/', views.posts_details),
    path('category/<int:id>/', views.posts_details)
]
