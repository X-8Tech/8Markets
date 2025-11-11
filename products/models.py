from django.db import models

class Product(models.Model):
    CATEGORY_CHOICES = [
        ("Laptop", "Laptop"),
        ("Phone", "Phone"),
        ("Monitor", "Monitor"),
        ("Accessory", "Accessory"),
    ]

    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    image = models.ImageField(upload_to="products/", blank=True, null=True)  # ✅ main/featured image
    discount = models.CharField(max_length=50, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ["-created_at"]


# ✅ Additional gallery images
class ProductImage(models.Model):
    product = models.ForeignKey(
        Product, related_name="images", on_delete=models.CASCADE
    )
    image = models.ImageField(upload_to="products/gallery/")

    def __str__(self):
        return f"Image for {self.product.name}"
