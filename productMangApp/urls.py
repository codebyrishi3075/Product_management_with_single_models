from django.urls import path

from .import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_product, name='add'),
    path('product/', views.product_list, name='product_list'),
    path('edit/<int:id>/', views.edit_product, name='edit'),
    path('delete/<int:product_id>/', views.delete_product, name='delete')
    
]
