from django.urls import path,include
from . import views

app_name = 'store'

urlpatterns = [
    path('accounts/', include('django.contrib.auth.urls')),
    path('product_list', views.product_list, name='product_list'),
    path('category/<slug:category_slug>/', views.product_list, name='product_list_by_category'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
    path('cart/add/<int:product_id>/', views.cart_add, name='cart_add'),
    path('cart/remove/<int:product_id>/', views.cart_remove, name='cart_remove'),
    path('cart/', views.cart_detail, name='cart_detail'),
    path('checkout/', views.checkout, name='checkout'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('cart/update/<int:product_id>/', views.cart_update, name='cart_update'),
    path("order/<int:order_id>/track/", views.track_order, name="track_order"),
    path('my-orders/', views.my_orders, name='my_orders'),
    path('track-order/<int:order_id>/', views.track_order, name='track_order'),
    path('search/', views.search, name='search'),
    path('', views.product_list, name='product_list'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('cart/', views.cart_detail, name='cart_detail'),



    
]
