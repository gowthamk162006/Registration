from django.shortcuts import render,redirect

from django.http  import HttpResponse

from django.urls import reverse

from .models import *

# Create your views here.

def view(request,get_me):
    return HttpResponse(f'This is the Python Django Project!, whats your name {get_me}')


def method(rquest):
    return redirect(reverse('reverse'))


def home(request):
    return render(request,'home.html')

def registeration(request):
    name=request.POST['name']
    password=request.POST['pass']
    address=request.POST['add']
    email=request.POST['mail']

    result= {
        'Username':name,
        "Password":password,
        "Address":address,
        "Email":email
    }

    return render(request,'output.html',result)

def des(request):
    if request.method == 'POST':
            fname=request.POST.get('fname')
            email=request.POST.get('email')
            phone=request.POST.get('phone')
            date=request.POST.get('date')
            gender=request.POST.get('gender')
            username=request.POST.get('username')
            passw=request.POST.get('password')
    
            reg=register()
            reg.Fname=fname
            reg.Email=email
            reg.Phone=phone
            reg.Date=date
            reg.Gender=gender
            reg.Username=username
            reg.Password=passw
            reg.save()
    return render(request,'des.html')


def fun(request):
    return render(request,'fun.html')

def result(request):
    name=request.POST['name']
    passw=request.POST['pass']
    data = {
        'Username':name,
        "Password":passw
    }

    return render(request,'result.html',data)

def login(request):
    if request.method == 'POST':
        fname=request.POST['fname']
        email=request.POST['email']
        phone = request.POST['phone']
        date = request.POST['date']
        gender = request.POST['gender']
        username = request.POST['username']
        password = request.POST['password']
        obj = logins()
        obj.Fname = fname
        obj.Email  = email
        obj.Phone = phone
        obj.Date = date
        obj.Gender = gender
        obj.Username = username
        obj.Password = password
        obj.save()
    return render(request, 'login.html')

def output(request):
    # fname = request.POST.get('fname')
    # email = request.POST.get('email')
    # phone = request.POST.get('phone')
    # date = request.POST.get('date')
    # gender = request.POST.get('gender')
    # username = request.POST.get('username')
    # password = request.POST.get('password')

    if request.method == 'POST':
        fname=request.POST.get('fname')
        email=request.POST.get('email')
        phone = request.POST.get('phone')
        # date = request.POST.get('date')
        gender = request.POST.get('gender')
        username = request.POST.get('username')
        password = request.POST.get('password')   
        obj = logins()
        obj.Fname = fname
        obj.Email  = email
        obj.Phone = phone
        # obj.Date = date
        obj.Gender = gender
        obj.Username = username
        obj.Password = password
        obj.save()

    data = {
        'fullname':fname,
        'email':email,
        'phone':phone,
        # 'date':date,
        'gender':gender,
        'username':username,
        'password':password
    }
    return render(request,'login_out.html',data)


def nor(request):
    if request.method == 'POST':
        name=request.POST.get('name')
        passw=request.POST.get('pass')
        add=request.POST.get('add')
        mail=request.POST.get('mail')

        nor = normal()
        nor.Name=name
        nor.Pass=passw
        nor.Address=add
        nor.Mail=mail
        nor.save()


    return render(request, 'normal.html')

def registers(request):
    return render(request, 'register.html')


def re(request):
    return redirect(reverse('normal'))


def overs(request):
    return render(request, 'over.html')

def over_out(request):
    if request.method == 'POST':
            name=request.POST.get('fname')
            email=request.POST.get('email')
            phone=request.POST.get('phone')
            username=request.POST.get('username')
            password=request.POST.get('password')
    
            obj=over()
            obj.Name=name
            obj.Email=email
            obj.Phone=phone
            obj.Username=username
            obj.Password=password
            obj.save()

    return render(request,'over_out.html')
