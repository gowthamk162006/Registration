from django.urls import path
from . import views 

urlpatterns =(
    path('method/',views.method,name='method'),
    path('home/',views.home,name='home'),
    path('registeration/',views.registeration,name='reg'),
    path('payaluga/',views.des,name='des'),
    path('reverse/',views.home, name='reverse'),
    path('mm',views.fun,name='fun'),
    path('result/',views.result,name='result'),
    path('l',views.login,name='login'),
    path('login/account',views.output,name='login/account'),
    path('nor',views.nor,name='normal'),
    path('reg',views.registers,name='register'),
    path('re',views.re,name='re'),
    path('',views.overs,name='over'),
    path('over_out/',views.over_out,name='overs')
    
)
