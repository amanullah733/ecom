from django.urls import path
from .views import *

urlpatterns = [
    path('',fashion_home,name='fashion_home'),
    path('mens/',mens,name='mens'),
    path('women/',women,name='women'),
    path('kids/',kids,name='kids'),
]