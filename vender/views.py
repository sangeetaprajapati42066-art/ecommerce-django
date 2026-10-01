from django.shortcuts import render, redirect
from visit.models import Product 

def product(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        image = request.FILES.get('image')
        quantity = request.POST.get('quantity')
        available = request.POST.get('available') == 'on'
        price = request.POST.get('price')

        Product.objects.create(
            name=name,
            description=description,
            image=image,
            quantity=quantity,
            available=available,
            price=price
        )
        return redirect('/vender/list/')
    return render(request, 'product.html')

def product_list(request):
    products = Product.objects.all()
    for product in products:
        product.range = range(1, product.quantity + 1)
    return render(request, 'list.html', {'products': products})