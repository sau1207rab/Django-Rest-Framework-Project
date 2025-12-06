from django.urls import path
from . import views

urlpatterns = [
    path('',views.retrieve_view, name='home'),
    path('insert/', views.insert_view, name='insert'),
    path('update/<int:id>/', views.update_view, name='update'),
    path('delete/<int:id>/', views.delete_view, name='delete'),
]