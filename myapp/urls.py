from django.urls import path

from . import views

app_name = 'myapp'

urlpatterns=[
    path('view',views.method, name='method'),
    path('google.com',views.old_url, name='old_url'),
    path('new_url',views.new_url,name='new_url'),
    path('mains/<str:get_str>',views.main,name='main'),
    path('',views.website,name='website'),
    path('login',views.login,name='login'),

]

