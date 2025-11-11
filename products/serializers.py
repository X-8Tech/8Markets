from rest_framework import serializers
from .models import Product, ProductImage

class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ["id", "image"]

class ProductSerializer(serializers.ModelSerializer):
    images = ProductImageSerializer(many=True, read_only=True)

    class Meta:
        model = Product
        fields = "__all__"

    def create(self, validated_data):
        request = self.context.get("request")
        product = Product.objects.create(**validated_data)

        # ✅ Handle multiple gallery images if provided
        if request and request.FILES.getlist("images"):
            for img in request.FILES.getlist("images"):
                ProductImage.objects.create(product=product, image=img)

        return product


    def update(self, instance, validated_data):
        request = self.context.get("request")
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()

        # ✅ append new images instead of replacing old ones
        if request and request.FILES.getlist("images"):
            for img in request.FILES.getlist("images"):
                ProductImage.objects.create(product=instance, image=img)

        return instance
