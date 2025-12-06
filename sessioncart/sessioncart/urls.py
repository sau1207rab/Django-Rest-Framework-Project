"""
URL configuration for sessioncart project.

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
from cartapp import views

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('',views.home_view, name='home'),
#     path('add/',views.add_item_view, name='add_item'),
#     path('display/',views.display_items_view, name='display_items'),
#     path('remove/<str:item_name>/', views.remove_item_view, name='remove_item'),
#     path('clear/', views.clear_cart_view, name='clear_cart'),
# ]

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/login/', views.CustomLoginView.as_view(), name='login'),
    path('accounts/logout/', views.CustomLogoutView.as_view(), name='logout'),
    path('accounts/register/', views.register_view, name='register'),

    # Cart app URLs
    path('', views.home_view, name='home'),
    path('products/', views.product_list_view, name='product_list'),
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/<int:product_id>/', views.add_to_cart_view, name='add_to_cart'),
    path('cart/remove/<int:item_id>/', views.remove_from_cart_view, name='remove_from_cart'),
    path('checkout/', views.checkout_view, name='checkout'),
]
