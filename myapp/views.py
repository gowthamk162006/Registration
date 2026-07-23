from django.shortcuts import render,redirect

from django.http import HttpResponse

from django.urls import reverse

# from django.db import *

# Create your views here.
# activate

def method(request):
    return HttpResponse('This is Python Django Project')

data ={
    'name':'gowtham',
    'age':20,
    'emp_id':[1,2,3,4,5]
}

def old_url(request):
    return render(request,'index.html',data)


def new_url(request):
    return redirect(reverse('myapp:method'))

def main(request,get_str):
    return HttpResponse(f'This is the main website! {get_str}')

def website(request):
    return render(request,'web.html')

def login(request):
    name=request.GET['name']
    password=request.GET['password']
    find = len(password)*'*'
    result = {
        'Username':name,
        'Password':find
    }

    return render(request,'result.html',{'Username':result})