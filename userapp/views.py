from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import UserProfile

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        gender = request.POST.get('gender')
        contact_no = request.POST.get('contact_no')
        email = request.POST.get('email')
        pincode = request.POST.get('pincode')
        address = request.POST.get('address')

        # Save to database
        UserProfile.objects.create(
            username=username,
            gender=gender,
            contact_no=contact_no,
            email=email,
            pincode=pincode,
            address=address
        )
        return redirect('/user/cart/')
    return render(request, 'register.html')

def cart(request):
    return render(request, 'cart.html')