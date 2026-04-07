from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from .models import Product
from .forms import ProductForm


def product_list(request):
    products = Product.objects.all()
    context = {'products': products}
    return render(request, 'gallery/index.html', context)

def product_detail(request, pk):
    product = Product.objects.get(pk=pk)
    context = {'product': product}
    return render(request, 'gallery/index2.html', context)

def edit_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(data=request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm(instance=product)
        context = {'form': form}
    return render(request, 'gallery/edit.html', context)

def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        return redirect('product_list')
    context = {'product': product}
    return render(request, 'gallery/delete.html', context)

def home(request):
    return HttpResponse('Hello, World!')