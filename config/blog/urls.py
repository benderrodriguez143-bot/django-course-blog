from django.urls import path
from . import views

urlpatterns = [
    path('', views.article_list, name='article_list'),
    path('<int:pk>/', views.article_detail, name='article_detail'),
    path('category/<int:category_id>/', views.category_articles, name='category_articles'),
    path('author/<int:author_id>/', views.author_articles, name='author'),
    path('search/', views.search_articles, name='search'),
    path('create/', views.article_create, name='article_create'),
    path('<int:pk>/edit/', views.ArticleUpdateView.as_view(), name='article_edit'),
    path('<int:pk>/delete/', views.ArticleDeleteView.as_view(), name='article_delete')
]