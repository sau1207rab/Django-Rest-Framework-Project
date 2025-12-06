# from django.shortcuts import render, redirect
# from .forms import AddItemForm
# # Create your views here.
# def home_view(request):
#     return render(request, 'cartapp/home.html')

# def add_item_view(request):
#     form = AddItemForm()
#     if request.method == 'POST':
#         form = AddItemForm(request.POST)
#         if form.is_valid():
#             item = form.cleaned_data['itemname']
#             qty = form.cleaned_data['quantity']
#             cart = request.session.get('cart',{})

#             if item in cart:
#                 cart[item] += qty
#             else:
#                 cart[item] = qty
            
#             request.session['cart'] = cart
#             return redirect('display_items')
#     return render(request, 'cartapp/additem.html',{'form':form})

# def display_items_view(request):
#     cart = request.session.get('cart', {})
#     return render(request, 'cartapp/displayitems.html',{'cart':cart})

# def remove_item_view(request, item_name):
#     cart = request.session.get('cart',{})
#     if item_name in cart:
#         del cart[item_name]
#         request.session['cart'] = cart
#     return redirect('display_items')

# def clear_cart_view(request):
#     request.session['cart'] = {}
#     return redirect('display_items')

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from .models import Product, CartItem

# Auth views
class CustomLoginView(LoginView):
    template_name = 'cartapp/login.html'

class CustomLogoutView(LogoutView):
    next_page = 'login'

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registration successful.")
            return redirect('product_list')
    else:
        form = UserCreationForm()
    return render(request, 'cartapp/register.html', {'form': form})

# Product listing
def home_view(request):
    return redirect('product_list')

def product_list_view(request):
    products = Product.objects.all()
    return render(request, 'cartapp/product_list.html', {'products': products})

@login_required
def add_to_cart_view(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart_item, created = CartItem.objects.get_or_create(user=request.user, product=product)
    if not created:
        cart_item.quantity += 1
    cart_item.save()
    messages.success(request, f'Added {product.name} to your cart.')
    return redirect('product_list')

@login_required
def cart_view(request):
    cart_items = CartItem.objects.filter(user=request.user)
    total_cost = sum(item.total_price() for item in cart_items)
    return render(request, 'cartapp/cart.html', {'cart_items': cart_items, 'total_cost': total_cost})

@login_required
def remove_from_cart_view(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, user=request.user)
    cart_item.delete()
    messages.info(request, "Item removed from your cart.")
    return redirect('cart_view')

@login_required
def checkout_view(request):
    cart_items = CartItem.objects.filter(user=request.user)
    total_cost = sum(item.total_price() for item in cart_items)
    if request.method == 'POST':
        # For demo: Just clear cart and show success
        cart_items.delete()
        messages.success(request, f'Checkout successful! You paid ${total_cost:.2f}.')
        return redirect('product_list')
    return render(request, 'cartapp/checkout.html', {'total_cost': total_cost})
