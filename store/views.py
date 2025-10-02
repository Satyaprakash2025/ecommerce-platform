from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Category, Order, OrderItem
from .utils import SessionCart
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import Order
from django.db.models import Q
from django.contrib.auth.models import User



def product_list(request, category_slug=None):
    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)
    return render(request, 'store/product_list.html', {'category': category, 'categories': categories, 'products': products})

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, available=True)
    return render(request, 'store/product_detail.html', {'product': product})

def cart_add(request, product_id):
    cart = SessionCart(request)
    product = get_object_or_404(Product, id=product_id)
    quantity = int(request.POST.get('quantity', 1))
    cart.add(product=product, quantity=quantity, override_quantity=False)
    messages.success(request, f'Added {product.name} to cart')
    return redirect('store:cart_detail')

def cart_remove(request, product_id):
    cart = SessionCart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect('store:cart_detail')

def cart_detail(request):
    cart = SessionCart(request)
    return render(request, 'store/cart.html', {'cart': cart})

@login_required
def checkout(request):
    cart = SessionCart(request)
    if request.method == 'POST':
        data = request.POST
        order = Order.objects.create(
            user=request.user,
            first_name=data.get('first_name'),
            last_name=data.get('last_name'),
            email=data.get('email'),
            address=data.get('address'),
            city=data.get('city'),
            postal_code=data.get('postal_code'),
            paid=False
        )
        for item in cart:
            OrderItem.objects.create(
                order=order,
                product=item['product'],
                price=item['price'],
                quantity=item['quantity']
            )
        cart.clear()
        messages.success(request, 'Order placed successfully!')
        return redirect('store:product_list')

    return render(request, 'store/checkout.html', {'cart': cart})

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('store:product_list')
        else:
            messages.error(request, 'Invalid credentials')
    return render(request, 'store/login.html')

def user_logout(request):
    logout(request)
    return redirect('store:product_list')

from django.views.decorators.http import require_POST

@require_POST
def cart_update(request, product_id):
    cart = SessionCart(request)
    product = get_object_or_404(Product, id=product_id)
    try:
        quantity = int(request.POST.get('quantity', 1))
    except ValueError:
        quantity = 1
    cart.update(product, quantity)
    return redirect('store:cart_detail')


def track_order(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, "store/track_order.html", {"order": order})


@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'store/my_orders.html', {'orders': orders})

@login_required
def track_order(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'store/trackorder.html', {'order': order})

def search(request):
    query = request.GET.get('q', '')  # default empty string
    category_slug = request.GET.get('category', '')
    products = Product.objects.filter(available=True)

    # Filter by search query if not empty
    if query:
        products = products.filter(name__icontains=query)

    # Filter by category if not empty
    category = None
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)

    categories = Category.objects.all()
    return render(request, 'store/product_list.html', {
        'products': products,
        'categories': categories,
        'category': category
    })

def signup(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        if not username:
            messages.error(request, "Username is required.")
            return redirect("store:signup")

        if password1 != password2:
            messages.error(request, "Passwords do not match!")
            return redirect("store:signup")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect("store:signup")

        user = User.objects.create_user(username=username, email=email, password=password1)
        login(request, user)
        return redirect("store:login")

    return render(request, "store/signup.html")

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('store:checkout')  # Redirect to home page
        else:
            messages.error(request, "Invalid credentials")
    return render(request, 'store/login.html')

def user_logout(request):
    logout(request)
    return redirect('store:product_list')  # Redirect to home page
