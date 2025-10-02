from django.contrib import admin
from .models import Category, Product, Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ["id", "first_name", "email", "created_at", "paid", "status"]
    list_filter = ["status", "paid", "created_at"]
    search_fields = ["first_name", "last_name", "email"]
    inlines = [OrderItemInline]

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "slug"]
    prepopulated_fields = {"slug": ("name",)}

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "price", "available", "created_at", "updated_at"]
    list_filter = ["available", "created_at", "updated_at"]
    list_editable = ["price", "available"]
    prepopulated_fields = {"slug": ("name",)}
