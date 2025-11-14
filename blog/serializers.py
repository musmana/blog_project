from rest_framework import serializers
from .models import Post, Category

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"


class PostSerializer(serializers.ModelSerializer):
    # Represent categories as names when retrieving
    category_names = serializers.StringRelatedField(source='categories', many=True, read_only=True)

    # For create/update use PrimaryKeyRelatedField
    categories = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Category.objects.all()
    )

    # Nest category serializer only in GET request
    category_details = CategorySerializer(source='categories', many=True, read_only=True)

    class Meta:
        model = Post
        fields = ["id", "title", "content", "publish_date", "categories", "category_names", "category_details"]
