from django.shortcuts import render, redirect
from userapp.models import UserProfile
from vender.models import VenderProfile

def register_user(request):
    if request.method == 'POST':
        UserProfile.objects.create(
            username=request.POST.get('username'),
            gender=request.POST.get('gender'),
            contact_no=request.POST.get('contact_no'),
            email=request.POST.get('email'),
            pincode=request.POST.get('pincode'),
            address=request.POST.get('address')
        )
        return redirect('/adminpanel/register-user/')
    return render(request, 'register_user.html')

def register_vender(request):
    if request.method == 'POST':
        VenderProfile.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            contact_no=request.POST.get('contact_no')
        )
        return redirect('/adminpanel/register-vender/')
    return render(request, 'register_vender.html')

def admin_home(request):
    return render(request, 'admin_home.html')

