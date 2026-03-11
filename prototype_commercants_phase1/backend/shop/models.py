from django.db import models
from django.utils import timezone

class Product(models.Model):
    name = models.CharField(max_length=200)
    sku = models.CharField(max_length=100, blank=True, null=True)
    unit = models.CharField(max_length=50, default='unit')
    price = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Stock(models.Model):
    product = models.OneToOneField(Product, on_delete=models.CASCADE, related_name='stock')
    quantity = models.FloatField(default=0.0)
    threshold = models.FloatField(default=5.0)

    def __str__(self):
        return f"{self.product.name} - {self.quantity} {self.product.unit}"

class Sale(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='sales')
    quantity = models.FloatField()
    price = models.DecimalField(max_digits=12, decimal_places=2)
    timestamp = models.DateTimeField(default=timezone.now)

    def total(self):
        return float(self.quantity) * float(self.price)

    def __str__(self):
        return f"Sale {self.product.name} x {self.quantity} @ {self.price}"
