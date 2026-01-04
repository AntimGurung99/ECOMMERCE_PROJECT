from rest_framework import serializers
from .models import category, product


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = category
        fields = "__all__"


class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)

    class Meta:
        model = product
        fields = "__all__"
