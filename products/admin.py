from django.contrib import admin
from .models import Product, ProductImage


# 🖼 Inline model to show multiple gallery images inside the Product admin page
class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1  # number of empty forms shown for adding new images
    fields = ("image",)
    readonly_fields = ()
    show_change_link = True


# 🛍 Main Product admin with inline images
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "price", "category", "discount", "created_at")
    list_filter = ("category", "discount", "created_at")
    search_fields = ("name", "category", "description")
    ordering = ("-created_at",)
    list_per_page = 20

    # ✅ Inline gallery section
    inlines = [ProductImageInline]

    fieldsets = (
        ("Product Information", {
            "fields": ("name", "description", "price", "category", "image", "discount")
        }),
        ("Timestamps", {
            "fields": ("created_at",),
            "classes": ("collapse",),
        }),
    )

    readonly_fields = ("created_at",)
