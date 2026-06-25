from django.contrib import admin
from .models import Product, CartItem, Order, OrderItem


# ─────────────────────────────────────────
# PRODUCT ADMIN
# Controls how Products appear in admin panel
# ─────────────────────────────────────────

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # Columns shown in the product list page
    list_display  = ('name', 'price', 'stock')
    
    # Search bar — search by name or description
    search_fields = ('name', 'description')
    
    # Filter sidebar on the right
    list_filter   = ('stock',)


# ─────────────────────────────────────────
# ORDER ITEM INLINE
# Shows order items INSIDE the order page
# ─────────────────────────────────────────

class OrderItemInline(admin.TabularInline):
    model  = OrderItem
    extra  = 0          # Don't show empty extra rows


# ─────────────────────────────────────────
# ORDER ADMIN
# Controls how Orders appear in admin panel
# ─────────────────────────────────────────

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    # Columns shown in the order list page
    list_display  = ('id', 'user', 'total_amount', 'created_at')
    
    # Filter sidebar — filter orders by date
    list_filter   = ('created_at',)
    
    # Search by username
    search_fields = ('user__username',)
    
    # Show order items inside each order
    inlines       = [OrderItemInline]


# ─────────────────────────────────────────
# CART ITEM ADMIN
# ─────────────────────────────────────────

@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display  = ('user', 'product', 'quantity')
    search_fields = ('user__username', 'product__name')


# ─────────────────────────────────────────
# ORDER ITEM ADMIN
# ─────────────────────────────────────────

@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display  = ('order', 'product', 'quantity')