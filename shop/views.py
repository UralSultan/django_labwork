from django.contrib import messages
from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CategoryForm, ProductForm
from .models import Category, Product


def products_view(request):
    products = Product.objects.select_related('category')
    return render(request, 'shop/products.html', {'products': products})


def product_view(request, pk):
    product = get_object_or_404(Product.objects.select_related('category'), pk=pk)
    return render(request, 'shop/product_detail.html', {'product': product})


def product_add_view(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save()
            messages.success(request, 'Product was created successfully.')
            return redirect(product)
    else:
        form = ProductForm()
    return render(request, 'shop/product_form.html', {'form': form, 'title': 'Add product'})


def product_edit_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            product = form.save()
            messages.success(request, 'Product was updated successfully.')
            return redirect(product)
    else:
        form = ProductForm(instance=product)
    return render(request, 'shop/product_form.html', {'form': form, 'title': 'Edit product', 'product': product})


def product_delete_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product was deleted successfully.')
        return redirect('products')
    return render(request, 'shop/product_confirm_delete.html', {'product': product})


def category_add_view(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category was created successfully.')
            return redirect('categories')
    else:
        form = CategoryForm()
    return render(request, 'shop/category_form.html', {'form': form, 'title': 'Add category'})


def categories_view(request):
    categories = Category.objects.annotate(products_count=Count('products'))
    return render(request, 'shop/categories.html', {'categories': categories})


def category_edit_view(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category was updated successfully.')
            return redirect('categories')
    else:
        form = CategoryForm(instance=category)
    return render(request, 'shop/category_form.html', {'form': form, 'title': 'Edit category', 'category': category})


def category_delete_view(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        if category.products.exists():
            messages.error(request, 'Category cannot be deleted while it has products.')
        else:
            category.delete()
            messages.success(request, 'Category was deleted successfully.')
    return redirect('categories')

# Create your views here.
