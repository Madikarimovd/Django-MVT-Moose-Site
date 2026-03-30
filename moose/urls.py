from django.urls import path
from .views import index, about, contact, article, article_detail

urlpatterns = [
    path('', index, name='index'),
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
    path('article/', article, name='article'),
    path('blog/<int:pk>/', article_detail, name='blog-single'),
]