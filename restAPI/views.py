# This Is restAPI App Views.py Code:-

from django.shortcuts import render
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status

from .serializer import ProductSerializer
from productMangApp.models import Product

from django.db.models.query import QuerySet


@api_view(['POST'])
def product_register(request: Request) -> Response:
    product_name = request.data.get('name')
    product_price = request.data.get('price')
    product_description = request.data.get('description')

    if not all([product_name, product_description, product_price]):
        return Response({
            'error': 'All Fields Are Required'
        }, status=status.HTTP_400_BAD_REQUEST)
    
    # Check for duplicate name
    if Product.objects.filter(name=product_name).exists():
        return Response({
            'error': 'Product Name Already Exists!'
        }, status=status.HTTP_400_BAD_REQUEST)
    
    # Validate price
    try:
        price = float(product_price)
    except (ValueError, TypeError):
        return Response({
            'error': 'Invalid price value!'
        }, status=status.HTTP_400_BAD_REQUEST)

    product_listed = Product(
        name=product_name, 
        price=price, 
        description=product_description
    )
    product_listed.save()

    response_data = {
        'message': "Product Listed Successfully!",
        'product': {
            'name': product_name,
            'description': product_description,
            'price': price
        }
    }
    return Response(response_data, status=status.HTTP_201_CREATED)


@api_view(['GET'])
def display_product(request: Request) -> Response:
    if request.method == 'GET':
        products: QuerySet = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data, status=200)
    
@api_view(['PATCH'])
def update_patch_api(request, pk):
    try:
        product = Product.objects.get(pk=pk)
    except Product.DoesNotExist:
        return Response({
            'error': 'Product Not Found In The Database.'
        }, status=status.HTTP_404_NOT_FOUND)
    
    serializer = ProductSerializer(product, data=request.data, partial=True)
    
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    else:
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

@api_view(['PUT'])
def update_put_api(request: Request) -> Response:
    pk = request.data.get('id')

    if not pk:
        return Response({
            'error': 'ID Not Provided, Please Provide ID Please!'
        }, status=status.HTTP_400_BAD_REQUEST)
    try:
        product = Product.objects.get(pk=pk)
    except Product.DoesNotExist:
        return Response({
            'error': 'Product Not Found In The List (Database)'
        }, status=status.HTTP_404_NOT_FOUND)
    
    serializer = ProductSerializer(product, data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    else:
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    


@api_view(['DELETE'])
def delete_api(request: Request) -> Response:
    pk = request.data.get('id')
    if not pk:
        return Response({
            'error': 'ID Not Provided Please Provide!'
        }, status=status.HTTP_400_BAD_REQUEST)
    try:
        product = Product.objects.get(pk=pk)
        product.delete()
        return Response({
            'message': 'Product Deleted Successfully'
        }, status=status.HTTP_200_OK)
    except Product.DoesNotExist:
        return Response({
            'error': 'Product Not Found In The List(Database)'
        }, status=status.HTTP_404_NOT_FOUND)