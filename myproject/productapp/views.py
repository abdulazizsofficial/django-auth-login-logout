from django.shortcuts import render,redirect
from .models import *
from  django.contrib.auth import authenticate,login,logout
from  django.contrib.auth.decorators import login_required 

def signuppage(request):

    if request.method=='POST':
        username=request.POST.get('name')
        email=request.POST.get('email')
        city=request.POST.get('city')
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')

        if password==confirm_password:
            CustomUser.objects.create_user(
                username=username,
                email=email,
                city=city,
                password=confirm_password, 
            )

            return redirect('Loginpage')

    return  render(request,'signuppage.html')

def Loginpage(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')

        user=authenticate(request,username=username,password=password)
        if user:
            login(request,user)
            return  redirect('HomePage')
    return  render(request,'Loginpage.html')

def Logoutpage(request):
    logout(request)
    return redirect('Loginpage')
@login_required
def HomePage(request):
    return  render(request,'home.html')
@login_required
def ProductList(request):
    productdata1=ProductModel.objects.all()
    context1={
        'pdata1':productdata1,
    }
    return  render(request,'ProductList.html',context1)
@login_required
def ProductAdd(request):
    if request.method=='POST':
        name=request.POST.get('name')
        description=request.POST.get('Description')
        price=float(request.POST.get('Price'))
        qty=float(request.POST.get('qty'))
        product_image=request.FILES.get('ProductImage')
        production_date=request.POST.get('ProductionDate')
        total_amount=(qty*price)

        ProductModel(
            name=name,
            description=description,
            price=price,
            qty=qty,
            product_image=product_image,
            production_date=production_date,
            total_amount=total_amount,
        ).save()

        return  redirect('ProductList')
       
    return  render(request,'ProductAdd.html')

def ProductEdit(request,id):
    dataedit=ProductModel.objects.get(id=id)
    context2={
        'data2key':dataedit,
    }

    if request.method=='POST':
        name=request.POST.get('name')
        description=request.POST.get('Description')
        price=float(request.POST.get('Price'))
        qty=float(request.POST.get('qty'))
        product_image=request.FILES.get('ProductImage')
        production_date=request.POST.get('ProductionDate')
        total_amount=(qty*price)

        dataedit.name=name
        dataedit.description=description
        dataedit.price=price
        dataedit.qty=qty
        if product_image:
            dataedit.product_image=product_image
        dataedit.production_date=production_date
        dataedit.total_amount=total_amount
        dataedit.save()
        return  redirect('ProductList')
    return  render(request,'productedit.html',context2)