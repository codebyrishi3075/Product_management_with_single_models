# This Is App - views.py Code

from django.shortcuts import render, get_object_or_404
from django.http import HttpRequest, HttpResponse, JsonResponse, HttpResponseNotAllowed
from django.db.models import QuerySet
from .models import Product
from django.template.loader import render_to_string
from django.urls import reverse


def home(request: HttpRequest) -> HttpResponse:
    if request.method == "GET":
        return render(request, 'base.html')
    

def product_list(request: HttpRequest) -> HttpResponse:
    products: QuerySet = Product.objects.all()
    return render(request, 'product/all_products.html', {'products': products})


def add_product(request: HttpRequest) -> HttpResponse:
    if request.method == 'POST':
        product_name = request.POST.get('product_name', '').strip()
        product_description = request.POST.get('product_desc', '').strip()
        product_price = request.POST.get('product_price', '').strip()

        # Validate all fields
        if not product_name or not product_description or not product_price:
            return JsonResponse({
                'success': False,
                'message': 'All fields are required!'
            }, status=400)

        # Check for duplicate name
        if Product.objects.filter(name=product_name).exists():
            return JsonResponse({
                'success': False,
                'message': 'Product Name Already Exists!'
            }, status=400)

        # Create new product
        try:
            Product.objects.create(
                name=product_name, 
                description=product_description, 
                price=float(product_price)
            )

            # Update List After Creating Product
            products: QuerySet = Product.objects.all()
            html_str = render_to_string('partial/product_rows.html', {'products': products})
            return JsonResponse({
                'success': True,
                'products': html_str, 
                'message': 'Product Added Successfully'
            }, status=201)
        except ValueError:
            return JsonResponse({
                'success': False,
                'message': 'Invalid price value!'
            }, status=400)
    else:
        return render(request, 'product/add_product.html')
    

def edit_product(request: HttpRequest, id: int) -> HttpResponse:
    product = get_object_or_404(Product, pk=id)
    
    if request.method == 'POST':
        product_name = request.POST.get('product_name', '').strip()
        product_desc = request.POST.get('product_desc', '').strip()
        product_price = request.POST.get('product_price', '').strip()

        # Validate that all fields are provided
        if not product_name or not product_desc or not product_price:
            return JsonResponse({
                'success': False,
                'message': 'All fields are required!'
            }, status=400)

        # Update name if provided and changed
        if product_name:
            if product_name != product.name:
                # Check if new name already exists for another product
                if Product.objects.filter(name=product_name).exclude(id=id).exists():
                    return JsonResponse({
                        'success': False,
                        'message': 'Product with this name already exists.'
                    }, status=400)
                product.name = product_name
        
        # Update description if provided
        if product_desc:
            product.description = product_desc
        
        # Update price if provided
        if product_price:
            try:
                product.price = float(product_price)
            except ValueError:
                return JsonResponse({
                    'success': False,
                    'message': 'Invalid price value!'
                }, status=400)
        
        # Save the updated product
        product.save()

        # Return success response with redirect URL
        return JsonResponse({
            'success': True,
            'message': 'Product Updated Successfully.',
            'redirect_url': reverse('product_list')
        }, status=200)
    else:
        return render(request, 'product/add_product.html', {'product': product, 'is_edit': True})


def delete_product(request: HttpRequest, product_id: int) -> HttpResponse:
    if request.method == 'POST':
        product = get_object_or_404(Product, pk=product_id)
        product.delete()

        products: QuerySet = Product.objects.all()
        html_str = render_to_string('partial/product_rows.html', {'products': products})
        return JsonResponse({
            'success': True,
            'products': html_str,
            'message': 'Product Deleted Successfully.'
        })
    return HttpResponseNotAllowed(['POST'])