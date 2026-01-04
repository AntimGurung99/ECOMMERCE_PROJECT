from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import category, product
from .serializers import CategorySerializer, ProductSerializer

@api_view(["GET"])
def get_products(request):
    products = product.objects.all()
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)

@api_view(["GET"])
def get_product(request, pk):
    try:
        prod = product.objects.get(id=pk)
        serializer = ProductSerializer(prod, context = {'request': request})
        return Response(serializer.data)
    except product.DoesNotExist:
        return Response({"error": "Product not found"}, status=404)
    

@api_view(["GET"])
def get_categories(request):
    categories = category.objects.all()
    serializer = CategorySerializer(categories, many=True)
    return Response(serializer.data)
