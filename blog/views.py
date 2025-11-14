from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Post, Category
from .serializers import PostSerializer, CategorySerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer

    # Custom endpoint: add category to a post
    @action(detail=True, methods=['post'])
    def add_category(self, request, pk=None):
        post = self.get_object()
        category_id = request.data.get("category_id")
        try:
            category = Category.objects.get(id=category_id)
        except Category.DoesNotExist:
            return Response({"error": "Category not found"}, status=404)

        post.categories.add(category)
        return Response({"message": "Category added successfully"})

    # Custom endpoint: remove category
    @action(detail=True, methods=['post'])
    def remove_category(self, request, pk=None):
        post = self.get_object()
        category_id = request.data.get("category_id")
        try:
            category = Category.objects.get(id=category_id)
        except Category.DoesNotExist:
            return Response({"error": "Category not found"}, status=404)

        post.categories.remove(category)
        return Response({"message": "Category removed successfully"})
