from django.shortcuts import render,redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from my_app.models import *
from .forms import *

# Create your views here.
def registerPage(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        con_password=request.POST.get('con_password')
        email=request.POST.get('email')
        
        ex_username=CustomUserModel.objects.filter(username=username).exists()
        
        if  ex_username:
            print('this name already exists')
            return redirect('register')
        if password==con_password:
            CustomUserModel.objects.create_user(
                username=username,
                password=password,
                email=email
            )
            return redirect('login')
    return render(request, 'auth/register.html')


def loginPage(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        
        user=authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
    return render(request, 'auth/login.html')


def logoutPage(request):
    logout(request)
    return redirect('login')



def homePage(request):
    data=ProductModel.objects.all()
    context={
        'data':data
    }
    return render(request, 'home.html', context)

def profilePage(request):
    
    
    return render(request, 'profile.html')


#-----product------

@login_required
def productlistpage(request):
    data=ProductModel.objects.filter(user=request.user)
    context={
        'data':data
    }
    return render(request, 'product/list.html',context)



@login_required
def addproductpage(request):
    if request.method=="POST":
        add_data=ProductModelForm(request.POST, request.FILES)
        if add_data.is_valid():
            
            product=add_data.save(commit=False)
            product.user=request.user
            product.save()
            return redirect('productlist')
        
    add_data=ProductModelForm()
    context={
        'add_data':add_data,
        'title':'Add Product',
    }  
    return render(request, 'product/add.html',context)


@login_required
def editepage(request, id):
    product_data=ProductModel.objects.get(id=id)
    if request.method=="POST":
        add_data=ProductModelForm(request.POST, instance=product_data)
        if add_data.is_valid():
            add_data.save()
            return redirect('productlist')
    add_data=ProductModelForm(instance=product_data)
    context={
        'add_data':add_data,
    }
    return render(request, 'product/add.html', context)


@login_required
def deletepage(request, id):
    ProductModel.objects.get(id=id).delete()
    return redirect('productlist')


#-----------student---------

def studentlist(request):
    student_data=studentModel.objects.all()
    context={
        'studnet_data':student_data
    }
    return render(request, 'student/list.html', context)



def studentadd(request):
    if request.method=="POST":
        st_form=studentForm(request.POST, request.FILES)
        if st_form.is_valid():
            st_form.save()
            return redirect('studentlist')
        
    st_form=studentForm()
    context={
        'st_form':st_form,
        'title':'Add student data'
    }
    
    return render(request, 'student/add.html', context)


def editPage(request, id ):
    data=studentModel.objects.get(id=id)
    if request.method=="POST":
        st_form=studentForm(request.POST, request.FILES, instance=data)
        if st_form.is_valid():
            st_form.save()
            return redirect('studentlist')
        
    st_form=studentForm(instance=data)
    context={
        'st_form':st_form,
        
    }
    return render(request, 'student/add.html', context)

def deletePage(request, id):
    studentModel.objects.get(id=id)