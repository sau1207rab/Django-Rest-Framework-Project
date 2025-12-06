"""
URL configuration for cbvproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from cbvApp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('hello/', views.HelloWorld.as_view()),
    path('tt/', views.TemplateCBV.as_view()),
    path('list/', views.BookListView.as_view()),
    path('<int:pk>/', views.BookDetailView.as_view(), name='detail'),
    path('create/', views.BookCreateView.as_view()),
    path('update/<int:pk>/', views.BookUpdateView.as_view()),
    path('delete/<int:pk>/', views.BookDeleteView.as_view(), name='delete'),


]
