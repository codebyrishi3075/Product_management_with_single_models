from django.urls import path, include
from restAPI.views import product_register, display_product, update_patch_api, update_put_api, delete_api

urlpatterns = [
    path('', product_register, name='product_register'),
    path('display_product', display_product, name='display_product'),
    path('update_patch_api/<int:pk>', update_patch_api, name='update_patch_api'),
    path('update_put_api', update_put_api, name='update_put_api'),
    path('delete_api', delete_api, name='delete_api'),
]
