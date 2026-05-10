
from django.urls import path
from .views import *

urlpatterns = [
    #path('', HomeView.as_view(),name='home'),
    path('', RegisterView.as_view(),name='register'),
    path('login/', LoginView.as_view(),name='login'),
    path('logout/', LogoutView,name='logout'),
    path('articles/', HomeView.as_view(),name='home'),
    path('articles/new/', ArticleCreateView.as_view(),name='new-articles'),
    path('articles/<slug:slug>/', ArticleDetailView.as_view(),name='article-detail'),
    path('articles/<slug:slug>/edit/', ArticleEditView.as_view(),name='article-edit'),
    path('articles/<slug:slug>/delete/', ArticleDeleteView.as_view(),name='article-delete'),
    path('my-articles/', MyArticlesView.as_view(),name='my-articles'),
]