from django.urls import path
from . import views
from django.conf.urls.static import static
from django.conf import settings

app_name = "posts"
urlpatterns = [
    path('', views.posts_list_news, name = 'posts_list_news'),
    path('<int:id>/', views.posts_details, name = 'posts_details'),
    path('category/<int:id>/', views.posts_categories, name = 'posts_categories'),
    path('create/' , views.post_create, name = 'post_create')
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)  # noqa: F
