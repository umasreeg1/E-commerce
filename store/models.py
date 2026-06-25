from django.db import models
from django.contrib.auth.models import User


# ─────────────────────────────────────────
# MODEL 1: Product
# Stores all product information
# ─────────────────────────────────────────

class Product(models.Model):
    name        = models.CharField(max_length=200)        # Product name
    description = models.TextField()                       # Long description
    price       = models.DecimalField(max_digits=10, decimal_places=2)  # e.g. 999.99
    image       = models.ImageField(upload_to='products/', blank=True, null=True)  # Product photo
    stock       = models.IntegerField(default=0)           # How many items available

    def __str__(self):
        return self.name   # Shows product name in admin panel


# ─────────────────────────────────────────
# MODEL 2: CartItem
# Stores what each user has added to cart
# ─────────────────────────────────────────

class CartItem(models.Model):
    user     = models.ForeignKey(User, on_delete=models.CASCADE)       # Which user
    product  = models.ForeignKey(Product, on_delete=models.CASCADE)    # Which product
    quantity = models.IntegerField(default=1)                           # How many

    def __str__(self):
        return f"{self.user.username} - {self.product.name}"

    def get_total_price(self):
        return self.product.price * self.quantity   # price × quantity


# ─────────────────────────────────────────
# MODEL 3: Order
# Stores each completed order (after checkout)
# ─────────────────────────────────────────

class Order(models.Model):
    user         = models.ForeignKey(User, on_delete=models.CASCADE)   # Which user
    total_amount = models.DecimalField(max_digits=10, decimal_places=2) # Total bill
    created_at   = models.DateTimeField(auto_now_add=True)              # Order date/time

    def __str__(self):
        return f"Order #{self.id} by {self.user.username}"


# ─────────────────────────────────────────
# MODEL 4: OrderItem
# Stores each product inside an order
# ─────────────────────────────────────────

class OrderItem(models.Model):
    order    = models.ForeignKey(Order, on_delete=models.CASCADE)      # Which order
    product  = models.ForeignKey(Product, on_delete=models.CASCADE)    # Which product
    quantity = models.IntegerField(default=1)                           # How many

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"

    def get_total_price(self):
        return self.product.price * self.quantity   # price × quantity
        