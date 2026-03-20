from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Product
from .forms import ProductForm, SearchForm


def product_list(request):
    form = SearchForm(request.GET or None)
    products = Product.objects.all()

    if form.is_valid():
        pro_type = form.cleaned_data.get('pro_type')
        pro_date = form.cleaned_data.get('pro_date')
        if pro_type:
            products = products.filter(pro_type=pro_type)
        if pro_date:
            products = products.filter(pro_date=pro_date)

    return render(request, 'product/list.html', {'products': products, 'form': form})


def product_add(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'เพิ่มข้อมูลสินค้าเรียบร้อยแล้ว')
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'product/form.html', {'form': form, 'title': 'เพิ่มข้อมูลสินค้า'})


def product_edit(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'แก้ไขข้อมูลสินค้าเรียบร้อยแล้ว')
            return redirect('product_list')
    else:
        form = ProductForm(instance=product)
    return render(request, 'product/form.html', {'form': form, 'title': 'แก้ไขข้อมูลสินค้า'})


def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'ลบข้อมูลสินค้าเรียบร้อยแล้ว')
    return redirect('product_list')

